"""端到端演示：登记门禁规则 → 逐条执行 → 报告聚合 → 回退拦截 → 崩坏计败。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from guinie import Gate


def nonempty(t):
    return bool(t), "非空检查"


def version_gate(t, old="1.0.0"):
    return Gate.version_monotonic(old, t)


def main() -> None:
    g = Gate()
    g.register("非空", nonempty)
    g.register("版本不回退", version_gate)

    for target, label in (("1.2.0", "正常发版"), ("0.9.0", "版本回退")):
        report = g.run_all(target)
        print(f"[{label}] {target!r} → {'通过' if report['ok'] else '拦截'}")
        for f in report["failed"]:
            print(f"    {f['rule']}: {f['note']}")

    bad = Gate()
    bad.register("炸裂", lambda t: 1 / 0)
    report = bad.run_all(None)
    print(f"[规则崩坏] → 拦截（{report['failed'][0]['note']}）")


if __name__ == "__main__":
    main()
