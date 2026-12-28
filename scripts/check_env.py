# -*- coding: utf-8 -*-
"""高密度 PPT Skill 一键环境自检脚本（支持 Windows / macOS / Linux 及云端沙箱）。

用法:
    python scripts/check_env.py
"""
from __future__ import annotations

import importlib.util
import json
import platform
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from render_deck import find_browser

TSINGHUA_MIRROR = "https://pypi.tuna.tsinghua.edu.cn/simple"


def check_module(mod_name: str, pip_name: str, required: bool = True) -> dict:
    spec = importlib.util.find_spec(mod_name)
    ok = spec is not None
    return {
        "module": mod_name,
        "pip": pip_name,
        "required": required,
        "ok": ok,
        "hint": "" if ok else f"请由 Agent 执行：pip install -i {TSINGHUA_MIRROR} {pip_name}",
    }


def check_cjk_font() -> dict:
    candidates = [
        # Windows
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        # macOS
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        # Linux / 云沙箱常见开源中文字体
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    ]
    found = [p for p in candidates if Path(p).exists()]
    return {
        "ok": len(found) > 0,
        "found": found[0] if found else None,
        "hint": "" if found else "Linux/云沙箱缺少中文字体，请安装 fonts-noto-cjk 或 fonts-wqy-zenhei 后再渲染，避免中文变方块。",
    }


def main() -> int:
    py_ok = sys.version_info >= (3, 10)
    mods = [
        check_module("PIL", "Pillow>=10.0.0", required=True),
        check_module("pptx", "python-pptx>=0.6.23", required=True),
        check_module("docx", "python-docx>=1.1.0", required=False),
    ]
    deps_ok = all(m["ok"] for m in mods if m["required"])

    browser_path = None
    browser_err = ""
    try:
        browser_path = find_browser()
    except Exception as exc:
        browser_err = str(exc)

    font_info = check_cjk_font()
    if py_ok and deps_ok and browser_path:
        status = "READY"
        mode = "FULL"
    elif py_ok and deps_ok and not browser_path:
        status = "FALLBACK_READY"
        mode = "FALLBACK_NO_BROWSER"
    else:
        status = "ACTION_REQUIRED"
        mode = "INSTALL_DEPS"

    req_path = Path(__file__).resolve().parent.parent / "requirements.txt"
    py_exe = sys.executable or "python"
    quick_cmd = (
        f'"{py_exe}" -m pip install -i {TSINGHUA_MIRROR} -r "{req_path}"'
        if req_path.exists()
        else f'"{py_exe}" -m pip install -i {TSINGHUA_MIRROR} Pillow>=10.0.0 python-pptx>=0.6.23'
    )

    result = {
        "status": status,
        "recommended_mode": mode,
        "os": f"{platform.system()} {platform.release()}",
        "python": {
            "version": platform.python_version(),
            "executable": py_exe,
            "ok": py_ok,
            "hint": "" if py_ok else "建议使用 Python 3.10 及以上版本。",
        },
        "dependencies": mods,
        "quick_install_cmd": quick_cmd,
        "browser": {
            "ok": bool(browser_path),
            "path": browser_path,
            "hint": browser_err,
        },
        "cjk_font": font_info,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if status in ("READY", "FALLBACK_READY") else 1


if __name__ == "__main__":
    raise SystemExit(main())
