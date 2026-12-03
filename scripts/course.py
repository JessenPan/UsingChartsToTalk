#!/usr/bin/env python3
"""Small, dependency-free helper for the practice-based chart course."""

from __future__ import annotations

import argparse
import json
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "progress" / "state.json"
SESSION_DIR = ROOT / "sessions"


def today() -> date:
    """Use the course's client timezone for review dates."""
    return datetime.now(ZoneInfo("Asia/Shanghai")).date()


def load_state() -> dict:
    return json.loads(STATE_PATH.read_text(encoding="utf-8"))


def save_state(state: dict) -> None:
    state["updated_at"] = today().isoformat()
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def cmd_status(_: argparse.Namespace) -> None:
    state = load_state()
    print(f"课程：{state['course']}")
    print(f"模块：{state['current_module']} {state['current_module_title']}")
    print(f"会话：{state['current_session']}")
    print(f"状态：{state['status']}")
    level = state.get("current_level")
    if level:
        label = level.get("label_zh", level.get("name", level["id"]))
        status = level.get("status", "")
        suffix = f"（{status}）" if status else ""
        print(f"等级：{level['id']} {label}{suffix}")
    print(f"下一步：{state['next_action']}")
    if state.get("review_queue"):
        print("到期复习：")
        for item in state["review_queue"]:
            print(f"- {item['date']} {item['prompt']}")


def cmd_next(args: argparse.Namespace) -> None:
    state = load_state()
    session_id = args.session or state["current_session"]
    target = SESSION_DIR / session_id
    target.mkdir(parents=True, exist_ok=True)
    path = target / f"{session_id}.md"
    if path.exists() and not args.force:
        print(f"已存在：{path}")
        print("直接打开该文件开始；如需覆盖，请加 --force。")
        return

    template = (SESSION_DIR / "templates" / "session.md").read_text(encoding="utf-8")
    content = (template.replace("{{id}}", session_id)
               .replace("{{title}}", state["current_module_title"])
               .replace("{{date}}", today().isoformat())
               .replace("{{module}}", state["current_module"]))
    path.write_text(content, encoding="utf-8")
    print(f"已创建：{path}")


def cmd_review(_: argparse.Namespace) -> None:
    state = load_state()
    queue = state.get("review_queue", [])
    if not queue:
        print("当前没有排队的复习卡。完成一次 session 后，把复习问题加入 progress/state.json。")
        return
    current_day = today().isoformat()
    due = [item for item in queue if item["date"] <= current_day]
    print(f"今天：{current_day}")
    if not due:
        print("暂无到期复习。")
        return
    for item in due:
        print(f"- {item['date']} | {item['prompt']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="用图表说话课程工作区助手")
    sub = parser.add_subparsers(dest="command", required=True)

    status = sub.add_parser("status", help="查看当前课程状态")
    status.set_defaults(func=cmd_status)

    next_cmd = sub.add_parser("next", help="生成当前会话模板")
    next_cmd.add_argument("--session", help="指定会话目录名")
    next_cmd.add_argument("--force", action="store_true", help="覆盖已有会话文件")
    next_cmd.set_defaults(func=cmd_next)

    review = sub.add_parser("review", help="查看到期复习卡")
    review.set_defaults(func=cmd_review)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
