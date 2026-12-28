# -*- coding: utf-8 -*-
"""高密度政务/商务 PPT 渲染引擎 v2（方案 A：HTML/CSS + Chrome/Edge CDP 高清渲染 + DOM 真质检 + 原生 PPTX 直出）。

零第三方浏览器依赖：直接调用本机已安装的 Chrome 或 Edge 无头模式（CDP）。
输出：
  - html/slide-NN_标题.html          （完整可调 HTML 源码）
  - png/slide-NN_标题.png            （1920x1080 2x 视网膜级高清视觉稿）
  - png/contact-overview.png         （两列高清总览联系表）
  - layout-boxes.json                （每页所有语义元素的精确像素坐标与样式，供 export_pptx.py 1:1 导出原生可编辑 PPTX）
  - qa_report.json                   （真实 DOM 溢出/遮挡/越界/对比度质检报告）
  - <deck_name>_editable.pptx        （若启用 --pptx，同步直出原生可编辑 PPTX）

用法:
    python render_deck.py --spec deck_spec.json --out-dir ./out [--pptx out.pptx] [--strict]
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from html_builder import SUPPORTED_LAYOUTS, build_slide_html
from themes import THEMES

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

W, H = 1920, 1080


def _find_playwright_browsers() -> list[str]:
    """自动扫描云沙箱 / 豆包工作 / WorkBuddy 常见的 Playwright / Puppeteer 内置 Chromium。"""
    found: list[str] = []
    roots = [
        Path.home() / ".cache" / "ms-playwright",
        Path.home() / "Library" / "Caches" / "ms-playwright",
        Path("/ms-playwright"),
        Path("/root/.cache/ms-playwright"),
        Path.home() / ".cache" / "puppeteer",
    ]
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        roots.append(Path(local_app) / "ms-playwright")
    pw_env = os.environ.get("PLAYWRIGHT_BROWSERS_PATH", "").strip()
    if pw_env:
        roots.insert(0, Path(pw_env))

    patterns = [
        "chromium-*/chrome-win/chrome.exe",
        "chromium-*/chrome-linux/chrome",
        "chromium-*/chrome-mac/Chromium.app/Contents/MacOS/Chromium",
        "chromium-*/chrome-mac-arm64/Chromium.app/Contents/MacOS/Chromium",
        "chromium_headless_shell-*/chrome-win/headless_shell.exe",
        "chromium_headless_shell-*/chrome-linux/headless_shell",
        "chrome/*/chrome-win64/chrome.exe",
        "chrome/*/chrome-linux64/chrome",
    ]
    for root in roots:
        if not root.exists():
            continue
        for pat in patterns:
            for m in sorted(root.glob(pat), reverse=True):
                if m.is_file():
                    found.append(str(m))
    return found


def find_browser() -> str:
    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates = [
        os.environ.get("PPT_BROWSER", "").strip(),
        os.environ.get("PPT_CHROME_PATH", "").strip(),
        os.environ.get("CHROME_PATH", "").strip(),
        # Windows
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.join(local_app, r"Google\Chrome\Application\chrome.exe") if local_app else "",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        # macOS
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        # Linux / PATH
        shutil.which("google-chrome") or "",
        shutil.which("google-chrome-stable") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
        shutil.which("microsoft-edge") or "",
        shutil.which("microsoft-edge-stable") or "",
        shutil.which("msedge") or "",
        # 云端沙箱（豆包工作 / WorkBuddy / 容器）常见的 Playwright / Puppeteer 预装 Chromium
        *_find_playwright_browsers(),
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    raise FileNotFoundError(
        "未找到本机 Chrome / Edge / Chromium（含 Playwright 内置浏览器）。"
        "请安装 Chrome/Edge，或通过环境变量 PPT_BROWSER 指定路径；"
        "若当前为无浏览器云端沙箱，请切换至 SKILL.md 中的「轻量兜底模式」。"
    )


def resolve_spec_assets(obj: Any, base_dir: Path) -> Any:
    """将 spec 中相对路径的 photo / photo_path / src 自动按 spec.json 所在目录解析为绝对路径。"""
    if isinstance(obj, list):
        return [resolve_spec_assets(item, base_dir) for item in obj]
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            if k in ("photo", "photo_path", "hero_photo", "src") and isinstance(v, str) and v.strip():
                s = v.strip()
                if not s.startswith(("http://", "https://", "data:", "file://")):
                    p = Path(s)
                    if not p.is_absolute():
                        cand = (base_dir / p).resolve()
                        if cand.exists():
                            out[k] = str(cand)
                            continue
                out[k] = v
            else:
                out[k] = resolve_spec_assets(v, base_dir)
        return out
    return obj


def pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class MinimalCDPClient:
    """纯 Python 标准库 RFC 6455 WebSocket + Chrome DevTools Protocol 客户端。"""

    def __init__(self, ws_url: str):
        m = re.match(r"^ws://([^:/]+):(\d+)(/.*)$", ws_url)
        if not m:
            raise ValueError(f"Unexpected ws_url: {ws_url}")
        host, port, path = m.group(1), int(m.group(2)), m.group(3)
        self.sock = socket.create_connection((host, port), timeout=30)
        self.buf = bytearray()
        self.msg_id = 0

        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))
        # 读取 HTTP 101 握手响应头
        while b"\r\n\r\n" not in self.buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("CDP handshake failed")
            self.buf.extend(chunk)
        idx = self.buf.index(b"\r\n\r\n") + 4
        hdr = self.buf[:idx].decode("latin1")
        del self.buf[:idx]
        if "101" not in hdr.splitlines()[0]:
            raise RuntimeError(f"WebSocket upgrade rejected: {hdr}")

    def _recv_exact(self, n: int) -> bytes:
        while len(self.buf) < n:
            chunk = self.sock.recv(max(65536, n - len(self.buf)))
            if not chunk:
                raise EOFError("CDP WebSocket closed unexpectedly")
            self.buf.extend(chunk)
        out = bytes(self.buf[:n])
        del self.buf[:n]
        return out

    def _send_text(self, text: str) -> None:
        payload = text.encode("utf-8")
        mask = os.urandom(4)
        header = bytearray([0x81])  # FIN + text frame
        length = len(payload)
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        masked = bytes(b ^ mask[i & 3] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _recv_message(self) -> str:
        chunks: list[bytes] = []
        while True:
            b1, b2 = self._recv_exact(2)
            fin = (b1 & 0x80) != 0
            opcode = b1 & 0x0F
            masked = (b2 & 0x80) != 0
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            mask_key = self._recv_exact(4) if masked else b""
            data = self._recv_exact(length)
            if masked:
                data = bytes(b ^ mask_key[i & 3] for i, b in enumerate(data))
            if opcode == 0x8:  # close
                raise EOFError("CDP closed")
            if opcode == 0x9:  # ping -> pong
                continue
            chunks.append(data)
            if fin:
                return b"".join(chunks).decode("utf-8")

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self.msg_id += 1
        cid = self.msg_id
        self._send_text(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self._recv_message())
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                return msg.get("result", {})

    def close(self) -> None:
        try:
            self.sock.close()
        except Exception:
            pass


# 注入到 Chrome 实景 DOM 中执行的“真质检 + 精确 PPTX 坐标与 SVG 栅格提取”异步脚本
DOM_AUDIT_AND_EXTRACT_JS = r"""
(async () => {
  const W = 1920, H = 1080;

  function parseRgba(str) {
    if (!str) return null;
    const m = str.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
    if (!m) return null;
    return [parseInt(m[1], 10), parseInt(m[2], 10), parseInt(m[3], 10), m[4] === undefined ? 1 : parseFloat(m[4])];
  }

  function effectiveBg(el) {
    let cur = el;
    const layers = [];
    while (cur && cur.nodeType === 1) {
      const cs = getComputedStyle(cur);
      const bg = parseRgba(cs.backgroundColor);
      if (bg && bg[3] > 0.01) {
        layers.push(bg);
        if (bg[3] >= 0.99) break;
      }
      // 线性渐变取首尾色均值用于对比度评估
      if (cs.backgroundImage && cs.backgroundImage.includes('gradient')) {
        const all = Array.from(cs.backgroundImage.matchAll(/rgb\((\d+),\s*(\d+),\s*(\d+)\)/g));
        if (all.length >= 2) {
          const a = all[0], b = all[all.length - 1];
          layers.push([
            Math.round((parseInt(a[1],10) + parseInt(b[1],10)) / 2),
            Math.round((parseInt(a[2],10) + parseInt(b[2],10)) / 2),
            Math.round((parseInt(a[3],10) + parseInt(b[3],10)) / 2),
            1
          ]);
          break;
        } else if (all.length === 1) {
          layers.push([parseInt(all[0][1],10), parseInt(all[0][2],10), parseInt(all[0][3],10), 1]);
          break;
        }
      }
      cur = cur.parentElement;
    }
    let out = [243, 245, 249];
    for (let i = layers.length - 1; i >= 0; i--) {
      const [r, g, b, a] = layers[i];
      out = [r*a + out[0]*(1-a), g*a + out[1]*(1-a), b*a + out[2]*(1-a)];
    }
    return out;
  }

  function luminance([r, g, b]) {
    const f = c => {
      const s = c / 255;
      return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
    };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  }

  function contrastRatio(rgb1, rgb2) {
    const l1 = luminance(rgb1), l2 = luminance(rgb2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  function rgbHex(rgba) {
    if (!rgba) return null;
    return rgba.slice(0, 3).map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('').toUpperCase();
  }

  const errors = [];
  const warnings = [];

  // 1. 检查所有 data-qa="leaf" 元素：溢出、截断、越界、对比度
  const leaves = Array.from(document.querySelectorAll('[data-qa="leaf"]'));
  const leafRects = [];

  for (const el of leaves) {
    const r = el.getBoundingClientRect();
    if (r.width <= 0 || r.height <= 0) continue;
    const text = (el.innerText || '').trim();
    const cs = getComputedStyle(el);

    // 越出 1920x1080 画布
    if (r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1) {
      errors.push({type: 'out_of_canvas', text: text.slice(0, 40), rect: [r.left, r.top, r.right, r.bottom]});
    }

    // 元素内部文字溢出/截断
    if (el.scrollWidth > el.clientWidth + 3) {
      errors.push({type: 'horizontal_overflow', text: text.slice(0, 40), scrollW: el.scrollWidth, clientW: el.clientWidth});
    }
    if (el.scrollHeight > el.clientHeight + 3) {
      errors.push({type: 'vertical_overflow', text: text.slice(0, 40), scrollH: el.scrollHeight, clientH: el.clientHeight});
    }

    // 越出最近卡片容器边界
    const card = el.closest('.kpi-card, .glow-kpi, .clean-panel, .mz-card, .ed-zone, .p2e-left-open, .p4e-chart-zone, .p12e-top-zone, .p6v-card, .p6v-bot, .p7c-card, .p8v-hero, .p8v-band, .p9v-card, .p9v-fcard, .p9v-pcard, .p10v-hero, .p10v-ladder, .p10v-panel, .p11v-spine, .p11v-band, .p2-kpi, .p4-hero-bar, .p12-left, .gauge-card, .arch-top-band, .tag-rows-panel, .reform-hub, .base-pillar, .mech-card, .feat-card, .col-panel, .hband, .diag-row, .quad-card, .bp-box, .rm-bubble, .rm-right, .stair-callout, .stair-block, .pyr-wing, .anr-row, .lmg-left, .fan-stage, .tier-col, .tier-card, .group-band, .panel-card, .work-card, .col-card, .chip-strip, .lead-bar, .bottom-banner, .bottom-strip');
    if (card) {
      const cr = card.getBoundingClientRect();
      if (r.left < cr.left - 2 || r.top < cr.top - 2 || r.right > cr.right + 2 || r.bottom > cr.bottom + 2) {
        errors.push({type: 'outside_card', text: text.slice(0, 40), card: card.className});
      }
    }

    // WCAG 对比度检查（跳过叠在矢量 SVG 图式上的白字，避免把底层透明容器误判为白底）
    const onSvgGraphic = Boolean(el.closest('.pyr-center-label, .funnel-tier-txt, .fan-overlay, .ed-cycle-label, .geo-svg-overlay'));
    const fg = parseRgba(cs.color);
    const bg = effectiveBg(el);
    if (!onSvgGraphic && fg && bg) {
      const cr = contrastRatio(fg, bg);
      const fs = parseFloat(cs.fontSize) || 18;
      const fw = parseInt(cs.fontWeight, 10) || 400;
      const minCr = (fs >= 22 || fw >= 600 || (el.closest('.chevron-box, .chev4-box, .p4-hero-left, .p4e-hero, .p4e-shield, .p4e-br-fill, .p2e-dg-box, .ed-photo-cap, .p6v-foot, .p7c-top3, .p7c-prog, .p7v-sb-seg, .p8v-hl, .p9v-top4, .p9v-dark-col, .p9v-fhead-cap, .p9m-dark-radar, .p9m-bfi, .p9m-fbadge, .p9m-phead, .p9m-takeaway, .wf-hero-box, .wf-tbl th, .stairs-top-strip, .st-hero-card, .vbar-bar, .hero-right-poster, .p10v-step, .p10v-phead, .p11v-spine, .p11v-pbox, .p11v-ch, .p4-grad-tile, .p4-big-red, .p4-big-blue, .p12-left, .engine-chevron, .tier-col-head, .col-head, .hband-side, .header, .arch-base, .full-hero, .stair-block, .rm-right, .rm-hub, .rm-node, .anr-left, .sp-sign, .lmg-left, .pyr-center-label, .fan-stage') && fs >= 13)) ? 3.0 : 4.2;
      if (cr < minCr) {
        errors.push({type: 'low_contrast', text: text.slice(0, 40), contrast: Number(cr.toFixed(2)), required: minCr});
      }
    }

    leafRects.push({el, r, text});
  }

  // 2. 两两叶节点碰撞（重叠）检查
  for (let i = 0; i < leafRects.length; i++) {
    for (let j = i + 1; j < leafRects.length; j++) {
      const a = leafRects[i], b = leafRects[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ix = Math.max(0, Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left));
      const iy = Math.max(0, Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top));
      if (ix > 2 && iy > 2) {
        errors.push({
          type: 'overlap',
          a: a.text.slice(0, 30),
          b: b.text.slice(0, 30),
          overlapPx: [Math.round(ix), Math.round(iy)]
        });
      }
    }
  }

  // 2.2 主体大板块防压盖检查（杜绝底栏/卡片块之间互相遮挡）
  const majorBoxes = Array.from(document.querySelectorAll('.arch-top-band, .arch-mid, .arch-base, .p9m-top, .p9m-bot, .p9m-takeaway, .wf-main, .kpi-ribbon, .stairs-curve-band, .stair-callout')).map(el => ({el, r: el.getBoundingClientRect()})).filter(x => x.r.width > 10 && x.r.height > 10);
  for (let i = 0; i < majorBoxes.length; i++) {
    for (let j = i + 1; j < majorBoxes.length; j++) {
      const a = majorBoxes[i], b = majorBoxes[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ix = Math.max(0, Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left));
      const iy = Math.max(0, Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top));
      if (ix > 4 && iy > 4) {
        errors.push({type: 'section_overlap', a: a.el.className, b: b.el.className, overlapPx: [Math.round(ix), Math.round(iy)]});
      }
    }
  }

  // 2.5 反空洞检测（纵向 hollow_card + 横向 horizontal_void）
  const hollowTargets = Array.from(document.querySelectorAll('.mz-card, .ed-zone, .p2e-left-open, .p12e-top-zone, .p6v-card, .p6v-bot, .p7c-card, .p8v-hero, .p8v-band, .p9v-card, .p9v-fcard, .p9v-pcard, .p10v-panel, .p11v-band, .clean-panel, .mini-metric-tile, .feat-card, .mech-card'));
  for (const box of hollowTargets) {
    const br = box.getBoundingClientRect();
    if (br.height < 200) continue;
    const kids = Array.from(box.querySelectorAll('[data-qa="leaf"], svg, img')).map(k => k.getBoundingClientRect()).filter(kr => kr.height > 2);
    if (!kids.length) continue;
    const minT = Math.min(...kids.map(k => k.top));
    const maxB = Math.max(...kids.map(k => k.bottom));
    const fillRatio = (maxB - minT) / br.height;
    if (fillRatio < 0.45) {
      warnings.push({type: 'hollow_card', className: box.className, fillRatio: Number(fillRatio.toFixed(2))});
    }
  }
  const hRowTargets = Array.from(document.querySelectorAll('.col-row, .p12-bar-card, .p12e-cmp-row'));
  for (const row of hRowTargets) {
    const rr = row.getBoundingClientRect();
    if (rr.width < 480 || row.children.length < 2) continue;
    const rects = Array.from(row.children).map(c => c.getBoundingClientRect()).sort((a, b) => a.left - b.left);
    let maxGap = 0;
    for (let i = 1; i < rects.length; i++) {
      maxGap = Math.max(maxGap, rects[i].left - rects[i - 1].right);
    }
    if (maxGap / rr.width > 0.40) {
      warnings.push({type: 'horizontal_void', className: row.className, gapRatio: Number((maxGap / rr.width).toFixed(2))});
    }
  }

  // 3. 提取所有 data-pptx 语义元素的精确几何与样式（按 DOM 绘制顺序）
  const pptxNodes = [];
  const elems = Array.from(document.querySelectorAll('[data-pptx]'));
  for (const el of elems) {
    const kind = el.getAttribute('data-pptx');
    const r = el.getBoundingClientRect();
    if (r.width <= 0.5 || r.height <= 0.5) continue;
    const cs = getComputedStyle(el);
    let fill = parseRgba(cs.backgroundColor);
    let gradColors = null;
    if (cs.backgroundImage && cs.backgroundImage.includes('gradient')) {
      const allRgb = Array.from(cs.backgroundImage.matchAll(/rgb\((\d+),\s*(\d+),\s*(\d+)\)/g));
      if (allRgb.length >= 2) {
        const first = [parseInt(allRgb[0][1],10), parseInt(allRgb[0][2],10), parseInt(allRgb[0][3],10), 1];
        const last = [parseInt(allRgb[allRgb.length-1][1],10), parseInt(allRgb[allRgb.length-1][2],10), parseInt(allRgb[allRgb.length-1][3],10), 1];
        gradColors = [rgbHex(first), rgbHex(last)];
        if (!fill || fill[3] < 0.05) fill = first;
      } else if (allRgb.length === 1 && (!fill || fill[3] < 0.05)) {
        fill = [parseInt(allRgb[0][1],10), parseInt(allRgb[0][2],10), parseInt(allRgb[0][3],10), 1];
      }
    }
    const borderCol = parseRgba(cs.borderBottomColor) || parseRgba(cs.borderRightColor) || parseRgba(cs.borderColor);
    const borderW = parseFloat(cs.borderBottomWidth) || parseFloat(cs.borderRightWidth) || 0;
    const borderTopW = parseFloat(cs.borderTopWidth) || 0;
    const borderTopCol = parseRgba(cs.borderTopColor);
    const borderLeftW = parseFloat(cs.borderLeftWidth) || 0;
    const borderLeftCol = parseRgba(cs.borderLeftColor);
    const radius = parseFloat(cs.borderRadius) || 0;
    const fg = parseRgba(cs.color);

    const node = {
      kind,
      className: el.className || '',
      x: Number(r.left.toFixed(2)),
      y: Number(r.top.toFixed(2)),
      w: Number(r.width.toFixed(2)),
      h: Number(r.height.toFixed(2)),
      fill: (fill && fill[3] > 0.01) ? rgbHex(fill) : null,
      gradColors,
      fillAlpha: fill ? Number(fill[3].toFixed(3)) : 0,
      borderColor: borderW > 0 ? rgbHex(borderCol) : null,
      borderAlpha: borderCol ? Number(borderCol[3].toFixed(3)) : 1,
      borderWidth: borderW,
      borderTopColor: borderTopW > borderW + 0.5 ? rgbHex(borderTopCol) : null,
      borderTopWidth: borderTopW > borderW + 0.5 ? borderTopW : 0,
      borderLeftColor: borderLeftW > borderW + 0.5 ? rgbHex(borderLeftCol) : null,
      borderLeftWidth: borderLeftW > borderW + 0.5 ? borderLeftW : 0,
      radius,
    };

    if (kind === 'table-head' || kind === 'table-row') {
      const td = el.querySelector('th, td');
      if (td) {
        const tcs = getComputedStyle(td);
        let tfill = parseRgba(tcs.backgroundColor);
        let tgrad = null;
        if (tcs.backgroundImage && tcs.backgroundImage.includes('gradient')) {
          const allRgb = Array.from(tcs.backgroundImage.matchAll(/rgb\((\d+),\s*(\d+),\s*(\d+)\)/g));
          if (allRgb.length >= 2) {
            const first = [parseInt(allRgb[0][1],10), parseInt(allRgb[0][2],10), parseInt(allRgb[0][3],10), 1];
            const last = [parseInt(allRgb[allRgb.length-1][1],10), parseInt(allRgb[allRgb.length-1][2],10), parseInt(allRgb[allRgb.length-1][3],10), 1];
            tgrad = [rgbHex(first), rgbHex(last)];
            tfill = first;
          }
        }
        node.fill = (tfill && tfill[3] > 0.01) ? rgbHex(tfill) : null;
        node.fillAlpha = tfill ? Number(tfill[3].toFixed(3)) : 0;
        node.gradColors = tgrad;
        node.borderWidth = 0;
        node.borderColor = null;
        node.bottomLineColor = rgbHex(parseRgba(tcs.borderBottomColor));
        node.bottomLineWidth = parseFloat(tcs.borderBottomWidth) || 0;
      } else {
        node.borderWidth = 0;
        node.borderColor = null;
        node.bottomLineColor = rgbHex(parseRgba(cs.borderBottomColor));
        node.bottomLineWidth = parseFloat(cs.borderBottomWidth) || 0;
      }
    } else if (kind === 'svg-icon' || kind === 'svg-gauge') {
      const svgEl = el.querySelector('svg');
      if (svgEl) {
        const clone = svgEl.cloneNode(true);
        const colHex = '#' + (rgbHex(fg) || 'FFFFFF');
        const sw = Math.max(1, Math.round(r.width));
        const sh = Math.max(1, Math.round(r.height));
        clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
        clone.setAttribute('width', String(sw));
        clone.setAttribute('height', String(sh));
        clone.setAttribute('color', colHex);
        const sHtml = new XMLSerializer().serializeToString(clone).replaceAll('currentColor', colHex);
        const area = sw * sh;
        const scale = area > 600000 ? 1.5 : 3;
        const dataUrl = await new Promise((resolve) => {
          const imgObj = new Image();
          imgObj.onload = () => {
            const cv = document.createElement('canvas');
            cv.width = Math.max(1, Math.min(2880, Math.round(sw * scale)));
            cv.height = Math.max(1, Math.min(1620, Math.round(sh * scale)));
            const ctx = cv.getContext('2d');
            ctx.drawImage(imgObj, 0, 0, cv.width, cv.height);
            resolve(cv.toDataURL('image/png'));
          };
          imgObj.onerror = () => resolve('');
          imgObj.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(sHtml);
        });
        node.pngDataUrl = dataUrl;
      }
    } else if (kind === 'rich-text') {
      node.text = (el.innerText || '').trim();
      node.fontSize = parseFloat(cs.fontSize) || 18;
      node.fontWeight = parseInt(cs.fontWeight, 10) || 400;
      node.color = rgbHex(fg) || '16253C';
      node.textAlign = cs.textAlign || 'center';
      node.padLeft = parseFloat(cs.paddingLeft) || 0;
      node.padRight = parseFloat(cs.paddingRight) || 0;
      node.padTop = parseFloat(cs.paddingTop) || 0;
      node.padBottom = parseFloat(cs.paddingBottom) || 0;
      const runs = [];
      for (const ch of el.childNodes) {
        if (ch.nodeType === 3 && ch.textContent) {
          runs.push({text: ch.textContent, color: node.color, bold: node.fontWeight >= 600});
        } else if (ch.nodeType === 1 && ch.tagName === 'BR') {
          runs.push({text: '\n', color: node.color, bold: node.fontWeight >= 600});
        } else if (ch.nodeType === 1 && ch.innerText) {
          const ccs = getComputedStyle(ch);
          runs.push({
            text: ch.innerText,
            color: rgbHex(parseRgba(ccs.color)) || node.color,
            bold: (parseInt(ccs.fontWeight, 10) || 400) >= 600
          });
        }
      }
      node.runs = runs;
    } else if (kind === 'text' || kind === 'roundrect-text' || kind === 'rect-text') {
      node.text = (el.innerText || '').trim();
      node.fontSize = parseFloat(cs.fontSize) || 18;
      node.fontWeight = parseInt(cs.fontWeight, 10) || 400;
      node.color = rgbHex(fg) || '1C2433';
      node.textAlign = cs.textAlign || 'left';
      node.padLeft = parseFloat(cs.paddingLeft) || 0;
      node.padRight = parseFloat(cs.paddingRight) || 0;
      node.padTop = parseFloat(cs.paddingTop) || 0;
      node.padBottom = parseFloat(cs.paddingBottom) || 0;
      node.lineHeight = parseFloat(cs.lineHeight) || (node.fontSize * 1.3);
    } else if (kind === 'image') {
      node.src = el.getAttribute('data-src') || '';
    } else if (kind === 'line-top') {
      node.lineColor = rgbHex(parseRgba(cs.borderTopColor)) || 'D4DFEE';
      node.lineWidth = parseFloat(cs.borderTopWidth) || 1.5;
    }

    pptxNodes.push(node);
  }

  return {
    status: errors.length === 0 ? 'PASS' : 'FAIL',
    leafCount: leaves.length,
    errorCount: errors.length,
    warningCount: warnings.length,
    errors,
    warnings,
    pptxNodes
  };
})()
"""


def make_contact_sheet(png_paths: list[Path], out_path: Path, cols: int = 2) -> None:
    if not png_paths:
        return
    from PIL import Image
    tw, th = 960, 540
    gap = 24
    rows = (len(png_paths) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * th + (rows + 1) * gap), "#E8EDF5")
    for idx, p in enumerate(png_paths):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        r, c = divmod(idx, cols)
        canvas.paste(im, (gap + c * (tw + gap), gap + r * (th + gap)))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def safe_filename(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|\s]+', "_", name).strip("_")[:30] or "slide"


def render_deck(spec_path: Path, out_dir: Path, pptx_out: Path | None = None, strict: bool = True) -> dict[str, Any]:
    spec = json.loads(spec_path.read_text(encoding="utf-8-sig"))
    spec = resolve_spec_assets(spec, spec_path.parent)
    meta = spec.get("meta", {})
    slides = spec.get("slides", [])
    if not slides:
        raise ValueError("deck_spec.json 缺少 slides 数组")

    html_dir = out_dir / "html"
    png_dir = out_dir / "png"
    html_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)
    for old_f in html_dir.glob("slide-*.html"):
        old_f.unlink(missing_ok=True)
    for old_f in png_dir.glob("slide-*.png"):
        old_f.unlink(missing_ok=True)

    # 1. 生成全部 HTML 页面（自动防重名覆盖）
    slide_files: list[tuple[int, dict[str, Any], Path, Path]] = []
    seen_stems: dict[str, int] = {}
    total = int(meta.get("total_pages") or len(slides))
    for i, slide in enumerate(slides, 1):
        page_no = int(slide.get("page_no", i))
        slug = safe_filename(slide.get("slug") or slide.get("title") or f"p{page_no:02d}")
        stem = f"slide-{page_no:02d}_{slug}"
        if stem in seen_stems:
            seen_stems[stem] += 1
            stem = f"{stem}_{seen_stems[stem]}"
        else:
            seen_stems[stem] = 1
        hpath = html_dir / f"{stem}.html"
        ppath = png_dir / f"{stem}.png"
        hpath.write_text(build_slide_html(slide, page_no, total, meta), encoding="utf-8")
        slide_files.append((page_no, slide, hpath, ppath))

    # 2. 启动本机无头 Chrome/Edge（单实例复用，整套秒出；保留 stderr 便于排错）
    browser = find_browser()
    port = pick_free_port()
    profile_dir = tempfile.mkdtemp(prefix="ppt_cdp_")
    stderr_file = Path(profile_dir) / "browser_stderr.log"
    is_headless_shell = "headless_shell" in Path(browser).name.lower()
    chrome_cmd = [
        browser,
        *([] if is_headless_shell else ["--headless=new"]),
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--hide-scrollbars",
        f"--remote-debugging-port={port}",
        f"--user-data-dir={profile_dir}",
        f"--window-size={W},{H}",
        "about:blank",
    ]
    if sys.platform.startswith("linux") or os.environ.get("PPT_NO_SANDBOX") == "1":
        chrome_cmd.insert(1, "--no-sandbox")

    stderr_fh = open(stderr_file, "wb")
    proc = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=stderr_fh)

    qa_results: list[dict[str, Any]] = []
    layout_slides: list[dict[str, Any]] = []
    png_list: list[Path] = []
    cdp: MinimalCDPClient | None = None
    no_proxy_opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    try:
        ws_url = None
        deadline = time.time() + 18
        while time.time() < deadline:
            if proc.poll() is not None:
                break
            try:
                with no_proxy_opener.open(f"http://127.0.0.1:{port}/json/list", timeout=2) as resp:
                    targets = json.loads(resp.read().decode("utf-8"))
                for t in targets:
                    if t.get("type") == "page" and t.get("webSocketDebuggerUrl"):
                        ws_url = t["webSocketDebuggerUrl"]
                        break
                if ws_url:
                    break
            except Exception:
                time.sleep(0.2)
        if not ws_url:
            stderr_fh.flush()
            err_tail = stderr_file.read_text(encoding="utf-8", errors="replace")[-600:] if stderr_file.exists() else ""
            raise RuntimeError(f"浏览器无头调试端口启动超时或失败（{browser}）。Stderr: {err_tail}")

        cdp = MinimalCDPClient(ws_url)
        cdp.call("Page.enable")
        cdp.call("Runtime.enable")
        cdp.call("Emulation.setDeviceMetricsOverride", {
            "width": W,
            "height": H,
            "deviceScaleFactor": 1,
            "mobile": False,
        })

        for page_no, slide, hpath, ppath in slide_files:
            target_uri = hpath.resolve().as_uri()
            cdp.call("Page.navigate", {"url": target_uri})
            for _ in range(60):
                st = cdp.call("Runtime.evaluate", {
                    "expression": "({ready: document.readyState, href: location.href, imgs: Array.from(document.images).every(i => i.complete)})",
                    "returnByValue": True,
                })
                info = st.get("result", {}).get("value") or {}
                cur_href = urllib.parse.unquote(info.get("href") or "")
                if info.get("ready") == "complete" and info.get("imgs") and hpath.name in cur_href:
                    break
                time.sleep(0.08)
            cdp.call("Runtime.evaluate", {
                "expression": "document.fonts.ready.then(() => true)",
                "awaitPromise": True,
                "returnByValue": True,
            })
            time.sleep(0.06)

            # 执行实时 DOM 质检 + 精确布局与 SVG 提取
            eval_res = cdp.call("Runtime.evaluate", {
                "expression": DOM_AUDIT_AND_EXTRACT_JS,
                "awaitPromise": True,
                "returnByValue": True,
            })
            val = eval_res.get("result", {}).get("value")
            if not isinstance(val, dict):
                raise RuntimeError(f"DOM QA 执行失败: {eval_res}")

            # 截屏 1920x1080 高清 PNG
            shot = cdp.call("Page.captureScreenshot", {"format": "png", "fromSurface": True})
            png_bytes = base64.b64decode(shot["data"])
            ppath.write_bytes(png_bytes)
            png_list.append(ppath)

            qa_results.append({
                "page_no": page_no,
                "title": slide.get("title", ""),
                "png": str(ppath.resolve()),
                "bytes": len(png_bytes),
                "status": val["status"],
                "leaf_count": val["leafCount"],
                "error_count": val["errorCount"],
                "warning_count": val["warningCount"],
                "errors": val["errors"],
                "warnings": val["warnings"],
            })
            layout_slides.append({
                "page_no": page_no,
                "title": slide.get("title", ""),
                "width": W,
                "height": H,
                "nodes": val["pptxNodes"],
            })
    finally:
        if cdp is not None:
            cdp.close()
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass
        try:
            stderr_fh.close()
        except Exception:
            pass
        shutil.rmtree(profile_dir, ignore_errors=True)

    # 3. 拼总览联系表
    contact_path = png_dir / "contact-overview.png"
    make_contact_sheet(png_list, contact_path, cols=2 if len(png_list) > 1 else 1)

    # 4. 写 layout-boxes.json 与 qa_report.json
    layout_path = out_dir / "layout-boxes.json"
    layout_path.write_text(json.dumps({"meta": meta, "slides": layout_slides}, ensure_ascii=False, indent=2), encoding="utf-8")

    total_errors = sum(r["error_count"] for r in qa_results)
    report: dict[str, Any] = {
        "status": "PASS" if total_errors == 0 else "FAIL",
        "browser": browser,
        "resolution": f"{W}x{H}",
        "slide_count": len(qa_results),
        "total_errors": total_errors,
        "contact_overview": str(contact_path.resolve()),
        "layout_boxes": str(layout_path.resolve()),
        "slides": qa_results,
    }

    # 5. 可选：严格模式下先过 DOM 质检再导出原生 PPTX；并将 PPTX 完整性纳入最终 PASS 判定
    if pptx_out is not None and (not strict or total_errors == 0):
        from export_pptx import build_pptx_from_layout
        pptx_summary = build_pptx_from_layout(layout_path, pptx_out)
        report["pptx"] = pptx_summary
        if not pptx_summary.get("ok", False):
            report["status"] = "FAIL"

    qa_path = out_dir / "qa_report.json"
    qa_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if strict and report["status"] != "PASS":
        print(json.dumps(report, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="高密度 PPT 方案 A 渲染器（HTML -> Chrome CDP 高清 PNG + DOM 真质检 + 原生 PPTX）")
    parser.add_argument("--spec", type=Path, help="输入 deck-spec.json 路径")
    parser.add_argument("--out-dir", type=Path, help="输出目录")
    parser.add_argument("--pptx", type=Path, help="可选：同步导出原生可编辑 .pptx 路径")
    parser.add_argument("--strict", action="store_true", help="严格质检模式（默认已开启，保留为显式兼容参数）")
    parser.add_argument("--no-strict", action="store_true", help="QA 有错误时仍继续导出并返回退出码 0（调试用）")
    parser.add_argument("--list-layouts", action="store_true", help="打印全部支持的骨架名称")
    parser.add_argument("--list-themes", action="store_true", help="打印全部 12 套内置配色主题")
    args = parser.parse_args()

    if args.list_layouts:
        print(json.dumps({"count": len(SUPPORTED_LAYOUTS), "layouts": SUPPORTED_LAYOUTS}, ensure_ascii=False, indent=2))
        return 0
    if args.list_themes:
        print(json.dumps({k: {"name": v["name"], "scene": v.get("scene", "")} for k, v in THEMES.items()}, ensure_ascii=False, indent=2))
        return 0
    if not args.spec or not args.out_dir:
        parser.error("渲染 PPT 时必须提供 --spec 和 --out-dir（或使用 --list-layouts / --list-themes）")

    report = render_deck(args.spec, args.out_dir, pptx_out=args.pptx, strict=not args.no_strict)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
