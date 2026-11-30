# 回归沉淀（tests/regression.md）

## R1 门禁报告聚合回归（2026-11-30）

- 场景：run_all 逐条执行规则，通过/失败分册、任一失败整体不通过、规则崩坏计败不中断。
- 用例：`test_all_green_report`、`test_failed_rule_goes_to_failed`、`test_rule_exception_counts_as_failed`。
- 状态：3/3 绿。

## R2 只增不覆盖回归（2026-11-30）

- 场景：重名登记拒绝、非 callable 拒绝、规则表只增不减。
- 用例：`test_duplicate_register_rejected`、`test_non_callable_register_rejected`、`test_rules_only_grow`。
- 状态：3/3 绿。

## R3 版本单调回归（2026-11-30）

- 场景：语义化版本单调不减，回退与不可解析一律拦截；等版放行。
- 用例：`test_version_regression_rejected`、`test_version_equal_passes`、`test_version_int_input_rejected`。
- 状态：3/3 绿。
