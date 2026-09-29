# Continuous spin density and moving vacuum filter

Date: 2026-09-29. This note concerns the exact transformed vacuum in the parity identity, under the conventions of [the problem](../../../input/problem.md) and [the parity derivation](../../angular-obstruction/parity/REPORT.md). It proves that a real nonnegative spin filter can have negative transformed vacuum even at every fixed symmetric temperature. The mechanism is a negative logarithmic singularity at zero continuous spin. This is a vacuum calculation, not a certificate of nonnegative coefficients for the complete primary functional, and establishes no new bound on κ.

## Exact density

Put \(A=(c-1)/24\ge1\), \(\rho=\pi^2\), \(r=\pi/\sqrt{uv}\), and

\[
\begin{aligned}
S(u,v)&=rV_0(4\rho/u,4\rho/v),\\
C(u,v)&=\tfrac r2V_\pi(\rho/u,\rho/v),\\
V_0(z,w)&=e^{A(z+w)}(1-e^{-z})(1-e^{-w}),\\
V_\pi(z,w)&=e^{A(z+w)}(1+e^{-z})(1+e^{-w}).
\end{aligned}
\]

The elementary Gaussian Laplace identity is

\[
\int_0^\infty e^{-ux}\frac{\cosh(2\sqrt{b x})}{\sqrt{\pi x}}\,dx
=u^{-1/2}e^{b/u},\qquad u>0,\ b\ge0.
\tag{1}
\]

Indeed, substituting \(x=z^2\), extending the even integrand to the whole real axis, and completing the square gives the right side. All integrands in (1) are nonnegative, so the two-variable product formula is justified by Tonelli. Define

\[
\begin{aligned}
D_A(x)&=\cosh(4\pi\sqrt{Ax})-\cosh(4\pi\sqrt{(A-1)x}),\\
C_A(x)&=\cosh(2\pi\sqrt{Ax})+\cosh(2\pi\sqrt{(A-1)x}).
\end{aligned}
\tag{2}
\]

Then the exact densities are

\[
S(u,v)=\int_0^\infty\!\int_0^\infty e^{-ux-vy}
\frac{D_A(x)D_A(y)}{\sqrt{xy}}\,dx\,dy,
\tag{3}
\]

\[
C(u,v)=\int_0^\infty\!\int_0^\infty e^{-ux-vy}
\frac{C_A(x)C_A(y)}{2\sqrt{xy}}\,dx\,dy.
\tag{4}
\]

In particular, the factor \(1/2\) in (4) comes from the parity projection and the factors of \(\pi\) cancel exactly between (1) and \(r\). There is no discrete mass on either coordinate axis. The signed density of \(S-C\) is

\[
W_A(x,y)=\frac{D_A(x)D_A(y)-\tfrac12C_A(x)C_A(y)}{\sqrt{xy}},\qquad x,y>0.
\tag{5}
\]

Writing

\[
h_A(x)=\cosh(2\pi\sqrt{Ax})-\cosh(2\pi\sqrt{(A-1)x}),
\]

the double-angle identity gives \(D_A(x)=2h_A(x)C_A(x)\). Therefore

\[
\operatorname{sgn}W_A(x,y)=\operatorname{sgn}\left(h_A(x)h_A(y)-\frac18\right).
\tag{6}
\]

Every nonconstant coefficient in the power series for \(h_A(x)\) is positive. Thus \(h_A\) increases from zero to infinity, and \(h_A(x)\ge2\pi^2x\). Consequently \(W_A\ge0\) if \(xy\ge1/(32\pi^4)\), while for every fixed finite positive \(x\), it is strictly negative for all sufficiently small positive \(y\). In particular it is not pointwise nonnegative. At the common origin,

\[
D_A(x)=8\pi^2x+O_A(x^2),\qquad C_A(x)=2+O_A(x),
\]

\[
W_A(x,y)=\frac{-2+O_A(x+y)}{\sqrt{xy}}.
\tag{7}
\]

## Symmetric conditional density

Fix any \(t>0\), including \(0<t\le\pi/2\). Use \(E=x+y\), \(J=x-y\), whose Jacobian is \(dx\,dy=\tfrac12dE\,dJ\), and define

\[
W_{A,t}(J)=\frac12\int_{|J|}^\infty e^{-tE}
W_A\!\left(\frac{E+J}{2},\frac{E-J}{2}\right)dE.
\tag{8}
\]

For \(J\ne0\) this is an absolutely convergent integral. It is even in \(J\). Writing \(j=|J|\), its positive and negative parts are

\[
\begin{aligned}
S_t(j)&=\int_0^\infty e^{-t(j+2y)}
\frac{D_A(y+j)D_A(y)}{\sqrt{y(y+j)}}\,dy,\\
C_t(j)&=\frac12\int_0^\infty e^{-t(j+2y)}
\frac{C_A(y+j)C_A(y)}{\sqrt{y(y+j)}}\,dy,
\end{aligned}
\qquad W_{A,t}=S_t-C_t.
\tag{9}
\]

Let

\[
M_{A,t}=S_t(0)=\int_0^\infty e^{-2ty}\frac{D_A(y)^2}{y}\,dy<\infty.
\tag{10}
\]

The function \(f(y)=e^{-ty}D_A(y)/\sqrt y\), extended by zero to negative \(y\), belongs to \(L^2(\mathbb R)\). Formula (9) makes \(S_t(j)\) its autocorrelation, so Cauchy–Schwarz gives

\[
0<S_t(j)\le M_{A,t},\qquad S_t(j)\longrightarrow M_{A,t}\quad(j\to0).
\tag{11}
\]

Since \(C_A(y)\ge2\),

\[
C_t(j)\ge2I(tj),\qquad
I(z)=\int_0^\infty e^{-z\cosh q}\,dq.
\tag{12}
\]

Here substitute \(y=\tfrac j2(\cosh q-1)\) in the integral containing the constant numerator 2. The function \(I\) is the usual modified Bessel function \(K_0\), but only its displayed integral is needed below. Splitting that integral at \(q=\log(1/z)\), or substituting into the original \(y\)-integral, gives \(I(z)=-\log z+O(1)\) as \(z\to0^+\).

The difference \(C_t(j)-2I(tj)\) has a finite limit as \(j\to0^+\), namely

\[
\frac12\int_0^\infty e^{-2ty}\frac{C_A(y)^2-4}{y}\,dy.
\tag{13}
\]

To check convergence at the lower endpoint, the numerator in the corresponding integrand is \(O_A(j+y)\); its integral on \(0<y<\delta\), uniformly for \(0<j<\delta\), is \(O_A(\delta)\). Above that endpoint ordinary dominated convergence applies, because Gaussian growth in \(\sqrt y\) is dominated by \(e^{-2ty}\). Thus

\[
\boxed{W_{A,t}(J)=2\log|J|+O_{A,t}(1)\quad(J\to0).}
\tag{14}
\]

The value at \(J=0\) is \(-\infty\), and the negative logarithmic singularity is locally integrable. In particular, no choice of positive symmetric temperature makes this conditional density nonnegative at every real spin. This conclusion also holds throughout \(t\le\pi/2\).

## Explicit nonnegative moving filter

For \(\epsilon>0\), take the even real nonnegative multiplier

\[
p_\epsilon(J)=(J^2-1)^2e^{-J^2/\epsilon^2}.
\tag{15}
\]

It annihilates the original vacuum correction, whose two angular frequencies are \(J=\pm1\). Define its transformed-vacuum action by the absolutely convergent integral

\[
\mathcal K_\epsilon(A,t)=\int_\mathbb R p_\epsilon(J)W_{A,t}(J)\,dJ.
\tag{16}
\]

All integrals can be interchanged here: \(p_\epsilon\) is bounded and the absolute double integral is bounded by a constant times \(S(t,t)+C(t,t)<\infty\). The density therefore provides an exact definition of this vacuum action, regardless of whether a chosen representation of the same filter can be swapped with an entire modular primary sum.

The logarithmic singularity yields

\[
\boxed{\mathcal K_\epsilon(A,t)=2\sqrt\pi\,\epsilon\log\epsilon+O_{A,t}(\epsilon)<0
\quad\text{for all sufficiently small }\epsilon.}
\tag{17}
\]

One way to justify the asymptotic globally is to note that the correction in (13) is uniformly bounded as a function of \(j\ge0\). Write \(e^{-ty}C_A(y)/\sqrt y=2f_0(y)+h(y)\), with \(f_0(y)=e^{-ty}/\sqrt y\in L^1\) and \(h\in L^2\cap L^\infty\). The correction is a sum of two cross-correlations bounded by \(\|f_0\|_1\|h\|_\infty\) and an autocorrelation bounded by \(\|h\|_2^2\). Together with (11), this reduces (17) to the substitution \(J=\epsilon z\) in the integral of \(-2I(t|J|)\). Its leading term is \(2\epsilon\log\epsilon\int_\mathbb R e^{-z^2}dz\); the logarithm in \(|z|\) is Gaussian-integrable and the Gaussian tail gives an \(O_{A,t}(\epsilon)\) remainder.

A fully explicit sufficient width follows without asymptotic notation. If

\[
0<\epsilon\le\min\{\tfrac12,1/t\},
\]

then

\[
\int_\mathbb R p_\epsilon(J)\,dJ
=\sqrt\pi\,\epsilon\left(1-\epsilon^2+\tfrac34\epsilon^4\right)
\le\sqrt\pi\,\epsilon.
\]

For \(|J|\le\epsilon\), \(p_\epsilon(J)\ge9/(16e)\). Also, for \(0<z\le1\), integrating (12) over \(0\le q\le\log(1/z)\), where \(z\cosh q\le1\), gives \(I(z)\ge e^{-1}\log(1/z)\). Consequently

\[
\boxed{\mathcal K_\epsilon(A,t)
\le\epsilon\left[\sqrt\pi\,M_{A,t}
-\frac9{4e^2}\log\frac1{t\epsilon}\right].}
\tag{18}
\]

Thus it suffices that

\[
\log\frac1{t\epsilon}>\frac{4e^2\sqrt\pi}{9}M_{A,t}.
\tag{19}
\]

For a closed elementary upper bound, differentiation with respect to the parameter inside the first line of (2) gives

\[
0<D_A(y)\le8\pi^2y\,e^{4\pi\sqrt{Ay}}.
\]

The inequality \(8\pi\sqrt{Ay}\le ty+16\pi^2A/t\) then gives

\[
M_{A,t}\le B_{A,t}:=\frac{64\pi^4}{t^2}e^{16\pi^2A/t}.
\tag{20}
\]

For example, the entirely explicit choice

\[
\epsilon=\min\left\{\frac14,\ \frac1t
\exp\left[-1-\frac{4e^2\sqrt\pi}{9}B_{A,t}\right]\right\}
\tag{21}
\]

satisfies (19), and therefore has strictly negative transformed vacuum. This estimate is deliberately coarse; its purpose is a rigorous existence criterion. At fixed \(t\), the sufficient width is doubly exponentially small in \(A\). No claim that this scale is optimal is made.

The size of the positive conditional contribution can also be read sharply at fixed \(t\):

\[
M_{A,t}\sim\frac{\sqrt t}{4\sqrt{2\pi A}}
\left(1-e^{-4\pi^2/t}\right)^2e^{8\pi^2A/t},
\qquad A\to\infty\text{ with }t>0\text{ fixed}.
\tag{22}
\]

For this Laplace estimate set \(y=z^2\). The dominant square of the first exponential in \(D_A(z^2)\) has exponent

\[
-2tz^2+8\pi\sqrt A\,z
=\frac{8\pi^2A}{t}-2t\left(z-\frac{2\pi\sqrt A}{t}\right)^2.
\]

On each bounded interval about its center \(\mu=2\pi\sqrt A/t\), the ratio of the two growing exponentials in \(D_A(z^2)\) tends to \(e^{-4\pi^2/t}\), the two decaying exponentials are negligible, and \(dy/y=2dz/z\sim2dz/\mu\). The resulting Gaussian integral is

\[
\frac{(1-e^{-4\pi^2/t})^2}{2\mu}
\sqrt{\frac\pi{2t}}e^{8\pi^2A/t},
\]

which is (22). Dominated convergence applies first on \(z\ge\mu/2\), using the displayed Gaussian and \(\mu/z\le2\); the complementary interval is exponentially negligible, with the bound preceding (20) controlling the apparent \(1/z\) singularity. The statement is not claimed uniformly for varying \(t\).

As a normalization check, 60-digit direct quadrature at \(A=1,t=\pi/2\) gives \(M_{A,t}=8.538169996637441760725172\times10^{20}\), whereas (13) is approximately \(37515.2224365703896\). The one-variable Laplace inversions used in (3) agree with their closed expressions to less than \(6\times10^{-60}\) relative error at \(u=0.7,\pi,7\). These checks do not replace the exact derivation or certify the complete primary functional.

## Scope

The counterexample uses nonnegativity on every real spin, a stronger requirement than nonnegativity on integer odd spin. Hence integer-only positivity is not necessary to obtain a negative transformed vacuum. The obstruction is instead in combining that vacuum action with globally nonnegative primary coefficients and justified swapping of the complete modular identity.

The Fourier implementation of \(e^{-J^2/\epsilon^2}\) on the whole angular line has width proportional to \(1/\epsilon\); it is noncompact and becomes very broad in (21). Its vacuum integral converges, as shown above. This calculation does not establish interchange with the complete crossed primary sum at those angles. It also does not replace the compact angular implementation with the same integer-spin multiplier: distinct implementations can act differently on individual crossed terms and on the continuous vacuum density. The exact implementation must therefore be retained in any subsequent all-primary sign proof.

All derivations in this note are direct Gaussian integrations, elementary estimates, and the previously established exact parity identity. The [independent review](../review.md) passed the density normalization, logarithmic singularity, filtered asymptotic, and explicit width criterion. The companion [verification script](verify.py) checks the inverse-Laplace normalization numerically; its [saved output](verification.json) passed. The [main report](REPORT.md) separately establishes the spectral-swapping threshold and the negative spin-one tail of the noncompact realization.
