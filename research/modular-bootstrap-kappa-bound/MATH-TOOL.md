# 数学工具建议

以下入口根据 Project meta repo 的 [MATH-TOOL.md](https://github.com/yuriever/Project/blob/a61bb152f788b99e7d9c07ee45c173789cef2b65/MATH-TOOL.md)整理。2026-09-22 已确认所列 Wolfram、Sage、Lean、Lake 及 uv 的本机可执行入口存在；使用时仍应核对当前环境、版本和所需组件。这些工具按研究需要选用。

## CAS

| 工具 | 本机入口 | 本题可考虑的用途 |
| --- | --- | --- |
| Wolfram Language | `$HOME/Project/Home/LocalEnv/bin/WolframKernel` | 带参数的积分变换、渐近展开、指数率的驻点与消元、精确代数和高精度探索 |
| SageMath | `/usr/local/bin/sage` | 有理数及代数数运算、多项式计算、精确线性代数；按需要选用区间或球算术 |
| Python | `uv run python` | 重跑已有有理数区间证书、参数探索、数据分析；按需要增加符号或高精度库 |

Wolfram 优先采用文件执行，保留参数域、假设、分支选择和关键表达式。例如，从本单元目录运行：

```sh
"$HOME/Project/Home/LocalEnv/bin/WolframKernel" -script <script.wl>
```

Sage 脚本可用：

```sh
/usr/local/bin/sage <script.sage>
```

Python 依赖通过 uv 管理，执行时使用 `uv run`；例如临时使用 SymPy：

```sh
uv run --with sympy python <script.py>
```

探索性数值计算可以帮助发现 κ 的候选值和瓶颈。若结论依赖严格符号判定或误差方向，应保留精确表达式、区间包络或解析误差界。已有输入中的证书大多使用 Python 标准库实现有理数区间运算，具体运行方式以各包的 README 和脚本参数为准。

## 形式化

Lean 与 Lake 的入口分别为 `$HOME/.elan/bin/lean` 和 `$HOME/.elan/bin/lake`，工具链由 elan 管理。需要查阅形式化基础时，从 [lean-2 的项目说明](../modular-bootstrap-conjecture-d-lean-2/output/README.md)、[定理陈述](../modular-bootstrap-conjecture-d-lean-2/output/THEOREM.md)和实际源码进入。

新增形式化实验放在本单元自己的目录，按需要固定工具链和依赖。共享的大型依赖可经 Lake override 复用；同机任务共享 CPU、内存和构建缓存，计算规模与并发量应按实际资源安排。
