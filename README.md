# 圭臬 · 质量门禁（guinie）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`guinie` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义与工程映射

| 道统语义 | 工程映射 |
| --- | --- |
| 立圭为准，奉为圭臬 | L0 检查与发布前门禁的统一标尺：规则登记＋逐条执行＋报告聚合 |
| 圭不重立 | 规则表只增不覆盖：重名拒绝、非 callable 拒绝 |
| 尺不回缩 | 版本单调不减：回退与不可解析一律拦截，等版放行 |

## 这是什么

`Gate` 把散落各处的质量检查聚合成**一个门禁入口**：

1. **规则登记**——每条规则是 `callable(target) -> (ok, note)`；重名即拒绝，规则表只增不覆盖。
2. **逐条执行**——`run_all(target)` 跑完全部规则并聚合报告；规则自身崩坏视同失败，不中断其余规则。
3. **版本门**——内置 `version_monotonic(old, new)`：语义化版本单调不减，回退即不通过，落实「只增不覆盖」。

行为约定：空规则集 `run_all` 即通过（无门禁约束不等于违规）；报告的 `note` 一律字符串化，方便机器读取。

## 快速开始

```bash
python3 guinie_cli.py self   # 六项自检
python3 guinie_cli.py demo   # 发版门禁 + 回退拦截 + 崩坏计败演示
python3 -m unittest discover -s . -p "test_*.py"   # 全量用例
python3 examples/demo.py     # 端到端演示
```

```python
from guinie import Gate

g = Gate()
g.register("非空", lambda t: (bool(t), "非空检查"))
g.register("版本不回退", lambda t: Gate.version_monotonic("1.0.0", t))

report = g.run_all("1.2.0")   # {"passed": [...], "failed": [...], "ok": True}
```

## 六件套

- `guinie.py` 核心算子（纯标准库，零依赖）
- `guinie_cli.py` CLI（self / demo）
- `test_guinie.py` 13 项单测（报告聚合／只增不覆盖／版本单调／崩坏计败）
- `examples/demo.py` 端到端演示
- `tests/regression.md` 回归沉淀
- `README.md` 本文档

## 保存价值与利用方案

- **保存价值**：圭臬是「统一标尺」的最小实现——任何质量约束都能落成一条 `(ok, note)` 规则挂进同一道门，门禁语义（只增不覆盖、崩坏计败、版本单调）全部可单测验证。
- **利用方案**：①直接作各仓发布前准入的 L0 门禁内核（密钥闸、测试闸、版本闸各登记一条规则）；②与 verifyone（聚合验证）、luoshu（守恒校验）同谱互补：verifyone 管「结果对不对」，guinie 管「放行不放行」；③规则即函数的接口让新约束零成本接入，不须改门禁本体。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is guinie?**
圭臬 · 质量门禁（guinie） (guinie) — Gate 把散落各处的质量检查聚合成一个门禁入口：. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 guinie_cli.py self   # 六项自检
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
