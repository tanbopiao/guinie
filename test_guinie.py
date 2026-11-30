import unittest
from guinie import Gate

class T(unittest.TestCase):
    def test_all_green_report(self):
        g = Gate()
        g.register("非空", lambda t: (bool(t), "非空检查"))
        g.register("长度", lambda t: (len(t) >= 2, f"len={len(t)}"))
        r = g.run_all("玄圭")
        self.assertTrue(r["ok"])
        self.assertEqual(len(r["passed"]), 2)
        self.assertEqual(r["failed"], [])

    def test_failed_rule_goes_to_failed(self):
        g = Gate()
        g.register("恒假", lambda t: (False, "此路不通"))
        g.register("恒真", lambda t: (True, "放行"))
        r = g.run_all(object())
        self.assertFalse(r["ok"])
        self.assertEqual([f["rule"] for f in r["failed"]], ["恒假"])
        self.assertEqual([p["rule"] for p in r["passed"]], ["恒真"])

    def test_version_regression_rejected(self):
        self.assertFalse(Gate.version_monotonic("1.2.3", "1.2.2")[0])
        self.assertTrue(Gate.version_monotonic("1.2.3", "1.2.4")[0])
        self.assertTrue(Gate.version_monotonic("1.2", "1.2.1")[0])
        self.assertFalse(Gate.version_monotonic("1.02", "1.2")[0])   # 非法版本不可解析
        self.assertFalse(Gate.version_monotonic("1.0", None)[0])

    def test_empty_ruleset_trivially_passes(self):
        g = Gate()
        r = g.run_all("anything")
        self.assertTrue(r["ok"])
        self.assertEqual(r["passed"], [])
        self.assertEqual(r["failed"], [])

    def test_rule_exception_counts_as_failed(self):
        g = Gate()
        g.register("炸裂", lambda t: 1 / 0)
        r = g.run_all(None)
        self.assertFalse(r["ok"])
        self.assertIn("ZeroDivisionError", r["failed"][0]["note"])

    def test_duplicate_register_rejected(self):
        g = Gate()
        g.register("同规", lambda t: (True, ""))
        with self.assertRaises(ValueError):
            g.register("同规", lambda t: (False, ""))

    def test_describe_reports_rule_count(self):
        g = Gate()
        g.register("甲", lambda t: (True, ""))
        d = g.describe()
        self.assertEqual(d["name"], "guinie")
        self.assertEqual(d["rules"], 1)

    def test_non_callable_register_rejected(self):
        g = Gate()
        with self.assertRaises(TypeError):
            g.register("坏规", "not-callable")

    def test_version_equal_passes(self):
        ok, _ = Gate.version_monotonic("1.2.3", "1.2.3")
        self.assertTrue(ok)

    def test_version_int_input_rejected(self):
        ok, detail = Gate.version_monotonic("1.0", 2)
        self.assertFalse(ok)
        self.assertIn("不可解析", detail)

    def test_report_notes_are_strings(self):
        g = Gate()
        g.register("计数", lambda t: (True, 42))
        r = g.run_all("x")
        self.assertIsInstance(r["passed"][0]["note"], str)

    def test_rules_only_grow(self):
        g = Gate()
        before = len(g.rules)
        g.register("新规", lambda t: (True, ""))
        self.assertEqual(len(g.rules), before + 1)

if __name__ == "__main__":
    unittest.main()
