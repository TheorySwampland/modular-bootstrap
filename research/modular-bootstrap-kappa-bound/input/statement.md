# 研究问题

## 约定

左右中心荷分别为 c_L = c_R = c，总中心荷为 2c。设

\[
a=\frac{c-1}{12},\qquad
\Delta=h+\bar h,\qquad J=h-\bar h,\qquad E=\Delta-a.
\]

现有精确开隙构造取 b = κa，并使首个非真空 Virasoro primary 的总维数为

\[
\Delta_1=a+b=(1+\kappa)a,
\qquad
\frac{\Delta_1}{c}\longrightarrow\frac{1+\kappa}{12}.
\]

κ 必须在选择无界中心荷族之前固定。以固定 b 或固定 cutoff 而令 a 趋于无穷，只能得到 κ 趋于零，不能据此扩大固定正 κ 的可行范围。Δ₁ 是所有自旋的 primary gap；指定一个标量原子时，还需控制其他自旋和其余谱的低能支撑。

每个最终谱保留以下条件：指定的 Virasoro 真空特征标且真空唯一；非真空左右权重均正；正整数重数和整数自旋；离散且局部有限；所有正温度下热收敛；同一配分函数在整个上半平面满足完整 S、T 模不变性；所有非真空态满足含边界的 pure 条件 E ≥ |J|。精确定义和字符归一化沿用 [lean-2 的题面](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/statement.md)与 [Contract.lean](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean)。不另外要求 OPE 或高 genus 一致性。

## 优化范围

围绕现有 MWK 起点、完整模修补和正整数离散化机制开展研究。允许改变辅助参数、保护区域、初始化、anchor、节点选择和修补调度，也允许发展新的分析方法或构造变体；新的谱仍须满足上面的完整条件。

给出上界时，应明确所覆盖的构造族。设 \(\mathfrak C(c)\) 为某个明确规定的、单侧中心荷为 c 的构造输出类，可用

\[
\kappa_*(\mathfrak C)=\sup\left(\{0\}\cup\left\{\kappa>0:\quad
\exists c_n\to\infty,\ \exists (Z_n),\quad
\forall n,\ Z_n\in\mathfrak C(c_n),\quad
\Delta_1(Z_n)\ge(1+\kappa)\frac{c_n-1}{12}
\right\}\right)
\]

表达其渐近能力。研究中应在定理里说明 \(\mathfrak C\) 的选择自由和限制；若得到每个充分大中心荷都成立的结论，保留这一更强量词。现有精确 gap 族是此定义的特例。若改进构造只证明 gap 比值的下极限至少为 1 + κ，则每个更小的固定参数都可实现，从而仍给上确界提供下界；该渐近结论与固定 κ 的端点实现应分别表述。

需要区分三类结论：

* 充分可行性：构造出某个固定 κ 的完整谱族，或证明一个开区间都可行，从而给 \(\kappa_*(\mathfrak C)\) 提供下界。
* 构造上界：对规定构造族的所有允许选择证明 \(\kappa_*(\mathfrak C)\le K\)。只排除一个估计方案或一组辅助参数时，按该较窄范围表述。
* 普适谱上界：结论覆盖全部可容许 pure torus 谱；这是更广的命题，其证据必须覆盖相应谱类。

扩大构造族后，原族的上界需要重新判断。给出上确界也不自动决定端点可达性。有限中心荷、有限导数、有限自旋或有限矩阵实验可以提供线索，但其推广需要相应论证。
