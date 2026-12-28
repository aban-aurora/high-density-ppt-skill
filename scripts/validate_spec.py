# -*- coding: utf-8 -*-
"""deck-spec.json 渲染前结构与资源校验器 + 17 套主力骨架标准 JSON 模板生成器。

用法:
    python scripts/validate_spec.py --spec deck_spec.json
    python scripts/validate_spec.py --list-templates
    python scripts/validate_spec.py --template dashboard-split
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from html_builder import SUPPORTED_LAYOUTS
from render_deck import resolve_spec_assets
from themes import THEMES

OBSOLETE_LAYOUT_HINTS = {
    "kpi-bands": "dashboard-split 或 three-bands",
    "dual-charts": "projects-dashboard 或 invest-dataviz",
    "grid-cards": "strategic-house 或 mech-hub",
}

REQUIRED_KEYS_BY_LAYOUT: dict[str, list[str]] = {
    "cover": ["title"],
    "ending": ["title"],
    "dashboard-split": ["title", "left_panel", "right_panel"],
    "projects-dashboard": ["title", "left_chart", "right_panel"],
    "strategic-house": ["title", "top_engines", "mid_left", "mid_right", "base_pillars"],
    "funnel-split": ["title", "left_funnel", "right_panel"],
    "review-editorial": ["title", "left_panel", "right_panel"],
    "highlights-infographic": ["title", "feat1", "feat2", "feat3", "feat4", "feat5"],
    "targets-dataviz": ["title", "left_kpis", "right_top", "right_bottom"],
    "culture-city-gallery": ["title", "columns"],
    "invest-dataviz": ["title", "vbar_chart", "donut_chart", "right_table"],
    "livelihood-triad": ["title", "hero_photo", "safety", "ecology", "livelihood"],
    "problems-matrix": ["title", "gap_bars"],
    "waterfall-split": ["title", "waterfall", "right_panel"],
    "outlook-matrix": ["title", "hero_photo", "bottom_banner", "items"],
    "blueprint-arch": ["title", "roof", "base"],
    "radial-monolith": ["title", "hub", "branches", "right_monolith"],
    "multi-chart-wall": ["title", "top3", "vbar_chart", "donut_chart"],
    "center-pyramid": ["title", "tiers"],
    "three-col-photo": ["title", "columns"],
    "ascending-stairs": ["title", "steps"],
    "arrow-notched-rows": ["title", "rows"],
    "signpost-compare": ["title", "items"],
    "quadrant-focus": ["title", "quads"],
    "mech-hub": ["title", "cards"],
    "three-bands": ["title", "bands"],
    "diagnostic-rows": ["title", "rows"],
}

# 16 套主力通用骨架开箱即用 JSON 模板（供任意大模型直接领壳子填空，大幅降低写错字段概率）
LAYOUT_TEMPLATES: dict[str, dict[str, Any]] = {
    "cover": {
        "page_no": 1,
        "slug": "cover",
        "layout": "cover",
        "eyebrow": "ANNUAL REVIEW · 2026",
        "title": "2026 年度**核心业务**工作汇报",
        "subtitle": "阶段总结 · 重点突破 · 下阶段行动蓝图",
        "meta": "汇报部门 · 2026 年 12 月",
    },
    "ending": {
        "page_no": 9,
        "slug": "ending",
        "layout": "ending",
        "title": "凝心聚力 · 实干争先",
        "subtitle": "感谢聆听 · 敬请各位领导批评指正",
        "desc": "以结果为导向，以闭环促落实，全力确保年度各项目标高质量落地兑现",
        "pills": ["目标量化", "专班推进", "闭环督办", "质效双升"],
        "meta": "汇报部门 · 2026 年 12 月",
    },
    "dashboard-split": {
        "page_no": 2,
        "slug": "overview",
        "layout": "dashboard-split",
        "title": "核心经营指标完成总览",
        "header_sub": "年度复盘 · 稳中提质",
        "lead": "全年主要指标**全线跑赢目标**，结构持续优化",
        "kpis": [
            {"value": "246", "unit": "亿元", "label": "全年总规模", "icon": "trend"},
            {"value": "18.6", "unit": "%", "label": "同比增长率", "icon": "chart"},
            {"value": "98.5", "unit": "%", "label": "任务办结率", "icon": "check"},
            {"value": "95.2", "unit": "%", "label": "综合满意度", "icon": "user"},
        ],
        "left_panel": {
            "title": "重点指标完成台账",
            "pill": "核心数据",
            "table_headers": ["核心指标", "完成水平", "口径说明"],
            "table_rows": [
                {"name": "核心业务营收", "value": "128 亿元", "note": "超额完成年度目标"},
                {"name": "新增客户/主体", "value": "68 家", "note": "同比净增 14 家"},
                {"name": "降本增效成果", "value": "14.5 亿元", "note": "综合成本下降 8.2%"},
            ],
            "check_note": "全部关键指标均按序时进度实现闭环达标",
            "dual_grad_bar": [
                {"value": "96.4%", "label": "年度计划总达成率"},
                {"value": "+14.2%", "label": "核心板块同比增速"},
            ],
        },
        "right_panel": {
            "title": "关键能力跃升与推进路径",
            "pill": "质效并进",
            "gauges": [
                {"value": "98.5%", "name": "线上化率", "pct": 98.5, "sub": "高频流程提速", "red": True},
                {"value": "91.4%", "name": "转化率", "pct": 91.4, "sub": "项目落地提效", "red": False},
                {"value": "88.0%", "name": "达标率", "pct": 88.0, "sub": "质量管控稳定", "red": False},
            ],
            "chevrons": {
                "title": "三阶推进闭环",
                "items": [
                    {"title": "精准谋划", "sub": "清单化立项"},
                    {"title": "专班攻坚", "sub": "周调度破堵"},
                    {"title": "复盘闭环", "sub": "按季验收兑现"},
                ],
            },
            "hero_badge": {
                "badge": "0→1",
                "title": "重点领域实现标志性突破",
                "tags": ["流程提速 45%", "满意度 95%+", "零重大风险"],
            },
        },
    },
    "projects-dashboard": {
        "page_no": 3,
        "slug": "projects",
        "layout": "projects-dashboard",
        "title": "重点项目分布与投入排行",
        "header_sub": "结构拆解 · 主力板块拉动",
        "lead": "前三大主力方向合计贡献 **70.4%** 投入增量",
        "kpis": [
            {"value": "246", "unit": "亿元", "label": "累计完成投入", "red": True},
            {"value": "120", "unit": "个", "label": "统筹重点项目", "red": False},
            {"value": "108.5", "unit": "%", "label": "计划完成率", "red": True},
            {"value": "34", "unit": "个", "label": "年内竣工达效", "red": False},
        ],
        "left_chart": {
            "title": "各板块年度完成投入排行",
            "unit_label": "单位：亿元",
            "unit": " 亿元",
            "series": [
                {"label": "先进制造", "value": 78.5},
                {"label": "城市更新", "value": 56.2},
                {"label": "交通基建", "value": 38.4},
                {"label": "绿色能源", "value": 29.6},
                {"label": "民生教育", "value": 19.8},
            ],
        },
        "right_panel": {
            "title": "主力梯队与结构分析",
            "pill": "共 246 亿元",
            "top_chevrons": {
                "title": "三大主力板块（占比 70.4%）",
                "items": [
                    {"title": "先进制造 · 78.5亿", "sub": "占比 31.9%"},
                    {"title": "城市更新 · 56.2亿", "sub": "占比 22.8%"},
                    {"title": "交通基建 · 38.4亿", "sub": "占比 15.6%"},
                ],
            },
            "other_tiles": {
                "title": "其余协同板块",
                "items": [
                    {"name": "绿色能源", "value": "29.6亿"},
                    {"name": "民生教育", "value": "19.8亿"},
                    {"name": "数字基建", "value": "14.2亿"},
                    {"name": "生态文旅", "value": "9.3亿"},
                ],
            },
            "hero_badge": {
                "badge": "70.4%",
                "title": "主力板块发挥压舱石作用",
                "tags": ["制造 31.9%", "更新 22.8%", "基建 15.6%"],
            },
        },
        "bottom_banner": {"label": "调度机制", "text": "推行周调度、月晒单考核，滞后项目全部实现补欠赶超"},
    },
    "funnel-split": {
        "page_no": 4,
        "slug": "funnel",
        "layout": "funnel-split",
        "title": "项目全周期转化梯队与细分增速",
        "header_sub": "闭环管控 · 转化提速",
        "lead": "健全“**储备 → 签约 → 开工 → 达效**”四级推进机制",
        "kpis": [
            {"value": "320", "unit": "亿元", "label": "全年签约总额", "red": True},
            {"value": "86", "unit": "个", "label": "在建重点项目", "red": False},
            {"value": "91.4", "unit": "%", "label": "开工转化率", "red": True},
            {"value": "68", "unit": "家", "label": "新增规模主体", "red": False},
        ],
        "left_funnel": {
            "title": "四层转化漏斗",
            "pill": "闭环管控",
            "tiers": [
                {"main": "储备洽谈 · 142 个", "sub": "围绕主导链条绘制图谱"},
                {"main": "签约落地 · 46 个", "sub": "协议总额 320 亿元"},
                {"main": "开工建设 · 42 个", "sub": "审批提速 45%"},
                {"main": "投产达效 · 34 个", "sub": "新增年产值 118 亿元"},
            ],
            "left_items": [
                {"icon": "gear", "label": "要素保障", "val": "100% 匹配"},
                {"icon": "layers", "label": "载体支撑", "val": "42 万㎡"},
                {"icon": "spark", "label": "审批提速", "val": "+45%"},
            ],
            "right_items": [
                {"icon": "trend", "label": "新增产值", "val": "+118 亿"},
                {"icon": "leaf", "label": "绿电占比", "val": "64%"},
                {"icon": "flag", "label": "专班包保", "val": "全覆盖"},
            ],
        },
        "right_panel": {
            "title": "配套举措与细分板块增速",
            "pill": "集群成势",
            "rows": [
                {"title": "强链补链", "desc": "围绕核心链条提升本地配套率至 72%", "metric": "主力占比 68.5%"},
                {"title": "专班破堵", "desc": "协调解决用能、融资等堵点 114 项", "metric": "办结率 97.4%"},
            ],
            "chart_title": "重点细分板块年度增速（%）",
            "series": [
                {"label": "新能源储能", "value": 28.4},
                {"label": "智能装备", "value": 22.6},
                {"label": "数字服务", "value": 19.2},
                {"label": "绿色材料", "value": 14.8},
            ],
        },
    },
    "strategic-house": {
        "page_no": 5,
        "slug": "strategy",
        "layout": "strategic-house",
        "title": "下阶段重点工作三层战略架构",
        "header_sub": "体系谋划 · 一图统揽",
        "lead": "构建“**上层三引擎 + 中层双翼 + 底层三托盘**”工作格局",
        "top_engines": {
            "title": "上层引擎 · 三大核心增长主抓手",
            "pill": "01 — 03",
            "items": [
                {"num": "01", "title": "产业倍增", "desc": "延链补链做强主力业务", "metric": "目标 520 亿"},
                {"num": "02", "title": "项目攻坚", "desc": "滚动清单促开工达产", "metric": "固投 280 亿"},
                {"num": "03", "title": "创新赋能", "desc": "产学研转化与数字化升级", "metric": "新增 35 家"},
            ],
        },
        "mid_left": {
            "title": "中层双翼 · 改革提效与品质跃升",
            "pill": "04 — 05",
            "rows": [
                {"num": "04 · 提效", "title": "流程极简再造", "desc": "升级并联审批与免申即享服务闭环", "metric": "网办率 99%", "red": False},
                {"num": "05 · 提质", "title": "功能补短升级", "desc": "统筹片区更新与配套设施扩容", "metric": "新增绿地 48 万㎡", "red": False},
            ],
        },
        "mid_right": {
            "title": "核心抓手 · 低碳与数字治理",
            "pill": "06 · 闭环",
            "kpis": [
                {"value": "≥ 95%", "label": "达标优良率", "red": True},
                {"value": "100%", "label": "线上闭环率", "red": False},
            ],
            "desc": "以数字化底座打通业务协同、监测预警与绩效督办。",
            "tags": ["低碳转型", "一网统管", "闭环督办"],
        },
        "base_pillars": [
            {"num": "07", "title": "民生实事", "tag": "清单落实", "desc": "滚动实施年度重点实事清单", "metric": "办结率 100%"},
            {"num": "08", "title": "风险底线", "tag": "本质安全", "desc": "深化隐患排查与动态监测", "metric": "整改闭环 100%"},
            {"num": "09", "title": "队伍实干", "tag": "考核激励", "desc": "推行季度晾晒与赛马比拼", "metric": "专班全覆盖"},
        ],
    },
    "invest-dataviz": {
        "page_no": 6,
        "slug": "invest",
        "layout": "invest-dataviz",
        "title": "资金投入结构与改革绩效分析",
        "header_sub": "双图拆解 · 质效评估",
        "top3": [
            {"value": "186 亿", "label": "年度统筹总资金", "sub": "同比增 12.4%", "icon": "coin", "gold": True},
            {"value": "81.5%", "label": "重点项目资金执行率", "sub": "高于序时进度", "icon": "trend", "gold": False},
            {"value": "24 项", "label": "机制改革落地成果", "sub": "全口径验收", "icon": "spark", "gold": False},
        ],
        "vbar_chart": {
            "title": "四大资金来源 100% 堆叠占比",
            "note": "多元协同保障",
            "unit": " 亿",
            "series": [
                {"label": "社会资本", "value": 92.0},
                {"label": "专项融资", "value": 48.0},
                {"label": "财政统筹", "value": 30.0},
                {"label": "其他配套", "value": 16.0},
            ],
        },
        "donut_chart": {
            "title": "资金投向结构分布",
            "note": "聚焦实体与民生",
            "center_val": "186 亿",
            "center_lab": "总投入",
            "segments": [
                {"label": "产业升级", "value": 98, "display": "98 亿"},
                {"label": "基础设施", "value": 54, "display": "54 亿"},
                {"label": "公共服务", "value": 34, "display": "34 亿"},
            ],
        },
        "right_table": {
            "title": "关键改革与降本增效台账",
            "note": "可量化成效",
            "table_headers": ["重点领域", "核心实绩", "关键举措与支撑"],
            "rows": [
                {"area": "审批提速", "kpi": "-45%", "detail": "并联审批压缩项目开工筹备周期", "icon": "spark"},
                {"area": "要素降本", "kpi": "14.5 亿", "detail": "全年惠企减负资金直达主体", "icon": "coin"},
                {"area": "数字治理", "kpi": "98.5%", "detail": "高频政务服务全程线上网办", "icon": "layers"},
            ],
            "callouts": [
                {"val": "97.4%", "title": "企业诉求办结率", "sub": "专班跟办闭环", "red": True},
                {"val": "0.5 天", "title": "开办审批时限", "sub": "一表联办即结", "red": False},
            ],
            "progress": {"label": "年度资金执行总进度", "display": "81.5%", "pct": 81.5},
        },
    },
    "targets-dataviz": {
        "page_no": 7,
        "slug": "targets",
        "layout": "targets-dataviz",
        "title": "新年度核心目标与基期对比",
        "header_sub": "量化目标 · 双轨对照",
        "left_title": "三大综合发展目标",
        "left_kpis": [
            {"label": "核心规模增速", "value": "10%+", "sub": "稳进提质高于均值", "icon": "trend", "pct": 85},
            {"label": "重点项目固投", "value": "280 亿元", "sub": "同比再增 13.8%", "icon": "chart", "pct": 90},
            {"label": "群众满意度", "value": "96%+", "sub": "持续巩固高口碑", "icon": "heart", "pct": 96},
        ],
        "right_top": {
            "title": "关键指标双轨对比提升",
            "note": "上年基期 → 新年目标",
            "gauges": [
                {"value": "99%", "name": "政务网办率", "sub": "再升 0.5pt", "pct": 99},
                {"value": "95%+", "name": "空气优良率", "sub": "守牢生态线", "pct": 95},
            ],
            "bars": [
                {"name": "重点固投", "value": "280 亿", "base_pct": 76, "tgt_pct": 92, "base_label": "基期 246 亿", "delta": "+13.8%", "red": True},
                {"name": "新增主体", "value": "80 家", "base_pct": 70, "tgt_pct": 88, "base_label": "基期 68 家", "delta": "+17.6%", "red": False},
                {"name": "惠民实事", "value": "40 项", "base_pct": 78, "tgt_pct": 90, "base_label": "基期 36 项", "delta": "+4 项", "red": False},
            ],
        },
        "right_bottom": {
            "title": "底线保障目标清单",
            "note": "刚性约束",
            "table_headers": ["核心指标", "预期目标", "推进导向"],
            "rows": [
                {"name": "实事按期办结率", "value": "100%", "note": "清单化按季公示", "icon": "check"},
                {"name": "安全隐患整改率", "value": "100%", "note": "动态清零守底线", "icon": "shield"},
                {"name": "新增公办学位", "value": "4500 个", "note": "教育供给持续扩优", "icon": "user"},
            ],
        },
        "bottom_banner": {"label": "执行机制", "text": "实行月调度、季考评，确保各项预期目标高质量兑现"},
    },
    "problems-matrix": {
        "page_no": 4,
        "slug": "problems",
        "layout": "problems-matrix",
        "title": "核心短板诊断与行业头部对标剖析",
        "header_sub": "问题导向 · 哑铃差距与靶向破局",
        "gap_title": "五维能力对标差距（满格 = 行业头部 100%）",
        "gap_note": "空心圆 = 行业标杆",
        "gap_bars": [
            {"k": "高端人才密度", "v": "54%", "pct": 54, "red": True},
            {"k": "研发投入强度", "v": "62%", "pct": 62, "red": True},
            {"k": "品牌区域声量", "v": "68%", "pct": 68, "red": True},
            {"k": "数字化覆盖率", "v": "71%", "pct": 71, "red": False},
            {"k": "供应链响应度", "v": "80%", "pct": 80, "red": False},
        ],
        "diag_title": "短板根因剖析与靶向破局清单",
        "diag_note": "按优先级排序 · 零重复清单",
        "featured_diag": [
            {"num": "01", "title": "高附加值产品偏少", "key": "差距 -6.2pt", "desc": "中低端产能占比偏高，头部客户议价力不足", "action": "设立专项研发基金，年内落地 3 个拳头产品"},
            {"num": "02", "title": "跨部门协同仍有堵点", "key": "18% 手工流转", "desc": "部分审批与数据尚未打通，基层重复填报", "action": "全面推进系统对接与一表通用改革"},
        ],
        "pillar_diag": [
            {"num": "03", "title": "高端人才引育难", "stat": "缺口 26 人", "desc": "复合型研发与管理骨干紧缺", "action": "定向社招 + 校企联合培养", "red": True},
            {"num": "04", "title": "要素成本承压", "stat": "+4.8%", "desc": "用能与物流综合成本阶段性上行", "action": "集采锁价与履约仓网优化", "red": True},
            {"num": "05", "title": "品牌声量偏弱", "stat": "认知度 68%", "desc": "区域外市场影响力仍需破圈", "action": "内容矩阵联合达人破圈投放", "red": False},
        ],
        "takeaway": {
            "badge": "优先破局",
            "text": "集中资源先攻「人才密度（-46pt）」与「高附加值研发」，同步打通跨部门数据断点。",
            "tag": "头号攻坚 -46pt",
        },
    },
    "waterfall-split": {
        "page_no": 2,
        "slug": "waterfall",
        "layout": "waterfall-split",
        "title": "全域渠道营收贡献瀑布拆解",
        "header_sub": "业绩总览 · 结构贡献桥图",
        "lead": "全年总营收 **4.82 亿元**（同比 +23.4%），前三大渠道合计撑起 **80.5%** 核心盘",
        "waterfall": {
            "title": "五大渠道营收累积贡献桥（亿元）",
            "unit_label": "各分项累积至总计",
            "unit": "亿",
            "total_label": "Q4 总营收",
            "total_value": 4.82,
            "total_display": "4.82 亿",
            "items": [
                {"label": "私域企微", "value": 1.68, "sub": "第一支柱", "highlight": True},
                {"label": "抖音直播", "value": 1.24, "sub": "公域爆发"},
                {"label": "天猫旗舰", "value": 0.96, "sub": "货架基盘"},
                {"label": "线下门店", "value": 0.58, "sub": "体验承接"},
                {"label": "小红书", "value": 0.36, "sub": "种草蓄水"},
            ],
        },
        "right_panel": {
            "title": "渠道产出占比明细",
            "pill": "合计 4.82 亿元",
            "hero_badge": {
                "badge": "80.5%",
                "kicker": "CORE CONTRIBUTION",
                "title": "私域与内容电商主导增长盘",
                "desc": "私域企微单渠道占比达 34.9%，与抖音直播、天猫旗舰共同形成高确定性三驾马车。",
                "tags": ["企微 34.9%", "抖音 25.7%", "天猫 19.9%"],
            },
        },
    },
    "ascending-stairs": {
        "page_no": 5,
        "slug": "stairs",
        "layout": "ascending-stairs",
        "title": "五年能力跃升与里程碑演进",
        "header_sub": "阶梯进阶 · 步步夯实",
        "steps": [
            {"num": "01", "title": "筑基起步", "hero": "120 亿", "desc": "搭建核心业务底盘与标准流程", "tags": ["建机制"]},
            {"num": "02", "title": "提速扩张", "hero": "165 亿", "desc": "重点项目成批落地放量", "tags": ["扩规模"]},
            {"num": "03", "title": "结构升级", "hero": "210 亿", "desc": "高附加值与绿色板块占比突破", "tags": ["调结构"]},
            {"num": "04", "title": "数字赋能", "hero": "246 亿", "desc": "全流程在线协同提速 45%", "tags": ["提效能"]},
            {"num": "05", "title": "高位突破", "hero": "280 亿+", "desc": "迈向高质量发展新台阶", "tags": ["冲标杆"], "red": True},
        ],
    },
    "arrow-notched-rows": {
        "page_no": 6,
        "slug": "notched",
        "layout": "arrow-notched-rows",
        "title": "四大业务板块量化体检对比",
        "header_sub": "横向量化 · 靶向施策",
        "rows": [
            {"num": "01", "title": "核心制造", "sub": "主力压舱石", "metrics": [{"value": "78.5亿", "label": "年度投入", "warn": True}, {"value": "+14.2%", "label": "产值增速"}, {"value": "98%", "label": "达标率"}]},
            {"num": "02", "title": "城市更新", "sub": "宜居提质", "metrics": [{"value": "56.2亿", "label": "年度投入", "warn": True}, {"value": "24 个", "label": "小区改造"}, {"value": "3.8 万人", "label": "惠及群众"}]},
            {"num": "03", "title": "营商服务", "sub": "流程提速", "metrics": [{"value": "0.5 天", "label": "开办时限"}, {"value": "98.5%", "label": "网办率"}, {"value": "14.5亿", "label": "惠企兑现"}]},
            {"num": "04", "title": "生态环保", "sub": "绿色底色", "metrics": [{"value": "342 天", "label": "优良天数"}, {"value": "12 座", "label": "新增公园"}, {"value": "100%", "label": "水质达标"}]},
        ],
    },
    "signpost-compare": {
        "page_no": 7,
        "slug": "signpost",
        "layout": "signpost-compare",
        "title": "四维改革举措与阶段落点对比",
        "header_sub": "中轴路标 · 清晰落地",
        "items": [
            {"title": "机制破冰", "sign_text": "推行并联审批与容缺受理", "note_title": "落地成效", "note_text": "平均审批时限压缩 45%", "tags": ["流程再造"]},
            {"title": "要素直达", "sign_text": "建立惠企政策免申即享池", "note_title": "覆盖规模", "note_text": "全年直达资金 14.5 亿元", "tags": ["精准助企"]},
            {"title": "数字底座", "sign_text": "打通多部门高频数据壁垒", "note_title": "协同效率", "note_text": "网办率跃升至 98.5%", "tags": ["一网通办"]},
            {"title": "闭环考评", "sign_text": "实行红黄绿亮灯周调度", "note_title": "兑现结果", "note_text": "年度实事办结率 98.6%", "tags": ["刚性闭环"]},
        ],
        "bottom_banner": {"label": "总体导向", "text": "以小切口改革撬动大效能提升，做到件件有回音、事事有闭环"},
    },
    "three-col-photo": {
        "page_no": 8,
        "slug": "gallery",
        "layout": "three-col-photo",
        "title": "三大示范场景建设成果展示",
        "header_sub": "图文并茂 · 实景呈现",
        "columns": [
            {
                "title": "绿色低碳产业园",
                "tag": "智造高地",
                "icon": "factory",
                "rows": [
                    {"k": "新增规上企业", "v": "68 家", "red": True},
                    {"k": "园区绿电占比", "v": "64%", "red": False},
                ],
                "photo_path": "",
                "photo_placeholder": "可替换园区实拍图",
                "photo_caption": "标准厂房拎包入驻 · 链主引领成势",
            },
            {
                "title": "产城融合示范带",
                "tag": "城市更新",
                "icon": "city",
                "rows": [
                    {"k": "年度城建投入", "v": "56.2 亿", "red": True},
                    {"k": "打通断头路", "v": "5 条", "red": False},
                ],
                "photo_path": "",
                "photo_placeholder": "可替换城市更新实拍图",
                "photo_caption": "立体路网提速 · 宜居品质跃升",
            },
            {
                "title": "科创与人才社区",
                "tag": "创新驱动",
                "icon": "spark",
                "rows": [
                    {"k": "目标新增高企", "v": "35 家+", "red": True},
                    {"k": "中试平台", "v": "6 个", "red": False},
                ],
                "photo_path": "",
                "photo_placeholder": "可替换科创园区实拍图",
                "photo_caption": "花园式办公配套 · 集聚青年人才",
            },
        ],
        "bottom_banner": {"label": "示范引领", "text": "以点带面打造可复制、可推广的高质量发展样板"},
    },
    "highlights-infographic": {
        "page_no": 2,
        "slug": "highlights",
        "layout": "highlights-infographic",
        "title": "年度五大核心工作亮点",
        "header_sub": "年度全景复盘 · 稳中提质",
        "lead": "五大核心板块**协同发力、全线超额达标**",
        "feat1": {
            "num": "亮点 01 · 核心指标",
            "title": "三大核心指标全线跑赢年度目标",
            "sub": "增速稳居前列，质效同步向好",
            "chart_title": "核心指标同比增速对比",
            "chart_note": "同比全面抬升",
            "bars": [
                {"label": "重点固投完成额", "value": "+18.6%", "num": 18.6, "sub": "累计完成 246 亿元", "red": True},
                {"label": "规上工业增速", "value": "+14.2%", "num": 14.2, "sub": "主力板块拉动显著", "red": False},
                {"label": "核心产值增速", "value": "+9.8%", "num": 9.8, "sub": "高于目标 1.8 个百分点", "red": False},
            ],
        },
        "feat2": {
            "num": "02",
            "title": "效率提升与流程再造",
            "note": "提速降本双突破",
            "stats": [
                {"icon": "globe", "value": "0.5 天", "label": "平均审批时限"},
                {"icon": "coin", "value": "14.5 亿元", "label": "惠企减负兑现"},
            ],
            "highlight_badge": "标杆突破",
            "highlight_text": "推行并联审批，高频事项全程网办率提升至 98.5%",
        },
        "feat3": {
            "num": "03",
            "title": "项目招引与主体培育",
            "note": "链主引领 + 梯度成长",
            "hero_val": "破 320 亿",
            "hero_lab": "全年签约协议总额",
            "rows": [
                {"icon": "spark", "label": "亿元级项目", "value": "46 个", "red": False},
                {"icon": "layers", "label": "新增规模主体", "value": "68 家", "red": True},
                {"icon": "gear", "label": "专精特新", "value": "19 家", "red": False},
            ],
        },
        "feat4": {
            "num": "04",
            "title": "重点民生与基础突破",
            "note": "办结率创新高",
            "items": [
                {"badge": "标杆案例", "highlight": True, "title": "新建改扩建配套设施 6 处，新增优质供给 4200 个"},
                {"badge": "品质更新", "title": "完成片区微改造 24 个、新增绿地 12 处"},
                {"badge": "畅通保障", "title": "打通 5 条关键断头路，补齐公共设施短板"},
            ],
        },
        "feat5": {
            "num": "05",
            "title": "年度总达成与口碑",
            "note": "全口径闭环交付",
            "items": [
                {"icon": "check", "label": "实事办结率", "value": "98.6%", "sub": "36 项清单交付"},
                {"icon": "user", "label": "综合满意度", "value": "95.2%", "sub": "同比升 2.4pt"},
            ],
            "gauge": {"name": "年度目标完成率", "value": "96.4%", "unit": "超额达标", "pct": 96.4},
        },
    },
    "livelihood-triad": {
        "page_no": 6,
        "slug": "livelihood",
        "layout": "livelihood-triad",
        "title": "重点领域投入与治理实绩",
        "header_sub": "温度与质感并重",
        "lead": "统筹资源向重点领域倾斜，**关键指标同步交出高分答卷**",
        "hero_photo": {
            "photo_path": "assets/hero.jpg",
            "badge": "年度核心答卷",
            "main_num": "28 亿元",
            "main_sub": "年度重点专项统筹投入",
            "rows": [
                {"tag": "品质达标", "val": "优良 342 天", "desc": "优良率达 93.7%"},
                {"tag": "空间提质", "val": "12 处", "desc": "新增示范节点与配套"},
                {"tag": "惠及范围", "val": "3.8 万人", "desc": "24 个重点片区焕新"},
            ],
        },
        "safety": {
            "num": "01",
            "title": "资源保障 · 投入结构持续优化",
            "note": "重点保障到位",
            "fund_bars": [
                {"k": "核心专项统筹投入", "v": "19.6 亿元", "pct": 100, "sub": "占总投入 70%"},
                {"k": "配套升级专项投入", "v": "8.4 亿元", "pct": 62, "sub": "同步提质增效"},
            ],
            "callout": {"v": "36 项", "k": "年度清单办结", "sub": "按季公示验收"},
        },
        "ecology": {
            "num": "02",
            "title": "治理效能 · 服务提速与口碑双升",
            "note": "高效闭环",
            "gauges": [
                {"val": "98.6%", "pct": 98.6, "label": "按期办结率", "sub": "任务闭环销号"},
                {"val": "95.2%", "pct": 95.2, "label": "综合满意度", "sub": "提升 2.4pt"},
            ],
            "stats": [
                {"v": "98.5%", "k": "全程线上网办率", "sub": "高频事项提速", "red": False},
                {"v": "14.5 亿", "k": "全年助企兑现", "sub": "惠及 2100 家", "red": True},
            ],
        },
        "livelihood": {
            "num": "03",
            "title": "服务提速 · 打造一流效率标杆",
            "note": "专班响应解难题",
            "highlight": {"badge": "提速 45%", "v": "0.5 天", "k": "核心审批办结", "sub": "并联审批即办即结"},
            "stats": [
                {"v": "4200 个", "k": "新增优质供给", "sub": "布局更加均衡", "red": False},
                {"v": "114 项", "k": "化解急难堵点", "sub": "办结率 97.4%", "red": True},
            ],
        },
    },
    "culture-city-gallery": {
        "page_no": 6,
        "slug": "gallery3",
        "layout": "culture-city-gallery",
        "title": "三大重点板块实景成果展示",
        "header_sub": "实景呈现 · 数据印证",
        "columns": [
            {
                "num": "01",
                "title": "绿色智造园",
                "tag": "产业高地",
                "photo_path": "assets/photo1.jpg",
                "photo_label": "标准厂房投用与链主集聚",
                "hero_kpis": [{"v": "68 家", "k": "新增规上主体", "gold": True}, {"v": "64%", "k": "绿电占比"}],
                "details": [{"k": "年产值贡献", "sub": "主导产业拉动", "v": "+118 亿", "red": True}, {"k": "投用载体", "sub": "拎包入驻", "v": "42 万㎡"}],
                "foot_badge": "主引擎",
                "foot_text": "打造低碳智能制造核心承载区",
            },
            {
                "num": "02",
                "title": "品质示范带",
                "tag": "城市更新",
                "photo_path": "assets/photo2.jpg",
                "photo_label": "路网畅通与人居环境跃升",
                "hero_kpis": [{"v": "56.2 亿", "k": "年度投入", "gold": True}, {"v": "12 处", "k": "新增公园"}],
                "details": [{"k": "改造片区", "sub": "惠及 3.8 万人", "v": "24 个", "red": False}, {"k": "打通堵点", "sub": "通勤提速", "v": "5 条"}],
                "foot_badge": "宜居范",
                "foot_text": "推进产城融合与功能补短",
            },
            {
                "num": "03",
                "title": "科创人才区",
                "tag": "创新高地",
                "photo_path": "assets/photo3.jpg",
                "photo_label": "产学研转化与花园式办公",
                "hero_kpis": [{"v": "35 家+", "k": "目标新增高企", "gold": True}, {"v": "6 个", "k": "中试平台"}],
                "details": [{"k": "研发增速", "sub": "同比抬升", "v": "+19.2%", "red": True}, {"k": "引育团队", "sub": "青年骨干", "v": "120 人"}],
                "foot_badge": "新动能",
                "foot_text": "加速科技成果就地转化落地",
            },
        ],
    },
    "blueprint-arch": {
        "page_no": 7,
        "slug": "blueprint",
        "layout": "blueprint-arch",
        "title": "下阶段高质量发展总体工作蓝图",
        "header_sub": "锚定目标 · 清单化闭环推进",
        "lead": "",
        "roof": {
            "tag": "总体目标 · 稳进提质",
            "hero": "冲刺 10%+",
            "desc": "锚定产业倍增与品质跃升两大主线，推动质效双提升",
            "spine_kpis": [{"v": "280 亿元", "l": "重点项目固投"}, {"v": "40 项", "l": "年度实事清单"}],
            "spine_progress": {"label": "上年 246亿 → 新年 280亿", "delta": "+13.8% 跃升", "pct": 88},
            "mid_tag": "核心主线 · 质效并重",
            "mid_text": "坚持绿色转型与数字治理双赋能",
        },
        "base": {
            "left_tag": "推进节奏 · 挂图作战",
            "left_title": "周调度、月晒单、季考核 · 序时达效",
            "right_badge": "服务底盘 · 实干护航",
            "right_text": "网办率冲刺 99% · 满意度保持 96%+",
        },
        "pos_title": "两大核心发展定位",
        "pos_note": "智造高地 · 品质标杆",
        "positions": [
            {"icon": "factory", "title": "绿色智造产业高地", "sub": "推动主力产业集群成势，打造低碳示范园区", "kpi": "520 亿", "kpi_lab": "产值目标"},
            {"icon": "city", "title": "宜居品质示范标杆", "sub": "统筹更新改造与公共服务扩优，擦亮民生底色", "kpi": "96%+", "kpi_lab": "满意度目标"},
        ],
        "drv_title": "三大攻坚突破抓手",
        "drv_note": "项目 · 改革 · 实事",
        "drivers": [
            {"title": "01 项目攻坚", "val": "280 亿元", "pct": 92, "red": True, "desc": "统筹 135 个重点项目清单，力促 40 个当年投产"},
            {"title": "02 营商提效", "val": "99% 网办", "pct": 88, "red": False, "desc": "拓展免申即享覆盖面，审批环节再压减 30%"},
            {"title": "03 民生提质", "val": "40 件实事", "pct": 84, "red": True, "desc": "聚焦教育医疗与片区更新，100% 闭环兑现"},
        ],
        "card_title": "三大重点示范片区",
        "card_note": "实景示范 · 标杆引领",
        "city_cards": [
            {"photo": "assets/photo1.jpg", "metric": "68 家", "metric_lab": "新增规模主体", "tag": "绿电 64%", "title": "绿色智造产业园", "sub": "打造新能源装备核心承载区"},
            {"photo": "assets/photo2.jpg", "metric": "56.2 亿", "metric_lab": "年度更新投入", "tag": "路网提速", "title": "产城融合示范带", "sub": "打通断头路提升通勤效率"},
            {"photo": "assets/photo3.jpg", "metric": "35 家+", "metric_lab": "目标新增高企", "tag": "中试基地", "title": "科创与人才社区", "sub": "集聚创新团队与青年人才"},
        ],
    },
    "radial-monolith": {
        "page_no": 2,
        "slug": "radial",
        "layout": "radial-monolith",
        "title": "年度四大核心业务主线与全局总览",
        "header_sub": "全局脉络 · 辐射驱动",
        "lead": "以**四大核心抓手**辐射带动全年业绩跨越增长，关键指标全线超额达标",
        "hub": {"sub": "年度复盘", "title": "核心增长引擎"},
        "branches": [
            {"icon": "trend", "title": "主业扩容", "desc": "聚焦核心赛道实现规模与份额双突破，重点项目加速落地放量", "tags": ["增速 +26.8%", "第一支柱"]},
            {"icon": "spark", "title": "产品升级", "desc": "高毛利新品矩阵放量，带动整体盈利结构持续向上优化", "tags": ["高毛利", "结构优化"]},
            {"icon": "layers", "title": "数智赋能", "desc": "平台订阅与线上闭环提效，大幅缩短交付与服务响应周期", "tags": ["提效 28%", "续约 91.8%"]},
            {"icon": "shield", "title": "安全交付", "desc": "建立全周期标准化交付与风险巡检体系，口碑稳居行业前列", "tags": ["履约 98.2%", "零事故"]},
        ],
        "right_monolith": {
            "title": "年度经营总盘成绩单",
            "desc": "全年各项核心指标实现量质齐升，形成可持续发展底座。",
            "stats": [
                {"value": "6.40 亿", "label": "全年总营收（同比 +26.8%）"},
                {"value": "42 座", "label": "累计签约标杆园区（+35.5%）"},
            ],
            "chips": ["回款 94.6%", "续约 91.8%", "降本 14.2%", "减碳 31.6 万吨"],
        },
    },
    "multi-chart-wall": {
        "page_no": 3,
        "slug": "dataviz-wall",
        "layout": "multi-chart-wall",
        "title": "多维业务结构与区域增速数据墙",
        "header_sub": "多图混排 · 立体透视",
        "lead": "竖向柱图、多色环形占比与重点台账同屏联动，全景呈现业务结构优势",
        "top3": [
            {"label": "全年总营收", "value": "6.40 亿元"},
            {"label": "前三大板块占比", "value": "79.7%"},
            {"label": "并网装机总量", "value": "580 MW"},
        ],
        "vbar_chart": {
            "title": "核心板块营收规模对比",
            "pill": "单位：亿元",
            "unit": "亿",
            "series": [
                {"label": "光伏EPC", "value": 2.30},
                {"label": "工商储能", "value": 1.65},
                {"label": "微电网", "value": 1.15},
                {"label": "能碳SaaS", "value": 0.78},
            ],
        },
        "donut_chart": {
            "title": "营收结构占比环形图",
            "center_val": "6.40 亿",
            "center_lab": "全年总盘",
            "segments": [
                {"label": "光伏EPC", "value": 2.30, "display": "35.9%"},
                {"label": "工商储能", "value": 1.65, "display": "25.8%"},
                {"label": "微电网", "value": 1.15, "display": "18.0%"},
                {"label": "SaaS与运维", "value": 1.30, "display": "20.3%"},
            ],
        },
        "right_table": {
            "title": "重点区域与经营实绩台账",
            "pill": "全域提速",
            "table_headers": ["核心板块", "关键指标", "亮眼成效"],
            "rows": [
                {"area": "华东片区", "kpi": "+38.4%", "detail": "工商业储能爆发领跑全国"},
                {"area": "华南片区", "kpi": "+29.5%", "detail": "高耗能制造绿电替代提速"},
                {"area": "托管园区", "kpi": "1.45 亿", "detail": "42 座标杆园区稳定年化收益"},
                {"area": "度电降本", "kpi": "-14.2%", "detail": "综合能效与运维协同见效"},
            ],
            "progress": {"label": "前三大核心板块营收占比", "display": "79.7%", "pct": 79.7},
        },
    },
    "quadrant-focus": {
        "page_no": 4,
        "slug": "quadrant",
        "layout": "quadrant-focus",
        "title": "外部机遇与内部能力四象限研判",
        "header_sub": "四维透视 · 扬长补短",
        "lead": "以**四象限矩阵**统揽政策红利、自身优势、现实短板与外部风险，锚定破局主线",
        "center_badge": "四维研判",
        "quads": [
            {"title": "一、核心优势（巩固放大）", "pill": "优势底座", "red_first": False, "items": ["光储双核贡献超六成营收，标杆园区复制能力强", "现场安全运维得分 86%，客户年度续约率达 91.8%"], "tags": ["双核稳固", "高续约率"]},
            {"title": "二、战略机遇（抢抓窗口）", "pill": "增量风口", "red_first": True, "items": ["华东与华南高耗能园区绿电替代需求爆发（+30%+）", "能碳 SaaS 订阅与绿色金融模式打开第二增长曲线"], "tags": ["绿电爆发", "SaaS增量"]},
            {"title": "三、突出短板（靶向补齐）", "pill": "亟待攻坚", "red_first": True, "items": ["电芯与逆变器采购分散，成本控制对标头部落差 -48pt", "跨省项目交付模板不统一，标准化率仅 60%"], "tags": ["集采锁价", "标准交付"]},
            {"title": "四、潜在挑战（底线防范）", "pill": "风险预警", "red_first": False, "items": ["中小园区前期投资压力大，缺零首付金融工具", "复合型电力+碳交易架构师存在 18 人紧缺口"], "tags": ["绿色金融", "定向引才"]},
        ],
        "bottom_banner": {"label": "总体判断", "text": "以战略集采降本、标准交付提速与绿色金融破局，全面把市场风口转化为高质量确定性增长。"},
    },
    "center-pyramid": {
        "page_no": 4,
        "slug": "pyramid",
        "layout": "center-pyramid",
        "title": "三层递进业务体系与价值金字塔",
        "header_sub": "金字塔结构 · 立体拆解",
        "lead": "构建“**顶层高价值引领 + 中层主力放量 + 底层生态蓄水**”三层金字塔业务架构",
        "tiers": [
            {"center_title": "顶层引领", "center_sub": "高毛利标杆", "left_title": "智慧能碳 SaaS", "left_val": "0.78 亿元", "left_desc": "订阅续费增长快，打造高黏性数字化增值入口", "right_title": "全托管标杆园区", "right_val": "1.45 亿元", "right_desc": "42 座深度托管园区贡献稳定长期年化现金流"},
            {"center_title": "中层支柱", "center_sub": "核心增长盘", "left_title": "分布式光伏 EPC", "left_val": "2.30 亿元", "left_desc": "占比 35.9% 第一支柱，华东华南高速扩张", "right_title": "工商业储能系统", "right_val": "1.65 亿元", "right_desc": "占比 25.8% 高毛利引擎，削峰填谷需求旺盛"},
            {"center_title": "底层筑基", "center_sub": "全域流量入口", "left_title": "园区微电网改造", "left_val": "1.15 亿元", "left_desc": "夯实 580MW 并网装机基础，履约率达 98.2%", "right_title": "综合运维与绿证", "right_val": "0.52 亿元", "right_desc": "91.8% 客户续约率与 31.6 万吨年减碳口碑支撑"},
        ],
    },
    "outlook-matrix": {
        "page_no": 5,
        "slug": "outlook",
        "layout": "outlook-matrix",
        "title": "宏观形势研判、四大机遇与破题路径",
        "header_sub": "全景视界 · 顺势破局",
        "hero_photo": "assets/photo_wide.jpg",
        "ladder_title": "四维战略视野逐层聚焦",
        "ladder_note": "宏观 → 落地",
        "opp_panel_title": "四大核心机遇与增长势能",
        "opp_panel_note": "顺势而为 · 抢抓窗口",
        "chg_panel_title": "四大现实瓶颈与破题路径",
        "chg_panel_note": "靶向施策 · 闭环攻坚",
        "bottom_banner": {"badge": "总体研判", "main": "乘绿电东风 · 补链条短板", "text": "高耗能园区低碳转型进入爆发期，以集采、标准交付与金融工具抢占头部份额", "pills": ["冲刺 8.5 亿", "守住 32% 毛利", "零事故运行"]},
        "items": [
            {"dim": "产业趋势", "dim_sub": "绿电替代加速", "icon": "globe", "opp_tag": "华东+38.4%", "opp_title": "工商业储能爆发", "opp_desc": "峰谷价差扩大驱动园区光储一体化快速放量", "opp_focus": "主攻 5.2 亿光储盘", "chg_title": "供应链成本波动", "chg_desc": "电芯逆变器采购分散挤压 EPC 综合毛利", "chg_focus": "TOP3长协降本8%"},
            {"dim": "区域布局", "dim_sub": "省际复制提速", "icon": "city", "opp_tag": "华南+29.5%", "opp_title": "高耗能制造改造", "opp_desc": "外向型制造基地碳足迹倒逼绿电绿证采购", "opp_focus": "拓展20座新园区", "chg_title": "跨省交付周期长", "chg_desc": "各省并网审批与施工模板不统一拖慢工期", "chg_focus": "12套模板提速20%"},
            {"dim": "数字增值", "dim_sub": "软件定义能效", "icon": "spark", "opp_tag": "续约91.8%", "opp_title": "能碳 SaaS 商业化", "opp_desc": "托管园区沉淀海量负荷数据可转化节费分成", "opp_focus": "冲刺 1.5 亿订阅", "chg_title": "免费试用转化慢", "chg_desc": "客户对纯软件付费意愿弱，需绑定节能收益", "chg_focus": "按节费分成推广"},
            {"dim": "要素支撑", "dim_sub": "产融协同发力", "icon": "flag", "opp_tag": "履约98.2%", "opp_title": "绿色金融撬动", "opp_desc": "银行绿色信贷利率优惠助力中小园区轻资产上马", "opp_focus": "零首付方案落地", "chg_title": "复合人才存在缺口", "chg_desc": "电力工程与碳交易复合架构师缺口 18 人", "chg_focus": "校企班+核心引才"},
        ],
    },
}


def _collect_image_paths(obj: Any, path_prefix: str = "") -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(obj, list):
        for i, item in enumerate(obj):
            found.extend(_collect_image_paths(item, f"{path_prefix}[{i}]"))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            full_k = f"{path_prefix}.{k}" if path_prefix else k
            if k in ("photo", "photo_path", "hero_photo", "src") and isinstance(v, str) and v.strip():
                found.append((full_k, v.strip()))
            else:
                found.extend(_collect_image_paths(v, full_k))
    return found


def validate_spec(spec_path: Path) -> dict[str, Any]:
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    try:
        raw = json.loads(spec_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        return {
            "status": "FAIL",
            "errors": [{"location": str(spec_path), "rule": "invalid_json", "detail": f"JSON 解析失败：{exc}"}],
            "warnings": [],
        }

    if not isinstance(raw, dict):
        return {
            "status": "FAIL",
            "errors": [{"location": "$", "rule": "invalid_root", "detail": "根节点必须是 JSON 对象"}],
            "warnings": [],
        }

    meta = raw.get("meta") or {}
    theme = meta.get("theme", "sky_gov_red")
    if theme not in THEMES:
        errors.append({
            "location": "meta.theme",
            "rule": "unknown_theme",
            "detail": f"未知配色 '{theme}'。请从 12 套内置配色中选择：{', '.join(THEMES.keys())}",
        })

    slides = raw.get("slides")
    if not isinstance(slides, list) or not slides:
        errors.append({"location": "slides", "rule": "empty_slides", "detail": "slides 必须是非空数组"})
        return {"status": "FAIL", "errors": errors, "warnings": warnings}

    resolved = resolve_spec_assets(raw, spec_path.parent)
    seen_pages: set[int] = set()
    prev_layout = None

    for idx, slide in enumerate(resolved.get("slides", []), 1):
        loc = f"slides[{idx - 1}] (第{idx}页)"
        if not isinstance(slide, dict):
            errors.append({"location": loc, "rule": "invalid_slide", "detail": "每页必须是 JSON 对象"})
            continue

        page_no = slide.get("page_no", idx)
        if page_no in seen_pages:
            warnings.append({"location": loc, "rule": "duplicate_page_no", "detail": f"页码 page_no={page_no} 与前面重复"})
        seen_pages.add(page_no)

        layout = slide.get("layout", "")
        if layout not in SUPPORTED_LAYOUTS:
            hint = f"（已废弃，建议改用 {OBSOLETE_LAYOUT_HINTS[layout]}）" if layout in OBSOLETE_LAYOUT_HINTS else ""
            errors.append({
                "location": f"{loc}.layout",
                "rule": "unsupported_layout",
                "detail": f"不支持的骨架 '{layout}'{hint}。可用骨架请运行 render_deck.py --list-layouts 查看。",
            })
            continue

        if prev_layout and layout == prev_layout and layout not in ("cover", "ending"):
            warnings.append({
                "location": loc,
                "rule": "adjacent_same_layout",
                "detail": f"连续两页使用相同骨架 '{layout}'，建议更换骨架避免同质化。",
            })
        prev_layout = layout

        for req_key in REQUIRED_KEYS_BY_LAYOUT.get(layout, ["title"]):
            val = slide.get(req_key)
            if val is None or val == "" or val == [] or val == {}:
                tpl_hint = f"（可运行 validate_spec.py --template {layout} 获取标准模板）" if layout in LAYOUT_TEMPLATES else "（请参考 references/schema.md）"
                errors.append({
                    "location": f"{loc}.{req_key}",
                    "rule": "missing_required_field",
                    "detail": f"骨架 '{layout}' 缺少必填字段 '{req_key}'{tpl_hint}。",
                })

        if layout == "three-col-photo":
            for ci, col in enumerate(slide.get("columns", [])):
                if "items" in col and "rows" not in col:
                    errors.append({
                        "location": f"{loc}.columns[{ci}]",
                        "rule": "wrong_field_name",
                        "detail": "three-col-photo 每列必须使用 'rows': [{'k': '...', 'v': '...'}] 而不是 'items'。",
                    })
        elif layout == "ascending-stairs":
            steps = slide.get("steps") or []
            if len(steps) != 5:
                warnings.append({
                    "location": f"{loc}.steps",
                    "rule": "stair_count_mismatch",
                    "detail": f"ascending-stairs 固定 5 列阶梯，当前传了 {len(steps)} 项，建议恰好传 5 项。",
                })
        elif layout == "problems-matrix":
            rl = slide.get("radar_labels")
            if rl is not None and len(rl) != 5:
                warnings.append({
                    "location": f"{loc}.radar_labels",
                    "rule": "radar_count_mismatch",
                    "detail": f"五维雷达建议传恰好 5 个标签，当前为 {len(rl)} 个。",
                })

        for field_path, img_str in _collect_image_paths(slide, loc):
            if img_str.startswith(("http://", "https://", "data:", "file://")):
                continue
            if not Path(img_str).exists():
                warnings.append({
                    "location": field_path,
                    "rule": "missing_image",
                    "detail": f"图片文件不存在：{img_str}（渲染时将自动降级为同主题渐变底板；如需实景图请修正路径或生图保存至相对目录）",
                })

    status = "FAIL" if errors else ("WARN" if warnings else "PASS")
    return {
        "status": status,
        "spec": str(spec_path.resolve()),
        "theme": theme,
        "slide_count": len(slides),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="deck-spec.json 渲染前校验器 & 主力骨架 JSON 模板生成器")
    parser.add_argument("--spec", type=Path, help="输入 deck-spec.json")
    parser.add_argument("--list-templates", action="store_true", help="列出全部可直接领用的标准 JSON 骨架模板")
    parser.add_argument("--template", type=str, help="输出指定骨架的标准合法 JSON 模板（填 'all' 输出全套）")
    args = parser.parse_args()

    if args.list_templates:
        print(json.dumps({"count": len(LAYOUT_TEMPLATES), "templates": list(LAYOUT_TEMPLATES.keys())}, ensure_ascii=False, indent=2))
        return 0
    if args.template:
        if args.template == "all":
            print(json.dumps(LAYOUT_TEMPLATES, ensure_ascii=False, indent=2))
            return 0
        if args.template not in LAYOUT_TEMPLATES:
            print(json.dumps({
                "error": f"暂无 '{args.template}' 的内置模板",
                "available_templates": list(LAYOUT_TEMPLATES.keys()),
            }, ensure_ascii=False, indent=2))
            return 1
        print(json.dumps(LAYOUT_TEMPLATES[args.template], ensure_ascii=False, indent=2))
        return 0
    if not args.spec:
        parser.error("请提供 --spec <deck-spec.json>（或使用 --list-templates / --template <骨架名>）")

    rep = validate_spec(args.spec)
    print(json.dumps(rep, ensure_ascii=False, indent=2))
    return 1 if rep["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
