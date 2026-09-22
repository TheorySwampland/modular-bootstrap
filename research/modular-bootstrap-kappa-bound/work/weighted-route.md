# 加权修补路线：精确源指数与下一条缺失估计

本记录研究现有完整 MWK 修补的加权源估计。已完整阅读本单元 `ENTRY.md`、`input/statement.md`、第 10、11 轮推导，以及第 18 轮的模性对偶论证。以下新结论是源积分和充分指数模型的解析计算；没有证明新的 κ 可行区间，没有把模型的极值当作谱上界。

## 来源与适用范围

主要输入是 [第 10 轮](../input/source/round-19/inputs/round10/analysis.md)、[第 11 轮](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md)、[第 12 轮](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/analysis.md)和[第 18 轮](../input/source/round-18/analysis.md)。它们的 canonical completion、全自旋核界、正 Gram 压缩及阈值和 anchor 恒等式仍是明确的分析依赖。

写

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E\ge|J|,\ E>0,\ \mathcal S(E,J)\le2\sqrt B\},
\]

\[
\mathcal W_{B,q}(\nu)=\sum_J\int_{\Omega_B}
\exp\!\left(q\sqrt{B^2-BE+J^2/4}\right)d|\nu_J|(E).
\]

现有完整修补满足某个固定多项式前因子乘 \((e+2)^2\mathcal W_{B,q}(\nu)\) 的外部点态估计，每个固定 \(q>4\pi\) 可由适当固定的几何和充分大的起始尺度实现。改变 \(q\) 以下的推导只是条件计算，不能自行证明该修补估计。

## 全自旋源极值的精确化简

令

\[
u=\frac{E+\sqrt{E^2-J^2}}2,\qquad
v=\frac{E-\sqrt{E^2-J^2}}2.
\]

则 \(u\ge v\ge0\)、\(E=u+v\)、\(J^2=4uv\)，并且

\[
\mathcal S(E,J)=2\sqrt u,\qquad
B^2-BE+J^2/4=(B-u)(B-v).
\]

因此对每个 \(0<E\le b<B\)，

\[
2\pi\sqrt a\mathcal S(E,J)+q\sqrt{B^2-BE+J^2/4}
\le4\pi\sqrt{au}+q\sqrt{B(B-u)},\qquad0\le u\le b.
\tag{1}
\]

右侧恰好是另一个源点 \((u,0)\) 的指数。反过来，每个标量点 \((u,0)\)、\(0<u\le b\) 都在原源域中。所以有精确恒等式

\[
\boxed{\sup_{0<E\le b,\ |J|\le E}
\left[2\pi\sqrt a\mathcal S(E,J)+q\sqrt{B^2-BE+J^2/4}\right]
=\max_{0\le x\le b}\left[4\pi\sqrt{ax}+q\sqrt{B(B-x)}\right].}
\tag{2}
\]

自旋仍取整数；上界对更大的连续自旋集合成立，下界只需整数自旋 \(J=0\)。不需要第 11 轮为固定 \(E\) 推导的自旋单调性条件。这里允许把非标量点换成一个更低能量的标量点，而不要求同一能量切片的最大值在标量行。

取 \(b=\kappa a\)、\(B=\beta a\)、\(r=q/(4\pi)\)，其中 \(0<\kappa<\beta\)。定义

\[
M_r(\kappa,\beta)=\max_{0\le x\le\kappa}
\left[\sqrt x+r\sqrt{\beta(\beta-x)}\right],
\qquad x_0=\frac{\beta}{1+r^2\beta}.
\]

微分或对 \((\sqrt x,\sqrt{\beta-x})\) 使用 Cauchy–Schwarz 得

\[
\boxed{M_r(\kappa,\beta)=
\begin{cases}
\sqrt\kappa+r\sqrt{\beta(\beta-\kappa)},&\kappa\le x_0,\\
\sqrt{\beta(1+r^2\beta)},&\kappa\ge x_0.
\end{cases}}
\tag{3}
\]

这是全部源域的极值，不是有限自旋或有限网格实验。

## 实际删隙源的加权质量率

设 \(\nu_b=-(\mu_a^{\rm base})_{0<E\le b}\)，采用第 11、18 轮中相同的 MWK 真空源、余项和可选 theta 质量界。固定 \(q>0\)、\(0<\kappa<\beta\) 后，

\[
\boxed{\lim_{a\to\infty}\frac1a\log\mathcal W_{\beta a,q}(\nu_{\kappa a})
=4\pi M_{q/(4\pi)}(\kappa,\beta).}
\tag{4}
\]

上界由式 (2)、真空源界 \(|q^{\rm vac}_{a,J}(E)|\le1100aE\exp(2\pi\sqrt a\mathcal S(E,J))\) 以及 \(\sum_J\int_0^b E\,d\omega_J\le3b^2\) 得到。标量零端点的 \(E\) 因子保留，因此不存在把无限参考质量直接积分的错误。theta 低能原子数量至多多项式阶，其权重至多 \(e^{qB}\)；式 (3) 的极值至少为该指数。

下界只需标量行，在极值能量 \(E=a\min(\kappa,x_0)\) 的固定宽度单侧邻域积分。该能量与 \(a\) 成正比，精确 denominator-one 真空因子为

\[
q^{(1)}_{a,0}(E)=2D_a(E)^2,
\]

\[
D_a(E)=\tfrac12e^{2\pi\sqrt{aE}}
\left(1-e^{-2\pi(\sqrt a-\sqrt{a-2})\sqrt E}\right)
\left(1-e^{-2\pi(\sqrt a+\sqrt{a-2})\sqrt E}\right).
\]

在任意固定正比值 \(E/a\) 附近，两个括号给出严格正的次指数前因子；非首项余项的真空指数减半，不能抵消此局部正贡献。标量参考权重 \(dE/E\) 只贡献多项式因素。式 (4) 因而是依赖已列真空公式的实际加权质量等式，而不只是对某个上界表达式的优化。

结论是：保持这一个绝对加权源范数时，更仔细地做自旋求和或源积分不能改善领先指数。新收益必须出现在实际修补响应、输出位置依赖、源符号抵消或构造本身。

## 完整充分模型的精确端点

临界外部真空比较指数为 \(4\pi\sqrt\beta\)。所以相同绝对范数模型的最有利领先相对误差率为

\[
4\pi\bigl[M_r(\kappa,\beta)-\sqrt\beta\bigr].
\tag{5}
\]

若 \(\kappa\ge x_0\)，式 (3) 使其严格正。故负率必须处于标量端点分支。事实上端点式严格小于 \(\sqrt\beta\) 自动排除另一分支：端点函数在 \([x_0,\beta]\) 上严格凹，且在 \(\beta\) 等于 \(\sqrt\beta\)，在 \(x_0\) 大于它。

令 \(t=\sqrt{\kappa/\beta}\in(0,1)\)。负率等价于

\[
r\sqrt\beta\sqrt{1-t^2}<1-t.
\]

因此该模型可取的 \(\kappa\) 上确界是

\[
\boxed{K(q)=\left(\frac{4\pi}{q}\right)^2
\frac{5\sqrt5-11}{2}.}
\tag{6}
\]

证明是最大化 \(t^2(1-t)/(1+t)\)；其唯一内部极大点为 \(t_*=(\sqrt5-1)/2\)。临界保护尺度是

\[
\beta_*(q)=\left(\frac{4\pi}{q}\right)^2(\sqrt5-2),
\qquad \kappa_*(q)=t_*^2\beta_*(q).
\]

在这个模型点，\(\kappa_*(q)<x_0\) 有严格余量，对全部 \(q>0\) 成立。故不需要在优化后再补一个可能改变答案的源单调性约束。

在不等式边界上，指数率为零；本计算不处理多项式前因子，也不证明端点可行。现有 \(q>4\pi\) 家族只恢复黄金比例开区间。若另行证明每个固定 \(q>2\pi\) 的完整修补估计，并保留初始化、阈值、anchor、正矩求积和完整极限条件，则相同模型将给出

\[
0<\kappa<4\kappa_{\rm golden}=10\sqrt5-22,
\qquad \beta_*(2\pi)=4\sqrt5-8.
\tag{7}
\]

式 (7) 是缺失估计的条件性收益，不是已经获得的可行范围。它与第 18 轮只证明 \(q\ge2\pi\) 的必要条件相容，但必要条件没有证明 \(q=2\pi\) 或附近可达。

## 固定阶 thermal 见证的指数能力

第 18 轮给出的三次 thermal 多项式产生实际源的相对误差下界率

\[
-2\pi(1-\sqrt\kappa)^2\qquad(0<\kappa<\beta<1).
\tag{8}
\]

固定提高 thermal 导数阶数不能改善这个领先指数。下面的限定命题说明原因。

固定次数上界 \(d\)。考虑自对偶点 thermal 测试的子类

\[
v_a(E)=p_a(E/a)e^{-2\pi E},\qquad
\deg p_a\le d,\qquad \max_m|[x^m]p_a|=1.
\]

允许系数随 \(a\) 变化；其中实际来自模性零泛函的多项式只是这个更大类的子集。取第 18 轮的临界比较

\[
H_{a,J}(E)=\frac{\epsilon}{(a+E+1)^{10}}
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad \epsilon>0,
\]

并设 \(D_a(p)=\sum_J\int_{\Omega_{\beta a}^c}|v_a(E)|H_{a,J}(E)d\omega_J(E)\)。则存在只依赖固定参数和 \(d\) 的多项式因素，使

\[
\left|\sum_J\int v_a(E)d\nu_{\kappa a,J}(E)\right|
\le\operatorname{poly}(a)e^{(4\pi\sqrt\kappa-2\pi\kappa)a},
\]

\[
D_a(p)\ge\operatorname{poly}(a)^{-1}e^{2\pi a}.
\tag{9}
\]

第一式利用 \(4\pi\sqrt x-2\pi x\) 在 \([0,\kappa]\)、\(\kappa<1\) 上递增，以及 \(|p_a(x)|\le(d+1)\max(1,x^d)\)。第二式只取外部标量区间 \(E=a+\sqrt a\,z\)、\(|z|\le1\)。该区间在 \(\beta<1\) 时最终位于保护区外，且

\[
-2\pi E+4\pi\sqrt{aE}=2\pi a+O(1)
\]

在区间上一致成立。令 \(P_a(z)=p_a(1+z/\sqrt a)\)。有限维多项式空间的系数范数与 \(L^1([-1,1])\) 范数等价，而平移、伸缩的三角系数变换给出

\[
\int_{-1}^1|P_a(z)|\,dz\ge c_d a^{-d/2}.
\]

例如，把 \(p_a(x)=P_a(\sqrt a(x-1))\) 展开，每个 \(p_a\) 系数被至多 \(C_da^{d/2}\) 乘 \(P_a\) 的最大系数所控制；规范化后即可反推该界。其余参考权重和比较分母给出明确的 \(D_a(p)\ge c_{d,\beta,\epsilon}a^{-(d+21)/2}e^{2\pi a}\)，完成式 (9)。

所以任何此类固定次数测试提供的对偶比值都满足

\[
\frac{|\langle v_a,\nu_{\kappa a}\rangle|}{D_a(p)}
\le\operatorname{poly}(a)
e^{-2\pi(1-\sqrt\kappa)^2a}.
\tag{10}
\]

式 (10) 中可取多项式 \(Ca^{(d+27)/2}\)。第 18 轮的具体三次测试已达到同一指数率。因此若希望通过 thermal 见证把这个源的必要条件推到更强的指数尺度，需要导数阶数随 \(a\) 增长，或使用不同的对偶信息。式 (10) 不是实际误差的上界，也不排除固定次数见证在有限尺度改善常数。

## 实际源的低区求解成本下界

同一个 thermal 见证还能给出实际源响应的定量下界，而不只给全逆范数或外部修补范数的下界。设

\[
h_a=(\mathcal R\nu_{\kappa a})|_{\Omega_{\beta a}},\qquad
Q_a=\langle h_a,P_{\Omega_{\beta a}}^{-1}h_a\rangle,
\qquad0<\kappa<\min(\beta,1).
\]

采用第 18 轮的 \(V_J(E)=p(2\pi E)e^{-2\pi E}\)，\(p(x)=2x^3-9x^2+6x\)。写 \(V_B=\mathbf1_{\Omega_B}V\)、\(W_B=V-V_B\)。模性给出 \((I+\mathcal R)V=0\)，故由核对称性和绝对收敛，

\[
\langle V_B,h_a\rangle
=-\sum_J\int V_J(E)d\nu_{\kappa a,J}(E)
-\sum_J\int(\mathcal RW_B)_J(E)d\nu_{\kappa a,J}(E).
\tag{11}
\]

第一项的绝对值指数率为 \(4\pi\sqrt\kappa-2\pi\kappa\)，这是第 18 轮实际源重叠公式。第二项的绝对值至多

\[
\operatorname{poly}(a)e^{(4\pi\sqrt\kappa-2\pi\beta)a}.
\]

证明后一个界时，因源能量 \(E\le\kappa a\)，对核使用对称的低能输入界

\[
|\mathcal R_{Jj}(E,e)|\le D_0(1+\log(\kappa a))\sqrt{Ee},
\]

而 \(W_B\) 支撑于 \(e>B\)。将 \(|W_B(e)|\le512e^3e^{-2\pi e}\) 的 \(\sqrt e\) 加权尾部用第 18 轮累计矩数界积分，只付出 \(\operatorname{poly}(B)e^{-2\pi B}\)。再用源的 \(\sqrt E\) 加权质量上界 \(\operatorname{poly}(a)e^{4\pi\sqrt\kappa a}\)。由于 \(\beta>\kappa\)，这一余项不能抵消式 (11) 第一项的领先率。

正定 \(P=P_{\Omega_B}\) 的 Cauchy–Schwarz 不等式给出

\[
Q_a\ge\frac{|\langle V_B,h_a\rangle|^2}{\langle V_B,PV_B\rangle}.
\]

第 18 轮的 \(\langle V_B,PV_B\rangle\le2^{52}B^{10}e^{-4\pi B}\) 因而推出

\[
\boxed{\liminf_{a\to\infty}\frac1a\log\sqrt{Q_a}
\ge4\pi\sqrt\kappa+2\pi(\beta-\kappa).}
\tag{12}
\]

该结论是实际 MWK 删隙源的低区求解成本下界；它不把原子源直接当成 Hilbert 向量。\(h_a\) 已先经过核平滑。它也不单独给出完整修补误差的同率下界，因为阈值和 anchor 的相关输出可能抵消低区求解的外部输出。

## 不成立的捷径与具体下一步

仅把第 18 轮单个 thermal 见证给出的最低成本 \(e^{2\pi(B-E)}\) 当作修补上界，会严重过度外推。若实际删隙源真有完整上界

\[
|r_{\beta a}[\nu_{\kappa a}]_j(e)|
\le\operatorname{poly}(a,e)
e^{[4\pi\sqrt\kappa+2\pi(\beta-\kappa)]a},
\tag{13}
\]

并且多项式的 \(e\) 增长与既有外部比较兼容，则相对误差率成为

\[
2\pi\bigl[(2\sqrt\kappa-\kappa)-(2\sqrt\beta-\beta)\bigr],
\]

对任意 \(0<\kappa<\beta<1\) 都为负。这会把同样的构造框架推进到全部 \(\kappa<1\)。单个见证的下界远不足以支持这么强的上界；任何独立普适谱界若严格低于 1，也会直接否定式 (13) 与其余完整构造假设的联合成立。不能把它列作已获支持的可行路线。

更稳健的下一步是直接研究两个实际响应量

\[
Q_a=\langle h_a,P_{\Omega_{\beta a}}^{-1}h_a\rangle,
\qquad
T_a=\frac{|\mathfrak a(T_{\Omega_{\beta a}}\nu_{\kappa a})|}
{\sqrt{I_{\Omega_{\beta a}}}},
\quad h_a=(\mathcal R\nu_{\kappa a})|_{\Omega_{\beta a}}.
\]

现有证明分别以 \(\mathcal W_{B,q}(\nu_b)\) 控制 \(\sqrt{Q_a}\) 与 \(T_a\)，并在完整点态输出中包括诱导 anchor 和直接 anchor。改善 \(\sqrt{Q_a}\) 而漏掉 \(T_a\) 不足以改进 κ；仅改善全空间逆范数也不能自动改善实际源率。可检查的目标是在固定 \(\kappa,\beta\) 上同时证明这两个量严格低于式 (4) 的指数，或者直接证明完整输出的抵消。计算时应首先用随尺度增长的 thermal 模式作一致性检查，而不是只检验有限固定阶模式。

## 复核记录

子智能体 `rate_check` 独立推出了式 (1)–(3)、负率分支判定和式 (6) 的极值，得到相同结果；随后复核了式 (4)、(9)–(10)，并补出了所列明确多项式前因子；最后独立复核了式 (11)–(12) 的源尾重叠和正能量 Cauchy–Schwarz 方向。本记录的解析等式无需数值采样或浮点证书；式 (4)、(9)、(12) 的分析前提和证据范围已分别列出。未运行实际谱枚举，未改变输入材料或其他研究单元。
