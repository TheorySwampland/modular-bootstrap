# Spinning correction of one angular moment

At \((\kappa,\beta,\gamma)=(1/10,1/5,1/4)\), a signed shell output on spins \(0,\pm1\) can exactly cancel the actual-source angular projection in [scalar-shell-energy.md](scalar-shell-energy.md), while preserving every energy-only moment. Its relative reserve cost decays with the explicit exponent

\[
\boxed{\delta=
4\pi\left(\frac{\sqrt5}{4}-\frac1{\sqrt{10}}-\sqrt{\frac3{80}}\right)
>\frac35.}
\tag{1}
\]

The construction applies for every sufficiently large a. It cancels this one specified angular functional, not the full family of angular constraints. It supplies no full compact-energy upper bound, threshold guarantee, modular repair, or improved feasible \(\kappa\).

Subsequent analysis proves that this particular correction leaves an expensive [successor residual](spinning-successor.md). More generally, the [finite-spin theorem](finite-spin-energy.md) excludes every output on these three rows from the stated sufficient energy budget. The exact moment and reserve conclusions here remain valid.

## Definition and statement

Set \(b=\kappa a\), \(B=\beta a\), \(C=\gamma a\), and let \(v_C=v_{64,C}\) be exactly the adjacent-subtracted compact Bessel window in [scalar-shell-energy.md, equation (12)](scalar-shell-energy.md). Its fixed order 64 does not grow with a. The angular null row is

\[
\Psi_{a,J}(E)=J^2\left[J^2v_C^{(4)}(E)+6Ev_C^{(3)}(E)+9v_C''(E)\right].
\tag{2}
\]

In particular, \(\Psi_{a,0}=0\) and \(\Psi_{a,-1}=\Psi_{a,1}\). Use the actual vacuum-only ordinary deletion numerator

\[
n_{a,J}(E)=-\mathbf1_{0<E\le b}q^{\mathrm{vac}}_{a,J}(E),
\qquad
\mathscr S_a=\sum_J\int\Psi_{a,J}(E)n_{a,J}(E)\,d\omega_J(E).
\tag{3}
\]

All spins and the actual vacuum remainder are included in \(\mathscr S_a\). The sign convention differs from the positive vacuum integral in the cited source theorem: that theorem gives

\[
\mathscr S_a=
K_{64}a^{5/2}e^{4\pi(M_\gamma-\gamma)a}(1+o(1))>0,
\qquad
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},
\tag{4}
\]

with the explicit positive \(K_{64}\) in its equation (32). This is the only source asymptotic imported here; the correction below uses the exact quantity (3), not its leading approximation.

Use the full reserve normalization from [physical-moment-cost.md](physical-moment-cost.md):

\[
H_{a,J}(E)=
\frac{\epsilon_0}{(a+E+1)^{10}}
e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})},
\qquad
\epsilon_0=(2^{20}66^6)^{-1}.
\tag{5}
\]

Define the nonnegative bump

\[
\varphi(s)=
\begin{cases}
16(s-1)^2(2-s)^2,&1<s<2,\\
0,&\text{otherwise}.
\end{cases}
\quad
\|\varphi\|_\infty=1,\qquad
\int_1^2\varphi(s)\,ds=\frac8{15}.
\tag{6}
\]

On its shifted support \(E=B+s\), let

\[
W_a(E)=\min\left\{\frac{H_{a,0}(E)}E,\,
\frac{2H_{a,1}(E)}{\sqrt{E^2-1}}\right\},
\qquad
D_a=\int_{B+1}^{B+2}\Psi_{a,1}(E)\varphi(E-B)W_a(E)\,dE.
\tag{7}
\]

For all sufficiently large a, \(D_a<0\). Set

\[
\eta_a=-\frac{\mathscr S_a}{D_a}>0,\qquad
m_a(E)=\eta_a\varphi(E-B)W_a(E),
\]

\[
\boxed{
q_{a,0}(E)=-E m_a(E),\qquad
q_{a,\pm1}(E)=\frac12\sqrt{E^2-1}\,m_a(E),\qquad
q_{a,J}=0\quad(|J|\ge2).}
\tag{8}
\]

These real ordinary Hilbert numerators have compact support in
\(\Omega_C\setminus\Omega_B\), with \(E/a\in(1/5,21/100)\). Their relative cost obeys

\[
\boxed{
\|q_a/H_a\|_\infty
=\frac{K_{64}}{D_{64}^{\mathrm{shell}}}\,
a^{23/2}e^{-\delta a}(1+o(1)),}
\tag{9}
\]

where \(D_{64}^{\mathrm{shell}}>0\) is given explicitly in (15) below. Hence for every \(0<\zeta<\delta\), the cost is eventually at most \(e^{-\zeta a}\). No starting scale such as \(a=200\) is certified by this asymptotic statement.

For any scalar-only shell output \(r_a\), whether or not it is a Riesz profile,

\[
\boxed{\langle\Psi_a,n_a+r_a+q_a\rangle=0.}
\tag{10}
\]

For every measurable energy-only test \(F(E)\) whose pairing on the compact support is defined, \(\langle F,q_a\rangle=0\). Thus adding \(q_a\) preserves every energy-only thermal-window pairing exactly, whether or not the window belongs to the matched finite family.

## Exact cancellation and support

The ordinary energy pushforward of (8) vanishes pointwise:

\[
q_{a,0}\frac{dE}{E}
+q_{a,1}\frac{dE}{\sqrt{E^2-1}}
+q_{a,-1}\frac{dE}{\sqrt{E^2-1}}
=(-m_a+\tfrac12m_a+\tfrac12m_a)\,dE=0.
\tag{11}
\]

This identity proves preservation of every energy-only moment without approximation. In contrast, \(\Psi_{a,0}=0\) and parity give

\[
\langle\Psi_a,q_a\rangle
=\int\Psi_{a,1}(E)m_a(E)\,dE
=\eta_aD_a=-\mathscr S_a.
\]

Since every scalar output pairs to zero with \(\Psi_a\), this proves (10).

The minimum defining W gives, pointwise and at any a with physical support,

\[
\frac{|q_{a,0}|}{H_{a,0}}\le|\eta_a|\varphi(E-B),
\qquad
\frac{|q_{a,\pm1}|}{H_{a,\pm1}}\le|\eta_a|\varphi(E-B).
\tag{12}
\]

All reference measures are regular on this support, so the numerators are Hilbert and ordinary. For \(a>200\), \([B+1,B+2]/a\) lies strictly inside \((1/5,21/100)\), and \(B+2<C\). Thus all three rows are inside \(\Omega_C\). The \(J=0\) boundary of \(\Omega_B\) is E = B. For \(|J|=1\), its boundary is \(E=B+1/(4B)\), obtained by solving \(\sqrt{E+1}+\sqrt{E-1}=2\sqrt B\). This also lies below B + 1. Hence the support is strictly outside the shaped protected region \(\Omega_B\), not merely outside a scalar energy cutoff.

## Shell coefficient

Write, for \(0<y<\gamma\),

\[
\tau_y=1-y/\gamma,\qquad
\alpha_y=\frac{2\pi}{\sqrt{\tau_y}},\qquad
f_\gamma(y)=4\pi\gamma(\sqrt{\tau_y}-1),
\]

\[
A_\nu(y)=4\pi\gamma\tau_y^{-1/4}G_\nu(\tau_y),
\]

\[
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2}>0.
\]

Use \(\nu=64\). The order-fixed, derivative-controlled expansion established in the angular source proof gives, uniformly on a compact neighborhood of \(\beta\),

\[
v_C^{(k)}(ay)
=(-\alpha_y)^k\,aA_\nu(y)e^{a f_\gamma(y)}
\bigl(1+O(a^{-1})\bigr),\qquad 0\le k\le4.
\]

For fixed spin 1, the \(6Ev_C'''\) term has one more power of a than the other two terms. Therefore

\[
\boxed{\Psi_{a,1}(ay)
=-6y\alpha_y^3A_\nu(y)a^2e^{a f_\gamma(y)}
\bigl(1+O(a^{-1})\bigr).}
\tag{13}
\]

This proves uniform negativity on the bump support for large a, and hence \(D_a<0\). It uses the fixed-spin shell regime; the source integral (4) instead involves spins of order \(\sqrt a\), whose signed average has already been handled by the source theorem.

For \(E=B+s\), \(1\le s\le2\), the exact reserve ratio satisfies

\[
\frac{2H_{a,1}(E)/\sqrt{E^2-1}}{H_{a,0}(E)/E}
=\frac{2E}{\sqrt{E^2-1}}\,
\exp\left[2\pi\sqrt a\left(\sqrt{E+1}+\sqrt{E-1}-2\sqrt E\right)\right]
\longrightarrow2
\]

uniformly. Thus \(W_a=H_{a,0}/E\) throughout the support for all sufficiently large a. For \(y=E/a\),

\[
W_a(ay)=
\epsilon_0 a^{-11}y^{-1}(1+y)^{-10}
e^{4\pi a\sqrt y}\bigl(1+O(a^{-1})\bigr).
\tag{14}
\]

Set \(F_\gamma(y)=\sqrt y+\sqrt{\gamma(\gamma-y)}\). Here \(\beta=\gamma/(1+\gamma)=1/5\) is its unique interior maximum, so

\[
F_\gamma'(\beta)=0,\qquad
F_\gamma(\beta)=\sqrt{\gamma(1+\gamma)}=\frac{\sqrt5}{4}.
\]

Consequently, uniformly for \(s\in[1,2]\),
\(a[F_\gamma(\beta+s/a)-F_\gamma(\beta)]=O(a^{-1})\). Multiplying (13) and (14) and integrating the fixed-width bump gives

\[
D_a=-D_\nu^{\mathrm{shell}}a^{-9}
e^{4\pi(F_\gamma(\beta)-\gamma)a}
\bigl(1+O(a^{-1})\bigr),
\]

\[
\boxed{
D_\nu^{\mathrm{shell}}
=\frac{6\epsilon_0\alpha_\beta^3A_\nu(\beta)}{(1+\beta)^{10}}
\int_1^2\varphi(s)\,ds
=\frac{16\epsilon_0\alpha_\beta^3A_\nu(\beta)}
{5(1+\beta)^{10}}>0.}
\tag{15}
\]

The maximum occurs at the boundary of the allowed open shell. Concentrating at a fixed physical distance above that boundary attains its full exponential rate without placing any output inside \(\Omega_B\).

Equations (4) and (15) now give \(\eta_a\) as in (9). Since \(W_a=H_{a,0}/E\) eventually, the scalar relative profile is exactly \(-\eta_a\varphi(E-B)\), attaining modulus \(\eta_a\) at the bump maximum. Thus the cost equality in (9), rather than only an upper bound, follows from (12).

The strict numerical margin needs no floating-point estimate. Squaring proves

\[
\frac{\sqrt5}{4}>\frac{559}{1000},\qquad
\frac1{\sqrt{10}}<\frac{317}{1000},\qquad
\sqrt{\frac3{80}}<\frac{194}{1000}.
\]

Using \(\pi>157/50\), these give

\[
\delta>
4\frac{157}{50}\frac{48}{1000}
=\frac{1884}{3125}>\frac35.
\tag{16}
\]

## Riesz output corollary

Let \(N(a)=\lfloor a/16\rfloor\), and let \(r_{N,a}\) be the actual-source scalar Riesz output in [physical-cost-gram.md, equations (34)–(41)](physical-cost-gram.md). Set \(\widetilde r_a=r_{N,a}+q_a\). For every sufficiently large a, this three-row output satisfies simultaneously

\[
\left\langle v_{n,C},n_a+\widetilde r_a\right\rangle=0
\quad(32\le n\le32+N(a)),
\qquad
\left\langle\Psi_a,n_a+\widetilde r_a\right\rangle=0.
\tag{17}
\]

The first identities follow from the Riesz match and (11); the second follows from (10). The reserve triangle inequality gives

\[
\|\widetilde r_a/H_a\|_\infty
\le\|r_{N,a}/H_a\|_\infty+\eta_a.
\]

Write \(w_{\min}=4\pi[\sqrt{21}/10+1/10-M_\gamma]\), as in the physical moment-cost theorem. Its actual-source Riesz corollary and (9) imply

\[
\boxed{
\limsup_{a\to\infty}\frac1a\log\|\widetilde r_a/H_a\|_\infty
\le\max\left\{\frac{\log82}{8}-w_{\min},-\delta\right\}
<-\frac3{80}.}
\tag{18}
\]

The angular correction therefore preserves the proved strict decay rate for the linearly growing thermal match. This is a sufficiently-large-a statement, not an extension of the numerical certificate at \(a=200\). It supplies no full compact-energy or actual-threshold bound for \(\widetilde r_a\).

## Scope and review

The exact correction removes the single angular projection that obstructs all scalar-only output in the cited theorem. It demonstrates that this particular obstruction admits a spinning correction with exponentially small relative reserve cost. It does not show that other angular directions, the complete compact-seed energy, or the actual threshold can be controlled at that cost.

The zero energy pushforward also preserves the ordinary value-one thermal pairing used by the separate threshold diagnostic. This does not say that the completed repair's actual threshold is unchanged or correctly set; threshold control remains a separate condition. Small relative reserve cost alone is likewise not a positive-spectrum or full modular-completion theorem.

An independent derivation checked the actual-source sign, fixed-spin derivative asymptotic, exact three-row cancellation, shaped support, eventual minimum branch, complete polynomial prefactor, and rational exponent margin. A supplemental independent review confirmed the actual-source Riesz corollary (17)–(18), including its strict decay rate and sufficiently-large-a scope. No finite-a matrix, parameter scan, or new source truncation is used.
