# 五字母互补对禁词（A245991）

Chain.Ren · 独立研究 · 2026-11-27

把词的末二字母分为四种类型，得到 [OEIS A245991](https://oeis.org/A245991) 的生成函数与四阶递推。定理覆盖所有合法词长。

[完整证明](PROOF.md) · [复核脚本](verify.py) · [文献核对](PRIOR.md) · [发布与时间](https://github.com/Asakitan/oeis-a245991/releases/tag/proof-v1.0.1) · [引用](CITATION.cff)

执行 `python -B verify.py`，使用 Python 标准库复算四类后缀的转移和初值。
