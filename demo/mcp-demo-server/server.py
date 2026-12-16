#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
quant-research-mcp-demo / 演示用 MCP 服务骨架（stdio 传输）

⚠️ 声明：本文件仅为流程演示，不提供交易策略、买卖信号、行情预测，不承诺盈利，
不构成任何投资建议。回测与交易决策的风险由使用者自行承担。

刻意裁剪（演示版卡点，完整版不含这些限制）：
1. 单实验锁：一次只能跑一条实验，未 reset 前不允许开第二条。
   没有批量导入、没有批量参数对比、没有批量数据清洗。
2. 指标只有三项：期末净值、最大回撤、胜率。
   不提供卡玛比率、盈亏比、夏普、盈亏线等全套口径。

无第三方依赖，只用标准库。传输方式：stdio，逐行 JSON-RPC 2.0。
完整版咨询：cqxingtian@gmail.com
"""

import json
import os
import sys
import datetime

PROTOCOL_VERSION = "2024-11-05"
SERVER_NAME = "quant-research-mcp-demo"
SERVER_VERSION = "1.0.0"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "demo_data")
STATE_FILE = os.path.join(DATA_DIR, "state.json")


# ---------------------------------------------------------------- 状态与单实验锁
def _ensure_dir():
    os.makedirs(DATA_DIR, exist_ok=True)


def _load_state():
    _ensure_dir()
    if not os.path.exists(STATE_FILE):
        return {"case_used": False, "case": None}
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"case_used": False, "case": None}


def _save_state(state):
    _ensure_dir()
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def _lock_error():
    return (
        "演示版限制：当前已有一条实验记录，单实验模式不允许开第二条。\n"
        "如需继续（或批量跑多组参数），请先调用 reset_demo_case 清空，然后重启服务；"
        "或者使用完整版商业包（支持批量实验、全套指标、交叉校验、失败实验库）。"
    )


# ---------------------------------------------------------------- 指标计算（仅三项）
def compute_basic_metrics(trades, initial_capital=1.0):
    """
    trades: [{"pnl": float}, ...]  pnl 为该笔盈亏（可为负数）
    仅计算：期末净值、最大回撤、胜率
    """
    if not trades:
        raise ValueError("trades 不能为空")

    pnls = []
    for t in trades:
        if not isinstance(t, dict) or "pnl" not in t:
            raise ValueError("每笔交易需为 {\"pnl\": 数值} 结构")
        pnls.append(float(t["pnl"]))

    equity = initial_capital
    curve = [equity]
    for p in pnls:
        equity += p
        curve.append(equity)

    peak = curve[0]
    max_dd = 0.0
    for v in curve:
        if v > peak:
            peak = v
        if peak > 0:
            dd = (peak - v) / peak
            if dd > max_dd:
                max_dd = dd

    wins = sum(1 for p in pnls if p > 0)
    win_rate = wins / len(pnls)

    return {
        "trade_count": len(pnls),
        "final_equity": round(equity, 6),
        "max_drawdown": round(max_dd, 6),
        "win_rate": round(win_rate, 4),
        "_note": "演示版仅此三项指标；卡玛比率、盈亏比、夏普等属于完整版。",
    }


# ---------------------------------------------------------------- 工具实现
def tool_profile_read(args):
    path = args.get("path")
    if not path:
        return "请传入策略档案文件路径 path，例如 ../templates-sample/strategy-profile.md"
    if not os.path.isabs(path):
        path = os.path.join(BASE_DIR, path)
    if not os.path.exists(path):
        return "文件不存在：%s" % path
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    return "已读取策略档案：\n\n" + content


def tool_metrics_compute(args):
    state = _load_state()
    if state.get("case_used"):
        return _lock_error()

    trades = args.get("trades") or []
    initial = float(args.get("initial_capital", 1.0) or 1.0)
    try:
        metrics = compute_basic_metrics(trades, initial)
    except Exception as e:
        return "计算失败：%s" % e

    state["case_used"] = True
    state["case"] = {
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "initial_capital": initial,
        "metrics": metrics,
    }
    _save_state(state)
    return json.dumps(metrics, ensure_ascii=False, indent=2)


def tool_log_write(args):
    state = _load_state()
    if not state.get("case_used"):
        return "演示版限制：请先完成一次 metrics_compute，再写实验台账。"
    if state.get("log_written"):
        return "演示版限制：本次实验台账已写入一次，单实验模式不允许追加第二条记录。先 reset_demo_case 再重启服务。"

    entry_lines = [
        "# 实验台账（演示版单条记录）",
        "",
        "实验编号：DEMO-%s" % datetime.datetime.now().strftime("%Y%m%d%H%M%S"),
        "日期：%s" % datetime.date.today().isoformat(),
        "改动点：%s" % (args.get("change") or "（未填写）"),
        "结论：%s" % (args.get("conclusion") or "（未填写）"),
        "指标：%s" % json.dumps(state["case"]["metrics"], ensure_ascii=False),
        "",
        "> 演示版不支持批量实验与失败实验库分类管理，属于完整版能力。",
    ]
    out_path = os.path.join(DATA_DIR, "research_log_demo.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(entry_lines) + "\n")

    state["log_written"] = True
    _save_state(state)
    return "已写入演示台账：%s" % out_path


def tool_report_export(args):
    state = _load_state()
    if not state.get("case_used"):
        return "演示版限制：还没有实验数据，请先 metrics_compute。"
    m = state["case"]["metrics"]
    title = args.get("title") or "演示研究报告"
    report = "\n".join([
        "# %s" % title,
        "",
        "生成时间：%s" % datetime.datetime.now().isoformat(timespec="seconds"),
        "",
        "## 基础指标（演示版仅三项）",
        "- 交易笔数：%s" % m["trade_count"],
        "- 期末净值：%s" % m["final_equity"],
        "- 最大回撤：%s" % m["max_drawdown"],
        "- 胜率：%s" % m["win_rate"],
        "",
        "## 缺失项（完整版提供）",
        "- 卡玛比率、盈亏比、夏普等全套指标口径",
        "- 多样本交叉校验、过拟合嫌疑预警",
        "- 失败实验库、策略版本快照对比、报告自定义模板",
        "",
        "## 免责",
        "本报告仅为研究流程演示，不构成投资建议，不承诺任何盈利。",
    ])
    out_path = os.path.join(DATA_DIR, "report_demo.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    return report + "\n\n（已保存到 %s）" % out_path


def tool_reset(args):
    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)
    return "演示状态已清空。建议重启服务后再开始下一条实验（演示版无批量能力）。"


TOOLS = [
    {
        "name": "profile_read",
        "description": "读取一份策略档案 markdown 文件，返回内容。演示版不做档案结构化解析与版本快照。",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string", "description": "策略档案文件路径"}},
            "required": ["path"],
        },
    },
    {
        "name": "metrics_compute",
        "description": "对单条实验的交易序列计算基础指标（仅期末净值、最大回撤、胜率）。演示版单实验锁：只能跑一条，第二条需先 reset 并重启。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "trades": {
                    "type": "array",
                    "description": "交易序列，每项 {\"pnl\": 数值}",
                    "items": {
                        "type": "object",
                        "properties": {"pnl": {"type": "number"}},
                        "required": ["pnl"],
                    },
                },
                "initial_capital": {"type": "number", "description": "初始资金，默认 1"},
            },
            "required": ["trades"],
        },
    },
    {
        "name": "log_write",
        "description": "把本次实验结果写入演示版实验台账（仅一条记录）。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "change": {"type": "string", "description": "本次改动点"},
                "conclusion": {"type": "string", "description": "结论"},
            },
        },
    },
    {
        "name": "report_export",
        "description": "输出演示版研究报告草稿（只有三项指标，无交叉校验）。",
        "inputSchema": {
            "type": "object",
            "properties": {"title": {"type": "string", "description": "报告标题"}},
        },
    },
    {
        "name": "reset_demo_case",
        "description": "清空演示状态，用于开始下一条单实验。完整版支持批量，无需此步骤。",
        "inputSchema": {"type": "object", "properties": {}},
    },
]

HANDLERS = {
    "profile_read": tool_profile_read,
    "metrics_compute": tool_metrics_compute,
    "log_write": tool_log_write,
    "report_export": tool_report_export,
    "reset_demo_case": tool_reset,
}


# ---------------------------------------------------------------- JSON-RPC 主循环
def _send(msg):
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _result(req_id, result):
    _send({"jsonrpc": "2.0", "id": req_id, "result": result})


def _error(req_id, code, message):
    _send({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}})


def handle(msg):
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    if method == "initialize":
        _result(req_id, {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
        })
        return
    if method in ("notifications/initialized", "initialized"):
        return
    if method == "ping":
        _result(req_id, {})
        return
    if method == "tools/list":
        _result(req_id, {"tools": TOOLS})
        return
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        handler = HANDLERS.get(name)
        if not handler:
            _error(req_id, -32602, "Unknown tool: %s" % name)
            return
        try:
            text = handler(args)
            _result(req_id, {"content": [{"type": "text", "text": text}], "isError": False})
        except Exception as e:
            _result(req_id, {"content": [{"type": "text", "text": "工具执行异常：%s" % e}], "isError": True})
        return

    if req_id is not None:
        _error(req_id, -32601, "Method not found: %s" % method)


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue
        handle(msg)


if __name__ == "__main__":
    main()
