# Modular vacuum limit

Date: 12 September 2026. This note tests the nonuniform vacuum-projection escape left open in [Oscillator correction route](oscillator-correction-route.md). It gives an exactly modular positive integer family in which finite-energy primaries reach the chiral boundary, with all independent thermal limits convergent and, after discarding finitely many terms, a uniform primary gap above \(0.4\) at \(c=2\). The family already has oscillator chiral primaries, so it belongs to the class allowing chiral states, not to the strict class \(\mathcal T_2\). It establishes that modularity, positivity, integrality, discreteness and those gap and convergence conditions do not by themselves restore uniform projection in that larger class.

A complementary theorem removes uniform projection from the obstruction for positive regulators whose normalized right-vacuum rows lie in a fixed finite-dimensional analytic space excluding the Virasoro vacuum. Positivity forces some finite-weight chiral mass to persist. This does not constrain signed regulators whose final limit alone is positive. For families in the actual strict class, a separate criterion identifies the only possible failure under thermal boundedness: a sequence of genuine primaries approaching \((J,0)\) at a fixed positive integer spin. No argument excluding such collisions by full modularity has been obtained.

## An exactly modular family

Use the circle convention with self-dual radius one:

\[
\Theta_R(\tau,\bar\tau)
=\sum_{m,n\in\mathbb Z}
q^{(m/R+nR)^2/4}
\bar q^{(m/R-nR)^2/4}.
\tag{1}
\]

Set

\[
s_N=R_N^2=1+\frac{\sqrt2}{N},
\qquad
Z_N=\frac{\Theta_{R_N}^2}{|\eta|^4},
\qquad
c=2,\qquad N\ge6.
\tag{2}
\]

Write \(\mathcal Z_N(\tau_L,\tau_R)\) for the same convergent series with both variables in \(\mathbb H\); its physical restriction has \(\tau_R=-\bar\tau_L\). The Narain convention is that of Afkhami-Jeddi, Cohn, Hartman and Tajdini, [Free partition functions and an averaged holographic duality](https://arxiv.org/html/2006.04839v2#S2.SS3), arXiv:2006.04839v2, revised 3 February 2021, §2.3, Equation (2.21), with their radius equal to \(\sqrt2R\). The version and radius conversion were checked against the [versioned abstract](https://arxiv.org/abs/2006.04839v2).

**Proposition 1.** Every \(Z_N\) is fully modular invariant and has a unique Virasoro vacuum, a discrete locally finite positive integer Virasoro-primary decomposition allowing chiral primaries, and convergence at every positive pair of independent temperatures. The functions converge locally normally on \(\mathbb H^2\) to

\[
Z_*=\frac{\Theta_1^2}{|\eta|^4}.
\tag{3}
\]

Their actual nonvacuum Virasoro-primary gaps are

\[
g_N=\frac{1}{2s_N}>\frac25
\quad(N\ge6),
\qquad g_*=\frac12.
\tag{4}
\]

**Proof.** For one circle at \(\tau=x+iy\),

\[
\Theta_R(\tau,\bar\tau)
=\sum_{m,n\in\mathbb Z}
\exp\!\left[-\pi y(m^2/R^2+n^2R^2)+2\pi ixmn\right].
\]

Its spin is \(mn\in\mathbb Z\), proving \(T\)-invariance. For the Gaussian matrix

\[
A_R(\tau)=
\begin{pmatrix}y/R^2&-ix\\-ix&yR^2\end{pmatrix},
\qquad \det A_R=|\tau|^2,
\]

one has \(A_R(-1/\tau)=P A_R(\tau)^{-1}P\), where \(P\) interchanges the two coordinates. Poisson summation therefore gives
\(\Theta_R(-1/\tau)=|\tau|\Theta_R(\tau)\). Squaring and dividing by \(|\eta|^4\) proves \(S\)-invariance.

For two copies, charge ground weights satisfy

\[
h_0+\bar h_0
=\frac12\left(\frac{|m|^2}{s_N}+s_N|n|^2\right)
\ge\frac{|m|^2+|n|^2}{2(1+\sqrt2)},
\qquad m,n\in\mathbb Z^2.
\tag{5}
\]

On any compact subset of \(\mathbb H^2\), this gives a uniform summable Gaussian majorant. The oscillator products converge there as well. Dominated convergence proves the asserted normal and thermal convergence. The proper quadratic bound also proves local finiteness at every finite total dimension, including in the limit. The full charge vacuum occurs only at \(m=n=0\).

To check actual Virasoro primaries, let
\(S(q)=\sum_{\ell\ge0}p(\ell)q^\ell=\prod_{n\ge1}(1-q^n)^{-1}\), and use the \(c=2\) characters

\[
\chi_h(q)=q^{h-2/24}S(q)\quad(h>0),
\qquad
\chi_0(q)=q^{-2/24}(1-q)S(q).
\]

A nonzero chiral charge weight \(h_0>0\) contributes

\[
\frac{q^{h_0}}{\eta^2}
=\sum_{\ell\ge0}p(\ell)\chi_{h_0+\ell}(q).
\tag{6}
\]

For zero chiral charge,

\[
\frac1{\eta^2}
=\chi_0(q)+
\sum_{\ell\ge1}\bigl[p(\ell)+\mathbf1_{\ell=1}\bigr]
\chi_\ell(q).
\tag{7}
\]

Applying these decompositions independently on both sides gives positive integer primary multiplicities, including those with one vacuum character. No extension of a nondegenerate character to weight zero is needed for this assertion.

Every nonzero charge vector has total weight at least \(\frac12\min(s_N,s_N^{-1})=1/(2s_N)\), attained by a single unit momentum vector. Oscillator primary corrections start at total weight one. Equations (6)–(7) therefore prove (4), as a Virasoro-primary gap rather than merely a current-algebra gap. \(\square\)

The bounds in (4) are above \(a=(c-1)/12=1/12\), above \(a+1/(4\pi)\), and even above \(c/12+(1/12)c=1/3\), at this one fixed \(c=2\). They do not furnish an unbounded-central-charge margin. At every \(N\), Equation (7) leaves two weight-one chiral primaries in each chirality, excluding \(Z_N\) from \(\mathcal T_2\).

## Failure of uniform vacuum projection

Define \(\theta_1(\tau)=\sum_{k\in\mathbb Z}e^{2\pi i\tau k^2}\). Each \(s_N\) is irrational. A right charge can have \(\bar h_0=0\) only if \(m_i=s_N n_i\) in every component, hence only at \(m=n=0\). At the self-dual limit, however, every \(m=n\) has right charge zero. Consequently,

\[
\begin{aligned}
\lim_{Y\to\infty}e^{-\pi Y/6}\mathcal Z_N(\tau,iY)
&=\frac1{\eta(\tau)^2}
&&\text{for every finite }N,\\
\lim_{Y\to\infty}e^{-\pi Y/6}\mathcal Z_*(\tau,iY)
&=\frac{\theta_1(\tau)^2}{\eta(\tau)^2}.
\end{aligned}
\tag{8}
\]

All limits are locally uniform in the left variable. Thus even though the functions themselves converge normally on \(\mathbb H^2\), projection onto the right vacuum does not commute with the limit.

The responsible states can be exhibited as actual primaries. Put

\[
\varepsilon_N=\frac{(s_N-1)^2}{4s_N}
=\frac1{2N^2s_N}.
\tag{9}
\]

The four two-copy charge choices \(m=n=\pm e_i\), \(i=1,2\), give primaries

\[
(h,\bar h)=(1+\varepsilon_N,\varepsilon_N),
\qquad J=1.
\tag{10}
\]

At the limit they add four chiral primaries to the two oscillator primaries already present. The multiplicity at \((1,0)\) therefore changes from two to six. The mirror choices give the corresponding four spin-minus-one primaries.

For every \(x,Y>0\), positivity yields the uniform lower bound

\[
\sup_{N\ge6}
\left[e^{-\pi Y/6}\mathcal Z_N(ix,iY)
-\eta(ix)^{-2}\right]
\ge4\eta(ix)^{-2}e^{-2\pi x}.
\tag{11}
\]

Indeed, the normalized right oscillator factor is
\(e^{-\pi Y/6}\eta(iY)^{-2}=S(e^{-2\pi Y})^2\ge1\). Retain only the zero charge and the four charges in (10), then let \(N\to\infty\) in that lower bound. The variation near \(\bar h=0\) in the sufficient criterion of [Oscillator correction route](oscillator-correction-route.md#signed-mixing-at-fixed-oscillator-rank) is therefore not uniformly small.

There is also an exact crossover on the scale \(Y\asymp N^2\).

**Proposition 2.** Let \(Y_N\to\infty\) with \(Y_N/N^2\to t\in[0,\infty]\). Then, locally in \(\tau\in\mathbb H\),

\[
e^{-\pi Y_N/6}\mathcal Z_N(\tau,iY_N)
\longrightarrow
\begin{cases}
\displaystyle\frac{\theta_1(\tau+it/2)^2}{\eta(\tau)^2},
&0\le t<\infty,\\[6pt]
\displaystyle\frac1{\eta(\tau)^2},&t=\infty.
\end{cases}
\tag{12}
\]

**Proof.** For each fixed one-copy charge pair \(m\ne n\), the limiting right weight is \((m-n)^2/4>0\), so its term vanishes as \(Y_N\to\infty\). If \(m=n=k\), its weights are \(k^2(1+\varepsilon_N)\) and \(k^2\varepsilon_N\), and \(Y_N\varepsilon_N\to t/2\). The charge contribution therefore tends to \(q^{k^2}e^{-\pi t k^2}\); for \(t=\infty\), only \(k=0\) survives. The same Gaussian majorant as in (5), using a fixed positive lower bound on \(Y_N\), controls the entire sum, including charges growing with \(N\). The normalized right eta factor tends to one. Squaring proves (12). \(\square\)

In particular \(Y_N\to\infty\) with \(Y_N=o(N^2)\) already recovers the enhanced row, whereas \(Y_N/N^2\to\infty\) recovers the row of each irrational-radius regulator. The theta interpolation in (12) is a limit of weighted projections; its coefficients at intermediate \(t\) are not being claimed as integer multiplicities of a new torus spectrum.

As a signed version, the modular functions

\[
C_N=\mathcal Z_*-\mathcal Z_N
\tag{13}
\]

converge locally normally and at all independent temperatures to zero, while their exact right-vacuum rows are the same nonzero function
\((\theta_1^2-1)/\eta^2\) for every \(N\). This is an exact modular example of cancellation concealed by a nonuniform vacuum projection. It does not change the actual spectrum of its zero limit and does not supply a positive isolated-vacuum completion.

## Positive regulators in a finite-dimensional row space

The failure above does not mean that boundary transfer can remove an existing positive chiral contribution. This observation gives a stronger closure obstruction than the uniform-projection theorem for the specified positive regulator class.

Fix \(c>1\), and let \(Z_N\) have the actual positive Virasoro-character decomposition with one vacuum, allowing chiral primaries. Assume all independent positive-temperature sums converge. Its right-vacuum row can be written

\[
R_N(\tau)=q^{-c/24}S(q)
\left[1-q+D_N(q)\right],
\qquad
D_N(q)=\sum_{j\ge1}d_N(j)q^j,
\quad d_N(j)\ge0.
\tag{14}
\]

Integer spin makes every chiral primary weight \(j\) an integer. Multiplicities may be positive integers, but the argument below only needs nonnegative real \(d_N(j)\).

**Proposition 3.** Suppose the normalized rows

\[
f_N(q)=q^{c/24}S(q)^{-1}R_N(\tau)
\tag{15}
\]

belong to a fixed finite-dimensional linear space
\(W\subset\mathcal O(\{|q|<1\})\), and suppose \(v(q)=1-q\notin W\). Then there are an integer \(L\ge1\) and a number \(\delta>0\), independent of \(N\), such that

\[
\sum_{j=1}^L d_N(j)\ge\delta.
\tag{16}
\]

No sequence of these positive regulators converging at every independent temperature pair to a positive spectrum with the same prescribed vacuum can have an isolated right-vacuum row. No uniform vacuum-projection assumption is required.

**Proof.** Some finite coefficient jet separates \(v\) from \(W\). Otherwise, for every \(L\) the affine set of \(w\in W\) agreeing with \(v\) through order \(L\) would be nonempty. These form nested affine spaces of nonincreasing finite dimension. Their dimensions eventually stabilize, after which the nested spaces are equal. A member would then agree with \(v\) at every order, hence equal \(v\) analytically, a contradiction.

Consequently there is a finite coefficient functional

\[
\ell(f)=\sum_{j=0}^L a_j[q^j]f,
\qquad \ell|_W=0,\qquad \ell(v)\ne0.
\tag{17}
\]

Equation (14) gives \(\ell(D_N)=-\ell(v)\). If \(M=\max_{1\le j\le L}|a_j|>0\), positivity implies

\[
|\ell(v)|\le M\sum_{j=1}^L d_N(j),
\]

so \(\delta=|\ell(v)|/M\) proves (16). If \(M=0\), the unit constant coefficient itself makes every proposed regulator impossible, and there is nothing to take a limit of.

Subtract the full vacuum character product from \(Z_N\), and remove both central prefactors:

\[
X_N(y_L,y_R)=
e^{-\pi c(y_L+y_R)/12}
\left[
\mathcal Z_N(iy_L,iy_R)
-\chi_0(iy_L)\chi_0(iy_R)
\right].
\tag{18}
\]

This is the Laplace transform of the positive full state measure outside the vacuum module. Every chiral primary counted in (16) contributes its ground state, so

\[
X_N(y_L,y_R)\ge
\delta e^{-2\pi y_L L}
\quad(y_L,y_R>0).
\tag{19}
\]

Pass to the assumed limit at each fixed pair \((y_L,y_R)\). If the limiting positive spectrum had an isolated right-vacuum row, its corresponding \(X(y_L,y_R)\) would tend to zero as \(y_R\to\infty\). This follows by dominated convergence using any fixed positive right height and the absence of excited states with \(\bar h=0\). It contradicts (19). \(\square\)

Independent-temperature convergence is part of this statement. It follows from locally normal convergence on \(\mathbb H^2\), as in Proposition 1. Diagonal thermal convergence alone does not identify the two-variable chiral boundary of a specified limit.

For the common \(K\)-boson numerator architecture, this gives an explicit corollary. Suppose \(c=K>1\) and the positive regulators have exact rows \(R_N=\eta^{-K}P_N(q)\) with \(\deg P_N\le D\). Let

\[
A_K(q)=\prod_{n\ge1}(1-q^n)^{K-1},
\quad B_K=(1-q)A_K,
\quad
L=\min\{n>D:[q^n]B_K\ne0\}.
\tag{20}
\]

The finite \(L\) exists because \(B_K\) is not a polynomial. From (14),

\[
P_N=B_K+A_KD_N.
\]

Comparing the coefficient of \(q^L\) gives the explicit bound

\[
\sum_{j=1}^L d_N(j)\ge
\frac{|[q^L]B_K|}
{\max_{0\le m<L}|[q^m]A_K|}>0.
\tag{21}
\]

The denominator is nonzero because \([q^0]A_K=1\). Thus positive regulators in the fixed-rank connected-singlet row architecture of [Oscillator correction route](oscillator-correction-route.md#signed-mixing-at-fixed-oscillator-rank) cannot isolate the vacuum even through nonuniform projection. Proposition 3 also covers nonpolynomial finite-dimensional row spaces when their exclusion of \(1-q\) has separately been proved.

This is a condition on every regulator's physical positivity and on a fixed row space at fixed \(c\). It does not require positivity of a factor matrix or of theta coefficients. It does not cover signed regulators with positivity only after taking the limit, or a row space whose dimension grows through the limiting sequence.

## What failure would require in the strict class

There is a useful criterion applying directly to positive integer strict spectra, whether or not their full modularity is used in its proof.

**Proposition 4.** Fix \(c>1\) and \(g>0\). Let \(Z_N\) have a unique vacuum, nonvacuum primary weights \(h,\bar h>0\), integer spin, positive integer multiplicities, and gaps at least \(g\). Suppose their thermal traces are uniformly bounded at every independent pair \(y_L,y_R>0\). Uniform right-vacuum projection on every compact subset of the left upper half-plane fails if and only if there is a subsequence of actual primaries with

\[
(h_N,\bar h_N)\longrightarrow(J,0)
\quad\text{for a fixed integer }J\ge g.
\tag{22}
\]

In particular \(J\ge1\). This criterion does not assume a uniform twist gap, and it does not assert that modularity prevents (22).

**Proof.** Remove the vacuum and the common positive character factors. The relevant primary Laplace sum is

\[
L_N(x,Y)=\sum_{\mathrm{nonvac}}d_{h,\bar h}^{(N)}
e^{-2\pi(xh+Y\bar h)}.
\tag{23}
\]

Uniform right-vacuum projection is equivalent to
\(\sup_N L_N(x,Y)\to0\) as \(Y\to\infty\), for every \(x>0\). The remaining right-vacuum descendant factor tends uniformly to one and is independent of \(N\). Positive thermal sums at a lower left height dominate the corresponding complex left-variable remainders, giving the compact-set version.

If (22) occurs, integer multiplicity supplies at least one unit of mass. At any fixed \(x,Y>0\), the subsequence gives
\(\sup_NL_N(x,Y)\ge e^{-2\pi xJ}\). Uniform projection fails.

Conversely, suppose \(\sup_N L_N(x,Y)\not\to0\) for some \(x>0\). Choose \(Y_k\to\infty\), regulators \(N_k\), and a fixed \(\epsilon>0\) with \(L_{N_k}(x,Y_k)\ge\epsilon\). Fix \(Y_0>0\). The uniform thermal bounds give finite
\(M_1=\sup_NL_N(x,Y_0)\) and
\(M_2=\sup_NL_N(x/2,Y_0)\).
For \(\delta_k=Y_k^{-1/2}\), the contribution with \(\bar h\ge\delta_k\) is at most

\[
M_1e^{-2\pi(Y_k-Y_0)\delta_k}\longrightarrow0.
\]

Choose \(H<\infty\) so large that \(M_2e^{-\pi xH}<\epsilon/2\). This bounds all terms with \(h>H\), uniformly for \(Y_k\ge Y_0\). For sufficiently large \(k\), some actual primary therefore has \(h\le H\), \(0<\bar h<\delta_k\). Its spin lies in a fixed finite integer set. Passing to a subsequence fixes that spin, say \(J\), and \(h=J+\bar h\to J\). The primary gap implies \(J\ge g>0\). Local finiteness of each regulator ensures the selected regulator indices escape every fixed finite set, so an actual subsequence with \(N\to\infty\) can be chosen. This proves (22). \(\square\)

For the fixed-gap modular families most relevant here, the thermal boundedness in Proposition 4 is automatic.

**Corollary 4.1.** Fix \(c>1\) and \(g>a+b\), where \(a=(c-1)/12\) and \(b=1/(4\pi)\). For any family \(Z_N\in\mathcal T_c\) with gaps at least \(g\), uniform right-vacuum projection fails if and only if the actual primary collision (22) occurs. No separate thermal boundedness assumption is needed.

**Proof.** Set \(r=e^{-2\pi}\) and \(A_c=(a+b)(1-r)^2+2r(1-r)\). The [exact thermal first moment](thermal-control.md#exact-first-moment) gives

\[
M_N(1):=\sum_\alpha d_\alpha^{(N)}
e^{-2\pi\Delta_\alpha}
\le\frac{A_c}{g-a-b}=:Q_c(g).
\tag{24}
\]

For \(y\ge1\),
\(M_N(y)\le Q_c(g)e^{-2\pi(y-1)g}\), uniformly in \(N\). The fixed vacuum and character factors then bound the full diagonal partition function at every such height. Thermal \(S\)-invariance identifies its value at \(0<y<1\) with its value at \(1/y>1\), giving uniform bounds there as well. Removing the same fixed character factors bounds \(M_N(y)\) at every \(y>0\).

Finally,
\(L_N(y_L,y_R)\le M_N(\min(y_L,y_R))\)
by primary positivity. The fixed vacuum and oscillator factors give the required uniform full traces at all independent positive temperature pairs. Proposition 4 applies. \(\square\)

The radius family in (2) realizes the same collision mechanism with \(J=1\), but its existing oscillator chiral primaries mean it does not supply strict regulators for Proposition 4 or Corollary 4.1. No exactly modular family within \(\mathcal T_c\) realizing (22), and no theorem excluding it for the whole strict class, has been constructed here. The corollary is uniform over regulators at fixed \(c,g\); its constants may depend on \(c,g\) and the temperatures. On an unbounded-\(c\) sequence with a fixed positive gap margin, one would additionally need control uniform in \(c\); none of the fixed-\(c\) closure statements provides that.

## Review

The Narain radius normalization, actual Virasoro decomposition, gap, multiplicity-two-to-six change, uniform projection lower bound, and \(N^2\) crossover were independently derived and reviewed. The positive bounded-degree row obstruction was separately checked, including its extension to positive real multiplicities and the requirement of independent-temperature convergence. The finite-dimensional row-space extension and strict-spectrum collision criterion received separate mathematical and whole-file review. The family definition was restricted explicitly to \(N\ge6\), and the proof now records why the collision indices form a genuine subsequence. The added thermal corollary was independently accepted after checking the exact moment, thermal \(S\)-propagation, independent-temperature comparison and fixed-\(c\) scope. No numerical truncation is being treated as a complete modular spectrum.

Final status: all stated results passed independent review. The note is frozen for integration.
