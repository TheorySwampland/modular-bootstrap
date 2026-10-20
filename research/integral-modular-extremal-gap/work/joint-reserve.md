# Joint moment reserve near the thermal transition

Every admissible real spectrum with a fixed proportional shifted gap has a quantitative joint energy–spin moment reserve in an arbitrarily narrow band above shifted energy $a$. This improves the location of the available joint reserve: its upper endpoint approaches $a$, whereas the previous separately resolved spin-row argument stopped above $4a/3$. The conclusion concerns joint moments and does not supply a reserve in every individual spin row. It also does not yet control the complete modular response of an integer replacement.

The proof uses the actual input spectrum, its exact modularity, and the positive periodized S-vacuum reference from [the input reserve](input-reserve.md). No density assumption is imposed on the input. The new deduction awaits independent review.

## Statement

Fix $\kappa>0$ and $0<\eta\le1/10$. Let $\nu$ be the positive primary measure of any spectrum in $\mathcal U^{\mathbb R}_{12a+1}$ with shifted gap at least $\kappa a$. Put

$$
\begin{gathered}
 e_0=1+\eta/2,\qquad y=e_0^{-1/2},\qquad H=2\pi\sqrt{e_0},\qquad \rho=\eta/1000,\\
 e_-=1+\eta/4,\qquad e_+=1+3\eta/4,\qquad
 N=\left\lfloor\frac{\eta^2a}{10^6\log(10^6/\eta)}\right\rfloor,
 \qquad n=N+1,\\
 R=H-\eta^2/1000,\qquad C_\eta=200/\rho^2,\qquad
 Q_a=\frac{\rho e^{Ra}}{256n^2C_\eta^N}.
\end{gathered}
\tag{1}
$$

Use the raw normalized coordinates $e=E/a$ and $j=J/a$. For all sufficiently large $a$, depending only on $\kappa,\eta$, define the actual finite-band moment functional

$$
 L_\nu(p)=\sum_{J\in\mathbb Z}\int_{e_-a\le E\le e_+a}
       e^{-2\pi yE}p(e,j)\,d\nu_J(E),
 \qquad p\in\Pi_{N,N}.
 \tag{2}
$$

Here $\Pi_{N,N}$ denotes polynomials of degree at most $N$ separately in each variable. Every real perturbation $m$ satisfying

$$
 |m(e^p j^q)|\le Q_a/2,\qquad 0\le p,q\le N,
 \tag{3}
$$

has a positive representing measure for $L_\nu+m$ on the same band, with integer spin and $E\ge|J|$. A representation can be chosen to include the following positive anchors. Let $s_i,w_i$ be the $n$-point Gauss–Legendre nodes and weights on $[-1,1]$, and choose integers $J_k$ nearest to

$$
 \rho a\left(-\frac12+\frac{k}{N}\right),\qquad 0\le k\le N.
 \tag{4}
$$

For large $a$ they are distinct. Their energy coordinates and retained thermal weights satisfy

$$
 E_i=a(e_0+\rho s_i),\qquad
 q_{ik}\ge \frac{\rho w_i}{256}e^{Ra}.
 \tag{5}
$$

The theorem refers to a representation of the moment vector. It does not assert that these anchor points occur in the original input.

In particular, the original input has at least

$$
 \left(\left\lfloor N/2\right\rfloor+1\right)^2
 \tag{6}
$$

distinct weight pairs in the narrow band. Indeed, the thermal Gram form for bidegree at most $\lfloor N/2\rfloor$ is strictly positive on every nonzero polynomial, by the anchor representation and the tensor interpolation grid. Its rank cannot exceed the number of input support points. This is a statement about distinct pairs, without a lower bound on their separation or their individual multiplicities.

## Local analytic comparison

The input-reserve note proves the uniform canonical cap

$$
 P_\nu(it)\le C_\kappa e^{2\pi a/t}\quad(0<t\le1),
 \qquad P_\nu(it)\le C_\kappa e^{2\pi a}\quad(t\ge1),
 \tag{7}
$$

and the holomorphic chiral-temperature identity

$$
 \mathcal P_\nu(p,q)+\mathcal V_a(p,q)
 =(pq)^{-1/2}\bigl[\mathcal P_\nu(1/p,1/q)+\mathcal V_a(1/p,1/q)\bigr].
 \tag{8}
$$

Let $\mu_a$ be the positive periodized S-vacuum measure from that note. On the complex bidisk

$$
 |z-y|\le\rho,\qquad |x|\le\rho,
 \qquad p=z-ix,\quad q=z+ix,
 \tag{9}
$$

the reciprocal real parts exceed one. For example,

$$
 \operatorname{Re}(1/p),\operatorname{Re}(1/q)
 \ge\frac{y-2\rho}{(y+2\rho)^2}>1.
 \tag{10}
$$

For the last inequality it suffices to use
$1-y=\eta/[2\sqrt{1+\eta/2}(1+\sqrt{1+\eta/2})]>\eta/5$ and $\rho=\eta/1000$.
The transformed primary term in (8) is bounded by (7). The original vacuum has exponential rate at most $2\pi(y+\rho)<2\pi$. For every nonzero translate in the periodized reference, each inverse real part is below $3/5$; its prefactor, including the vacuum null factors, is bounded by a summable multiple of $(1+|k|)^{-3}$. Consequently,

$$
 \sup_{(9)}|P_\nu(x,z)-P_{\mu_a}(x,z)|
 \le C_{\kappa,\eta}e^{2\pi a}.
 \tag{11}
$$

This is a local complex comparison. No Fourier projection over a full angular period is taken.

Cauchy's estimate gives, for $p,q\le N$,

$$
 \left|\int e^{-2\pi yE}e^p j^q\,d(\nu-\mu_a)\right|
 \le C_{\kappa,\eta}e^{2\pi a}
       \frac{p!q!}{(2\pi\rho a)^{p+q}}
 \le C_{\kappa,\eta}e^{2\pi a}.
 \tag{12}
$$

The last inequality follows from $N<2\pi\rho a$, which holds directly from (1).

## Narrow-band truncation

Set $y_\pm=e_\pm^{-1/2}$. Applying (7) at $y_-$ to the lower tail, and at $y_+$ to the upper tail, gives the Chernoff actions

$$
 2\pi\bigl(2\sqrt{e_\pm}-y e_\pm\bigr)
 =H-2\pi y\bigl(\sqrt{e_\pm}-\sqrt{e_0}\bigr)^2.
 \tag{13}
$$

For $0<\eta\le1/10$, the deficit on the right is at least $\eta^2/16$. This follows from $|e_\pm-e_0|=\eta/4$, $y>0.97$ and $\sqrt{e_\pm}+\sqrt{e_0}<2.1$.

The same canonical cap holds for $\mu_a$, with a uniform constant for the temperatures used here, directly from its periodization formula. On the lower tail, $|e^p j^q|\le e_-^{p+q}$ because $|j|\le e$. On the upper tail the function

$$
 e^{p+q}\exp[-2\pi a(y-y_+)e]
$$

decreases for $e\ge e_+$, since $p+q\le2N$ and $N/a$ is as small as in (1). Thus the polynomial factors cost at most $e_+^{2N}$. Combining the two tails with (12) gives

$$
 \left|L_\nu(e^p j^q)-L_{\mu_a}(e^p j^q)\right|
 \le D_a,
 \qquad D_a=C_{\kappa,\eta}e^{(H-\eta^2/100)a}.
 \tag{14}
$$

In absorbing (12), use $H-2\pi>\eta$, so its error is exponentially smaller than the right side of (14).

## Tensor anchor and reserve

On the core $|e-e_0|,|j|\le\rho$, the positive reference satisfies the elementary lower bound

$$
 \rho_a(E,J)\ge
 \frac{\exp\{2\pi a[\sqrt{e+j}+\sqrt{e-j}]\}}
      {32\sqrt{E^2-J^2}}.
 \tag{15}
$$

This is the cosh-difference estimate established in the reference-reserve note; its use here stays a fixed distance from both spin edges. Taylor's inequality on this core gives

$$
 \sqrt{e+j}+\sqrt{e-j}-ye
 \ge\sqrt{e_0}-2[(e-e_0)^2+j^2].
 \tag{16}
$$

Therefore, for large $a$,

$$
 e^{-2\pi yE}\rho_a(E,J)
 \ge\frac1{64a}e^{Ra}.
 \tag{17}
$$

Carve the smaller constant thermal density $e^{Ra}/(128a)$ from every selected row's core and replace it by Gaussian quadrature. This gives initial anchor weights

$$
 q^0_{ik}=\frac{\rho w_i}{128}e^{Ra}.
 \tag{18}
$$

For completeness, the tensor correction can be bounded in the same raw coordinates used in (3). Put $s=(e-e_0)/\rho$, $t=j/\rho$ and let $L_k(t)$ be the Lagrange polynomial of the selected spin grid. The rounded grid has spacing at least $1/(2N)$ in $t$ for large $a$, and lies in $[-1,1]$. Its coefficient sum is at most $(8\mathrm e)^N$, by the product formula and $N!\ge(N/\mathrm e)^N$. The coefficient sum of $P_l(s)$ in $e$ is at most $[3(1+e_0)/\rho]^N$. Hence, for $l\le N$,

$$
 \|P_l(s)L_k(t)\|_{\text{coefficient},(e,j)}\le C_\eta^N.
 \tag{19}
$$

For any raw moment error functional $u$ of size at most $D$, set

$$
 \delta q_{ik}=w_i\sum_{l=0}^N\frac{2l+1}{2}
       P_l(s_i)\,u\bigl(P_l(s)L_k(t)\bigr).
 \tag{20}
$$

Tensor interpolation and Gaussian exactness show that these changes realize $u$ on all of $\Pi_{N,N}$. Their size obeys

$$
 |\delta q_{ik}|\le\frac{w_i n^2}{2}C_\eta^N D.
 \tag{21}
$$

Finally,

$$
 N\log C_\eta\le2\times10^{-6}\eta^2a,
 \qquad D_a\le Q_a/2
 \tag{22}
$$

for all sufficiently large $a$. The first inequality uses
$\log(200\times10^6/\eta^2)<2\log(10^6/\eta)$; the second follows from the strict rate difference between (14) and (1). Apply (20) to the discrepancy $L_\nu-L_{\mu_a}$ and the perturbation (3). Its total size is at most $Q_a$, so (21) uses less than half of every weight in (18). The untouched positive reference remainder and these corrected anchors prove (5) and the theorem.

## Consequence for a moving-node construction

The reserve is useful without isolating a spin row. Put $m=\lfloor N/2\rfloor$ and use a half-thermal primitive basis of the form

$$
 F_{pq}(E,J)=\int_V^E e^{-\pi y t}
         P_p\!\left(\frac{t/a-e_0}{\rho}\right)
         P_q\!\left(\frac{J}{\rho a}\right)\,dt,
 \qquad 0\le p,q\le m.
 \tag{23}
$$

Moving only the energies of unit atoms, while keeping their integer spins fixed, produces derivatives equal to the integrands in (23). Their Jacobian Gram is a joint thermal Gram, whose products have bidegree at most $2m\le N$. The anchor representation therefore supplies positivity for these finite polynomial families, with no need for a positive continuous input density or a separate reserve in every row. Quantile rounding, leverage bounds and the nonlinear displacement estimate must still be established for any proposed design; the moment representation alone is not that construction.

The remaining obstruction is specific. Actual inverse-response modes contain the Kloosterman spin factors $e^{2\pi iJr/m}$, including parity for $m=2$, and are not automatically controlled by low-degree ordinary polynomials in $J$. The [augmented-reserve analysis](augmented-reserve.md) studies those additional functions. The present result lowers the energy location of a universal joint polynomial reserve, but neither proves the required inverse-aware Gram bound nor changes the established interval for $\gamma_{\mathbb Z}$.
