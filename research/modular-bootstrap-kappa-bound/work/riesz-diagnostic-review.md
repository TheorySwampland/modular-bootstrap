# Riesz 诊断的独立复核

复核日期：2026-09-22。已完整重读本单元 [ENTRY](../ENTRY.md)，审查[遗漏矩诊断](../output/riesz-residual.md)、[阈值能量诊断](../output/riesz-threshold.md)、[残差验证源码](../output/verify-riesz-residual.py)与[有限尾界源码](../output/riesz-tail-bound.py)，并核对实际源 Riesz 构造及冻结输入中的核常数、普通阈值定义域和热泛函闭包。仅修改本复核文件。

**结论：解析推导及当前精化数据通过复核。** 固定参数 \(a=200,N=12\) 的实际源 Riesz 剖面存在已验证的遗漏矩残差，并得到严格的总种子能量下界。阈值见证还限制了该剖面之后的逐能量自旋平衡修正。这些结果没有排除所有壳层输出，没有计算完整最小能量，也没有证明新的渐近不可行范围。

复核发现并已修正两处表述：随参数变化的“有界非零”阈值改变量可能指数衰减，不能推出固定的能量指数下界；单项阈值窗口的源目标矩可以为负，因此验证记录不能统称其为“正源矩”。相关公式本身不需要修改。

## 实际遗漏矩

对任意探针 \(\psi\)，设
\[
k_\psi(x)=\frac{H_{a,0}(C(1-x))}{1-x}\psi(C(1-x)),\qquad
t_i=\int_I k_i k_\psi\,dx,\qquad p=G^{-1}t.
\]
这里 \(C=a/4\)，\(I=[4/25,1/5]\)。实际源目标是
\[
b_i=-\langle v_i,\nu_a\rangle,\qquad b_\psi=-\langle\psi,\nu_a\rangle.
\]
由 \(dE/E=-dx/(1-x)\) 和 Riesz 系数 \(G^{-1}b\)，精确残差是
\[
m_\psi=\langle\psi,\nu_a+r_0\,d\omega\rangle
=t^{\mathsf T}G^{-1}b-b_\psi.
\]
归一化、删除源的负号及相邻窗口的阶数均正确。若探针是已匹配基底元素，代入相应的 Gram 列即得零，形成独立的代数一致性检查。

设 \(\delta b=b-b^{(1)}\)，则
\[
m_\psi-m_\psi^{(1)}=p^{\mathsf T}\delta b-\delta b_\psi.
\]
继承的全自旋余项及累积测度界给出
\[
T=1536ab^2e^{2\pi\sqrt{ab}},\qquad
|m_\psi-m_\psi^{(1)}|
\le T\left(K_\psi+\sum_i|p_i|K_i\right).
\]
这正是程序使用的误差传播，包含通过病态逆矩阵放大的源误差；不能只给最后一个探针源积分添加误差。另一方面，矩阵 Cauchy–Schwarz 给出
\[
|m_\psi-m_\psi^{(1)}|
\le TK_\psi+\sqrt{t^{\mathsf T}G^{-1}t}\,
\|\delta b\|_{G^{-1}},
\]
所以复用既有二次余项界也合法。

遗漏矩笔记式 (7) 的较小 \(K_j\) 成立：正级数给出 \(P_j,Q_{j+1}\ge0\)，且二者均不大于 \(I_j(\lambda)\)，故 \(|P_j-Q_{j+1}|\le I_j(\lambda)\)。程序沿用较大的已审查常数，仍然有效。

## 有限尾界

独立核对冻结输入 [global-inverse-constants.md](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md) 的 (GI5)。令 \(m=\min(e,E)\)，必要时使用核对称性，得到
\[
|\mathcal R_{jJ}(e,E)|
\le D_0(1+\log m)\sqrt{eE},\qquad D_0=345895983.
\]
在 \(e,E\ge C\ge2\) 时，
\[
\frac{|\mathcal R_{jJ}(e,E)|}{eE}
\le D_0\frac{1+\log m}{m}
\le D_0\frac{1+\log C}{C}=D_C.
\]
最后一步来自 \((1+\log m)/m\) 的递减性。该常数包含普通核、继续中心项和秩一项，不是仅对标量块成立的估计。

设 \(q=k+1\)、\(p=q/2\)、\(A_q=(\lambda/2)^q/q!\)、\(\tau_q=A_q^{-2/q}\)。外部 Hankel 变换的包络
\[
h_q(E)=\min\{A_q,(E/C-1)^{-p}\}
\]
及其转折点 \(C(1+\tau_q)\) 正确。以
\[
N_C(R)=\int_C^R E\,d\mu(E)\le3R^2
\]
作 Stieltjes 分部积分，得到
\[
\int_C^\infty w\,dN_C
\le3C^2w(C)+6\int_C^\infty Ew(E)\,dE.
\]
选 \(w=h_q^2/E\) 或 \(w=h_q\)，直接积分后分别得到笔记中的
\[
L_q=3C\left(1+\frac{2q\tau_q}{q-1}\right),\qquad
M_q=3C^2\left(1+\frac{2p\tau_q}{p-1}
+\frac{p\tau_q^2}{p-2}\right).
\]
所有边界项均合法；\(q\ge33\) 提供充足的无穷远衰减。该证明保留整数自旋边缘的累积测度，不假设逐点自旋密度有界。

对相邻差分窗口，\(L^2\) 三角不等式和核绝对值界给出
\[
\overline{\mathcal E}_n=
\left(\sum_{k=n}^{n+1}\frac{A_{k+1}}{d_k}\sqrt{L_{k+1}}\right)^2
+D_C\left(\sum_{k=n}^{n+1}\frac{A_{k+1}}{d_k}M_{k+1}\right)^2.
\]
扩大到 \(E>C\) 只扩大正包络，没有把实际压缩区域 \(\Omega_C\) 替换成矩形区域。代码正确使用 \(d_k>0\)、整数阶乘和 Arb 球运算。返回球包围的是上述上界表达式，而不是实际窗口能量；后续下界必须使用其上端点。

独立执行三个固定 Arb 断言，得到
\[
\log\overline{\mathcal E}_{45}\approx-937.3549625883,\quad
\log\overline{\mathcal E}_{64}\approx-869.5179746242,\quad
\log\overline{\mathcal E}_{96}\approx-775.8899083582.
\]
因此文中的整数上界 \(-937,-869,-775\) 全部通过。本次没有对其他参数或阶数进行扫描。

## 总能量的使用

精确热闭包、有限带正性及绝对尾积分给出
\[
\mathcal E_n=\langle U_n,P_CU_n\rangle
=\langle W_n,(I+\mathcal R)W_n\rangle\ge0.
\]
若实际紧支撑种子满足 \(P_C\sigma=n+r_0\)，则
\[
|m_n|^2\le\mathcal E_n\langle\sigma,P_C\sigma\rangle.
\]
所以残差的严格正下界与 \(\overline{\mathcal E}_n\) 组合后，确实产生完整种子能量的下界，不只是某个有限系数的二次范数。

加权标量 Gram 矩阵 \(G\) 没有被误认为 \(P_C\) 的能量矩阵。尤其 \(\int k_n^2-t_n^{\mathsf T}G^{-1}t_n\) 不能替代 \(\mathcal E_n\)。若另加普通输出、锚点或其他源，其实际探针矩也必须加入残差；当前数值结论只针对明确的真空删除及实际源 Riesz 输出。

## 非零阈值的闭包

单项窗口
\[
w_C=\frac{f_{32,C}-Hf_{32,C}}{d_{32}}
\]
满足 \(Hw_C=-w_C\) 及 \(w_C(0)=1\)。奇 Laguerre 有限和的阈值系数就是其零点值，故精确列恒等式为
\[
w_C+\mathcal Rw_C=-c.
\]
已有加权 \(C^1\) 收敛证明适用于该未作相邻差分的窗口。标量原点处，核的 \(\sqrt E\) 因子足以使常数误差可积；这里不要求窗口本身消失。此闭包及后续定义域也经独立子审查重推。

阈值向量 \(c\) 和 \(w_C|_{\Omega_C}\) 分别不是 Hilbert 向量。文稿正确改用
\[
c+w_C|_{\Omega_C}\in\mathcal H_C,\qquad
P_C(c+w_C|_{\Omega_C})=h-KW.
\]
因此只对合法 Hilbert 恒等式应用逆算子，得到
\[
u_C+w_C|_{\Omega_C}=-P_C^{-1}KW.
\]
标量常数 \(-1+1\) 消除后为 \(O(\sqrt E)\)。不允许将其重写成对两个非 Hilbert 向量分别应用逆算子的论证。

对普通且 Hilbert 的分子 \(y\)，平滑恒等式保证 \(\sigma=P_C^{-1}y\) 仍在普通阈值定义域，并有
\[
\theta(y)+\langle w_C,y\rangle
=-\langle KW,P_C^{-1}y\rangle.
\]
“普通且 Hilbert”这一双重条件必不可少；这里没有把 \(c\) 当作整个 Hilbert 空间上的有界泛函。

## 阈值与自旋平衡

将外部 \(W\) 截断至有限能带，对更大带上的正压缩使用分块正性，再由绝对尾界取极限，得到
\[
\langle KW,P_C^{-1}KW\rangle
\le\mathcal T_C^2:=\langle W,(I+\mathcal R)W\rangle.
\]
从而
\[
|\theta(y)+\langle w_C,y\rangle|
\le\mathcal T_C\sqrt{\langle y,P_C^{-1}y\rangle}.
\]

若修正 \(q\) 的普通能量推前为零，则所有仅依赖能量的窗口都与它配对为零，特别是 \(\langle w_C,q\rangle=0\)。于是阈值改变 \(e\) 需要
\[
\sqrt{\langle q,P_C^{-1}q\rangle}
\ge |e|e^{4\pi C-O(\log C)}.
\]
这个结论不适用于仅消去有限个相邻窗口矩、却没有能量推前为零的任意修正。也不能从有界且逐点非零的 \(e(a)\) 推出根能量指数至少 \(\pi\)：文稿现已改为固定非零改变量，并明确更一般的非指数衰减条件。

阈值笔记的独立粗尾界也正确。逐个 dyadic 区间求和分别得到 \(12,48\) 及 \(12,24\) 的系数，故
\[
\overline{\mathcal T}_C^2=L_2+D_0M_1^2
\]
有效。在 \(C=50\) 独立计算得到
\[
\overline{\mathcal T}_{50}\approx6.1391645762368707\times10^{-216}.
\]
更精细的同一包络法可以替换这个保守常数，而不改变阈值推导。

## 阈值诊断的含义

对实际源 Riesz 系数定义
\[
c_w=-\langle w_C,n\rangle,\qquad
\alpha_i=\int_I k_wk_i\,dx.
\]
则
\[
\mathcal D_s=s-c_w+\alpha^{\mathsf T}G^{-1}b
=s+\langle w_C,n+r_0\rangle.
\]
源的负号和阈值 \(s\) 的正号正确。若再加入能量推前为零的 \(q\)，并要求最终种子的真实阈值为 \(s\)，便有
\[
\sqrt{Q(n+r_0+q)}
\ge\frac{|\mathcal D_s|}{\overline{\mathcal T}_C}.
\]
\(\mathcal D_s\) 是此下界中的不变量，**不是已经计算出的真实阈值缺陷** \(\theta(n+r_0)-s\)。诱导外部尾可以承担对应的热泛函配对，因此其非零不等于整个完成不可能。

分母一替换误差
\[
|\mathcal D_s-\mathcal D_s^{(1)}|
\le TK_w+\sqrt{\alpha^{\mathsf T}G^{-1}\alpha}\,E^{\rm up}_{N,a}
\]
来自同一个完整源误差与矩阵 Cauchy–Schwarz，任意相消系数仍受控制。

实际自旋对比式中的 \(+12M_C\sqrt E\) 符号正确。去除秩一项后的核积分在 \(E\) 中整解析，因此非零 \(M_C\) 会强迫对比不恒为零；笔记没有声称已证明这个前提。对称配对修正的精确 Hilbert 范数权是
\[
E+\frac12\sqrt{E^2-1},
\]
来自一条标量行及两条各含 \(1/2\) 系数的自旋行。阈值容量及式 (21) 的逆算子上界均成立，没有把可能很差的逆范数上界当作已实现的低能量。

## 保存数据的独立重放

旧数据 [riesz-residual-initial.json](riesz-residual-initial.json) 的两个相对残差区间包含零，约为 \(\pm2.24\times10^{18}\) 与 \(\pm5.64\times10^{22}\)。提高读入精度不能消除这些积分半径，旧记录确实没有给出非零结论。

随后只重新计算 91 个对称 Gram 条目，保存在 [riesz-gram-refinement.json](riesz-gram-refinement.json)，并复用原来两个相邻探针的已验证源及交叉积分；新增的单项阈值探针另作有限积分。主计算的 640 位结果见 [riesz-residual.json](riesz-residual.json)，768 位纯代数重放见 [riesz-residual-verified.json](riesz-residual-verified.json)。独立子审查另以 896 位重放保存矩阵与积分球，未计算任何新积分；三个残差均有限、严格为正，并与两份新记录相容。

已验证的相对残差为
\[
\frac{m_{45}}{b_{45}}
\in(0.00766841687329188,\ 0.00766841687329189),
\]
\[
\frac{m_{64}}{b_{64}}
\in(16985520153.50390,\ 16985520153.50391),
\]
\[
\frac{m_w}{c_w}
\in(-0.05284670504414231,\ -0.05284670504414230).
\]
第三个比值为负是因为 \(c_w\approx-1.8474\times10^{286}\)，而非 \(m_w\) 为负。对 \(s=6\)，
\[
\mathcal D_6\in
(9.7629934536122,\ 9.7629934536123)\times10^{284}.
\]
源目标、正残差与负比值三者必须区分。

程序的单项探针确实实现 \((P_{32}-Q_{33})/d_{32}\)，其原点值为一，所以给残差加六正是所需阈值诊断。实际源误差经过完整投影传播。求解使用保存的精化 Gram 球；Arb 上端点用于对称余项半径。参数与壳层检查、输入哈希和比值分母排零检查均已加入，避免把不适用数据或不确定比值报告为证书。

独立核验的基础源记录 SHA-256 为 264b7a8e31635c27eed648e84df4bdacda2dc0083a80faf1636dfc5bcc506890，积分实现 SHA-256 为 ac22a9eec3db264777d749771211ae9c33ec64c317ba5d8f14819a01d285b124。精化记录绑定同一源证书；复用交叉积分绑定同一实现。数值记录只证明这些有限积分与线性代数结果，热闭包、正性和继承的核估计仍是另外已审查的分析前提。

## 已验证的有限结论

使用残差绝对值的下端点和尾界表达式的上端点，独立计算得到保守的总根能量下界：
\[
\sqrt{Q_{\rm total}}>1.76147\times10^{488}
\quad(n=45),
\qquad
\sqrt{Q_{\rm total}}>3.84005\times10^{487}
\quad(n=64).
\]
相应 \(\log\sqrt Q/a\) 下界约为 \(5.62113837536\) 和 \(5.61352213130\)。阈值笔记自身的较粗常数给出
\[
\sqrt{Q(n+r_0+q)}>1.59028\times10^{500}
\]
对所有满足目标阈值六且普通能量推前为零的后续修正成立。该阈值结论的量词比未修正剖面本身更强，但仍局限于这个修正类。

这些是固定 \(a=200\) 的下界。不能把它们与只给出渐近指数、未给出有限前因子的“预算”直接比较并宣布排除。它们也没有变成 \(a\to\infty\) 的统一结论。当前可信进展是明确诊断出此有限矩拟合留下的真实残差，并以完整物理正型给出相应的必要能量成本。


最后冻结的尾界脚本还以同一 \(L_q,M_q,D_C\) 包络处理单项窗口：
\[
\overline{\mathcal T}_{32,50}^2
=\left(\frac{A_{33}}{d_{32}}\right)^2
\left(L_{33}+D_{50}M_{33}^2\right).
\]
这直接估计外部正型，不把非 Hilbert 的内部单项窗口代入零阈值 Cauchy 论证。独立重放最终脚本及 768 位保存记录，三个严格小数断言全部通过，且
\[
\overline{\mathcal T}_{32,50}<4.828543865835\times10^{-217},
\qquad
\frac{\log\sqrt{Q(n+r_0+q)}}{200}>5.77149592852285
\]
在上述阈值六及能量推前保持的条件下成立。重放没有计算新积分。它加强了前述粗阈值常数，但仍不提供能量上界或完整可行性结论。最终两份诊断笔记及纯算术尾界程序可以进入正式输出，分析前提与有限验证范围需一并保留。


## 正式入口与冻结

主代理已将两份数学笔记提升为 [output/riesz-residual.md](../output/riesz-residual.md) 和 [output/riesz-threshold.md](../output/riesz-threshold.md)。正式证书采用 [output/riesz-residual.json](../output/riesz-residual.json)，其内容与已复核的 768 位纯代数重放逐字一致；旧的不确定结果留在工作目录作为历史记录。

独立逐字比较确认，[残差验证程序](../output/verify-riesz-residual.py)、[尾界程序](../output/riesz-tail-bound.py)及[精化 Gram 数据](../output/riesz-gram-refinement.json)均与上述已审版本相同。正式证书 SHA-256 为 3446a2ecd86b10d7314f72cbdf75cdb5d4d3f259e48b25038a11e72b7c6dec48，精化 Gram 数据 SHA-256 为 0d22f194808b2f716db1d382135f206f6e2f8f3bb0dedf721f093215fab40272。正式笔记内的重放命令保留源证书、精化矩阵及交叉积分依赖，纯重放不重新计算积分。

本复核据此冻结。正式条目的结论与适用范围通过独立检查；后续若改变实际源、输出剖面、阈值目标或修正类别，需要重新计算相应诊断量，不能沿用这些有限数值。
