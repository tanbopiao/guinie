#!/usr/bin/env python3
"""圭臬 CLI：self 自检 / demo 演示，零依赖。"""

import argparse
import sys

from guinie import Gate


def _rule_nonempty(t):
    return bool(t), "非空检查"


def _rule_len_ge(n):
    def rule(t):
        try:
            return len(t) >= n, f"len={len(t)} >= {n}"
        except TypeError:
            return False, f"无长度语义：{type(t).__name__}"
    return rule


def _rule_version_gate(old):
    def rule(t):
        return Gate.version_monotonic(old, t)
    return rule


def cmd_self() -> int:
    g = Gate()
    g.register("非空", _rule_nonempty)
    g.register("长度", _rule_len_ge(2))
    g.register("版本门", _rule_version_gate("0.1.0"))
    checks = [
        ("全绿报告", _check(lambda: g.run_all("0.1.1")["ok"] is True)),
        ("失败入册", _check(lambda: not g.run_all("")["ok"])),
        ("版本回退拦截", _check(lambda: _failed_rule(g.run_all("0.0.9"), "版本门"))),
        ("版本等值放行", _check(lambda: not _failed_rule(g.run_all("0.1.0"), "版本门"))),
        ("重名拒绝", _check(lambda: _raises(lambda: g.register("非空", _rule_nonempty)))),
        ("空规则集即过", _check(lambda: Gate().run_all("anything")["ok"] is True)),
    ]
    ok = True
    for name, passed in checks:
        print(f"  {'PASS' if passed else 'FAIL'}  {name}")
        ok = ok and passed
    print(f"自检: {'全绿' if ok else '未通过'}")
    return 0 if ok else 1


def cmd_demo() -> int:
    g = Gate()
    g.register("非空", _rule_nonempty)
    g.register("长度≥2", _rule_len_ge(2))
    g.register("版本不回退", _rule_version_gate("1.0.0"))

    for target, label in (("1.2.0", "正常发版"), ("0.9.0", "版本回退"), ("", "空串")):
        report = g.run_all(target)
        verdict = "通过" if report["ok"] else "拦截"
        print(f"[{label}] target={target!r} → {verdict}")
        for f in report["failed"]:
            print(f"    拦截项 {f['rule']}: {f['note']}")

    bad = Gate()
    bad.register("炸裂", lambda t: 1 / 0)
    report = bad.run_all(None)
    print(f"[规则崩坏] → 拦截（{report['failed'][0]['note']}）")
    return 0


def _check(fn) -> bool:
    try:
        return bool(fn())
    except Exception:
        return False


def _failed_rule(report, name) -> bool:
    return any(f["rule"] == name for f in report["failed"])


def _raises(fn) -> bool:
    try:
        fn()
        return False
    except (ValueError, TypeError):
        return True


def main() -> int:
    parser = argparse.ArgumentParser(description="圭臬 · L0 检查与发布前门禁")
    parser.add_argument("command", choices=["self", "demo"])
    args = parser.parse_args()
    return {"self": cmd_self, "demo": cmd_demo}[args.command]()


if __name__ == "__main__":
    sys.exit(main())
