---
name: guinie
description: 道统算子谱单算子仓：`guinie` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。
---

# 圭臬 · 质量门禁（guinie）

道统算子谱单算子仓：`guinie` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 何时使用

- 定位：道统算子谱单算子仓：`guinie` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://g
- 详细能力边界与用法以本仓 README 为权威说明。

## 最小用法

```bash
python3 guinie_cli.py self   # 六项自检
```

## 自检

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 全量用例
```
