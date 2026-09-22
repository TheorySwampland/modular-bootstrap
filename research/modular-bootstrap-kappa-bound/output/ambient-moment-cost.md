# Moment cost for the full containing Markov space

Date: 2026-09-23. The mixed cost proof controls the complete constrained Markov spaces containing the Bessel traces, not only the original null generators. Their tensor space has approximately fourteen times the previous quadratic dimension at the established slopes, with the same actual-source relative-cost bound. Its rows are Hilbert tests obtained by zero extension at the energy cutoff. They need not be modular null rows.

## Interior energy space

Fix \(a\ge100\), \(\kappa=1/10\), \(\beta=1/5\), \(\gamma=1/4\), and

\[
b=\kappa a,\quad B=\beta a,\quad C=\gamma a,
\quad U=\frac{21a}{100},\quad
x=1-E/C,\quad\lambda=4\pi C.
\]

For a positive integer L, put

\[
p_L=\lfloor3L/2\rfloor,\qquad q_L=\lceil3L/2\rceil,
\]

\[
F_0(x)=I_0(\lambda\sqrt x),\quad
F_1(x)=\frac{I_1(\lambda\sqrt x)}{\sqrt x},\quad
S_\lambda(x)=F_1(x)/F_0(x).
\]

Both \(F_0,F_1\) have entire continuations in x. The positive Stieltjes representation from [physical-moment-cost.md](physical-moment-cost.md) gives

\[
S_\lambda(x)=\frac2\lambda\sum_{j\ge1}
\frac1{x+j_{0,j}^2/\lambda^2}.
\tag{1}
\]

Define \(\mathcal E_L\) to be the space of real interior energy functions

\[
\boxed{u(E)=x^{-L}\bigl[p(x)F_0(x)+q(x)F_1(x)\bigr],
\quad \deg p\le p_L,\quad\deg q\le q_L,}
\tag{2}
\]

whose Markov representative satisfies

\[
\partial_x^r[p+qS_\lambda](0)=0\qquad(0\le r<L).
\tag{3}
\]

These conditions remove the apparent singularity at the clearing point x=0, corresponding to E=C. Define the physical-origin subspace

\[
\mathcal E_L^{(0)}=\{u\in\mathcal E_L:u(E=0)=0\}.
\tag{4}
\]

Since the physical origin is x=1, condition (4) is the additional linear constraint \(p(1)+q(1)S_\lambda(1)=0\). It is distinct from the L conditions at the clearing point.

## Space and theorem

For nonnegative integers T, N and K with \(K\le a/50\), set

\[
L_a=N+65+6K,\qquad L_s=\max\{T+33,L_a\},
\qquad D_s=2L_s,\quad D_a=2L_a+1.
\tag{5}
\]

On the pure physical cone, define the finite test space

\[
\boxed{\mathcal V_{\rm amb}=
\left\{\mathbf1_{E<C}\left[f_0(E)+
\sum_{k=1}^KJ^{2k}g_k(E)\right]:
 f_0\in\mathcal E_{L_s}^{(0)},\ g_k\in\mathcal E_{L_a}\right\}.}
\tag{6}
\]

Endpoint values at E=C can be zero. The indicator is a Hilbert-space definition, not a claim that zero extension preserves analyticity or modular nullness.

Let \(n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}\) be the actual all-spin vacuum-only deletion numerator, and use the same reserve

\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]

Put

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}},
\]

\[
w_s=4\pi\left[\frac{\sqrt{21}}{10}+\frac1{10}-M_\gamma\right]>\frac35,
\]

\[
w_a=4\pi\left[\frac1{10}+
\frac12\left(\sqrt{\frac9{40}}+\sqrt{\frac{37}{200}}\right)
-M_\gamma\right]>\frac12,
\]

\[
A_s=\frac{165000\,3^{10}}{\epsilon_0}
 a^{13}D_s^4\,82^{D_s}e^{-w_sa},
\qquad
A_a=\frac{330000\,3^{10}}{\epsilon_0}
 a^{13}D_a^4\,166^{D_a}(12e)^{2K}e^{-w_aa}.
\tag{7}
\]

Then

\[
\boxed{\mathcal V_{\rm amb}\subset\mathcal H_C,
\qquad \dim\mathcal V_{\rm amb}=(2L_s+1)+K(2L_a+2).}
\tag{8}
\]

There exists a real signed output r supported on the wide scalar shell \(B<E<U\) and finitely many nonzero integer-spin patches

\[
41a/200<E<U,\qquad 0<|J|\le a/50,
\tag{9}
\]

with

\[
\boxed{\langle f,n_a+r\rangle=0\quad(f\in\mathcal V_{\rm amb}),
\qquad \|r/H_a\|_\infty\le A_s+4KA_a.}
\tag{10}
\]

The output can be even in spin. Its nonzero values lie strictly in \(\Omega_C\setminus\Omega_B\); endpoint values may be zero, with no endpoint atoms. For the established slopes

\[
T=\lfloor a/16\rfloor,\qquad N=K=\lfloor a/256\rfloor,
\tag{11}
\]

one has

\[
\boxed{\limsup_{a\to\infty}a^{-1}\log\|r/H_a\|_\infty
<-\frac3{80}.}
\tag{12}
\]

The source in (10) is the actual distributed all-spin source. Neither dimension nor matching establishes completeness of the dangerous compact-operator modes or bounds the full energy.

## Dimension and Hilbert regularity

The unrestricted polynomial-pair map in (2) is injective. Otherwise \(p+qS_\lambda=0\) would make \(S_\lambda\) rational unless both polynomials vanished. Its infinitely many poles in (1) rule out this possibility. The unrestricted dimension is therefore \(p_L+q_L+2=3L+2\).

The L conditions (3) are independent: take q=0 and vary \(p=1,x,\ldots,x^{L-1}\). The extra condition (4) is also independent, because \(p=x^L,q=0\) satisfies all of (3) and gives \(u=F_0\), with \(u(E=0)=F_0(1)>0\). The allowed polynomial degrees include all these monomials. Hence

\[
\dim\mathcal E_L=2L+2,
\qquad \dim\mathcal E_L^{(0)}=2L+1.
\tag{13}
\]

Since \(F_0(0)=1\), the zero of order L in (3) is also a zero of the entire numerator \(pF_0+qF_1\). Division by \(x^L\) thus gives an entire continuation of the interior energy expression through x=0. At the physical scalar origin, \(f_0(E)=O(E)\), so
\(\int_0^\eta|f_0(E)|^2dE/E<\infty\). All terms \(J^{2k}g_k\) vanish identically on the scalar row. Nonzero integer-spin rows begin at \(E\ge|J|\ge1\), where their possible measure singularity is only \((E-|J|)^{-1/2}\). The functions are bounded on each compact row up to E=C. There are only finitely many \(|J|<C\). These facts prove membership in \(\mathcal H_C\), including the harmless cutoff jump at E=C. Every physical point with E<C belongs to \(\Omega_C\).

To prove that the physical restriction loses no dimension, suppose an expression in (6) is zero as a Hilbert row. Integer spins \(J=0,1,\ldots,K\) are all physical on the common interval \(K<E<C\), since \(K\le a/50<C\). Vanishing almost everywhere there and energy analyticity imply pointwise vanishing. The Vandermonde matrix in the distinct numbers \(0^2,1^2,\ldots,K^2\) then sets \(f_0,g_1,\ldots,g_K\) to zero on that interval. Analytic continuation makes each coefficient function zero. Thus the direct-sum dimension in (8) is exact.

## Uniform actual-source functional bound

Only the restrictions to source and shell energies enter the following proof, and all of them have E<C. Write

\[
f(E,J)=f_0(E)+g(E,J),\qquad
 g(E,J)=\sum_{k=1}^KJ^{2k}g_k(E)
\]

there, and define \(\mathcal L_a(u)=-\langle u,n_a\rangle\). Both auxiliary functions are interior Markov functions; no separate null identity is used.

The complete scalar constrained space \(\mathcal E_{L_s}^{(0)}\) satisfies the positive-determinant cardinal comparison from [physical-moment-cost.md](physical-moment-cost.md). Its degree is \(D_s=2L_s\), since both the L-fold clearing-point zero and the physical-origin zero are imposed. In particular,

\[
\|e^{-\lambda\sqrt x}f_0\|_{L^\infty[3/5,1]}
\le5000D_s^4\,82^{D_s}
\|e^{-\lambda\sqrt x}f_0\|_{L^1[4/25,1/5]}.
\tag{14}
\]

For the angular part, at each fixed J the linear combination g belongs to \(\mathcal E_{L_a}\). Only its clearing-point zeros are imposed, so the corresponding cardinal degree is \(D_a=2L_a+1\). Its spin degree is at most \(2K\), and it has \(g(E,0)=0\). The energy and integer-spin interpolation argument from [two-variable-moment.md](two-variable-moment.md) applies to this whole product space:

\[
\sup_{\substack{x\in[3/5,1]\\|J|\le a/10}}
|e^{-\lambda\sqrt x}g(x,J)|
\le10000D_a^4\,166^{D_a}(12e)^{2K}
\sum_{r=0}^{2K}\int_{4/25}^{9/50}
|e^{-\lambda\sqrt x}g(x,j_r)|\,dx,
\tag{15}
\]

where for K positive,

\[
j_r=(r-K)\left\lfloor\frac{a}{50K}\right\rfloor,
\quad 0\le r\le2K.
\]

The scalar node is \(j_K=0\). For K=0 the angular function is identically zero. The interpolation proof uses the full Markov spaces, positivity of the determinant integral and the polynomial spin degree. It never requires that g be a linear combination of the original null generators.

The inherited actual vacuum estimate and cumulative measure bound are

\[
|n_a(E,J)|\le1100aE e^{4\pi\sqrt{aE}},\qquad
\sum_J\int_0^{\kappa a}E\,d\omega_J\le3(\kappa a)^2.
\]

They yield, for either auxiliary function u,

\[
|\mathcal L_a(u)|\le33a^3e^{4\pi M_\gamma a}
\sup_{\substack{x\in[3/5,1]\\|J|\le a/10}}
|e^{-\lambda\sqrt x}u(x,J)|.
\tag{16}
\]

For \(u=f_0\), the left side still includes all physical source spins. Equation (16) uses no point-evaluation or leading-source replacement.

Define the scalar and nonzero-spin denominators of the actual combined test f by

\[
\mathcal D_s(f_0)=\int_B^U|f_0|H_{a,0}\,d\omega_0,
\]

\[
\mathcal D_p(f)=\sum_{r\ne K}\int_{41a/200}^{U}
|f(E,j_r)|H_{a,j_r}(E)\,d\omega_{j_r},
\qquad\mathcal D_{\rm mix}(f)=\mathcal D_s(f_0)+\mathcal D_p(f).
\tag{17}
\]

The reserve lower bounds on the two patches, combined with (14)–(16), give

\[
|\mathcal L_a(f_0)|\le A_s\mathcal D_s(f_0),
\qquad
|\mathcal L_a(g)|\le A_a\mathcal D_a(g),
\]

where \(\mathcal D_a(g)\) is the narrow-shell denominator summed over all selected spin nodes. On that patch,

\[
H_{a,J}\le H_{a,0},\qquad
\frac{d\omega_J}{d\omega_0}\le\frac{41}{\sqrt{1665}}<2.
\]

The triangle inequality for \(g(E,j_r)=f(E,j_r)-f_0(E)\), followed by summation over the \(2K\) nonzero nodes, therefore proves exactly the same bound as in [mixed-thermal-union.md](mixed-thermal-union.md):

\[
\mathcal D_a(g)\le\mathcal D_p(f)+4K\mathcal D_s(f_0),
\]

\[
\boxed{|\mathcal L_a(f)|\le(A_s+4KA_a)\mathcal D_{\rm mix}(f).}
\tag{18}
\]

For K=0 this is just the scalar estimate. Equation (18) controls arbitrary coefficient cancellation in the complete containing space; it is not a sum of bounds on basis vectors.

Hahn–Banach extension in the finite sum of weighted shell \(L^1\) spaces, followed by \((L^1)^*=L^\infty\), gives a real output with (10). The source functional is well-defined on shell restrictions because (18) kills its restriction kernel. The physical row independence can also be proved on the selected nodes, but is not needed for this extension. Endpoint values and exceptional null sets can be zero, and reflection averaging makes the output even in spin. The inherited shell geometry proves (9).

## Growth and retained original moments

For (11), write \(m=\lfloor a/256\rfloor\). At \(a\ge1024\), the mixed-union degree calculation gives

\[
L_s=T+33,\qquad L_a=65+7m.
\]

Thus

\[
\boxed{\dim\mathcal V_{\rm amb}
=14m^2+132m+2T+67,
\qquad
\lim_{a\to\infty}\frac{\dim\mathcal V_{\rm amb}}{a^2}
=\frac{14}{256^2}.}
\tag{19}
\]

The prior mixed union has dimension \(T+1+m(m+1)\) at these scales, so the dimension ratio tends to fourteen. The cost constants and their polynomial factors are unchanged. The two rates are still

\[
\frac{\log82}{8}-w_s<-\frac3{80},\qquad
\frac{14\log166+2\log(12e)}{256}-w_a<-\frac9{64},
\]

which proves (12).

Let \(\mathcal M_{\rm old}\) denote the original mixed null rows restricted to \(\Omega_C\), and let \(\Pi_<\) be multiplication by \(\mathbf1_{E<C}\). The exact polynomial-pair differential module shows coefficientwise that each positive spin power in an original angular row belongs to \(\mathcal E_{L_a}\). Its full scalar restriction, after adding the old thermal part, belongs to \(\mathcal E_{L_s}^{(0)}\). One can see the zero constraints coefficientwise because the numerator pair is polynomial in \(J^2\), and each interior coefficient is analytic at x=0. Therefore

\[
\boxed{\Pi_<\mathcal M_{\rm old}\subset\mathcal V_{\rm amb}.}
\tag{20}
\]

The actual numerator \(F=n_a+r\) is supported below C. For every original null row v,

\[
\langle v,F\rangle=\langle\Pi_<v,F\rangle=0.
\tag{21}
\]

This preserves every old thermal and angular moment. In general \(\mathcal M_{\rm old}\) itself is not a subspace of \(\mathcal V_{\rm amb}\): nonzero-spin parts of \(\Omega_C\) have E greater than C, and the original rows may have tails there. Equation (20) is an interior-trace inclusion only. It gives no global null identity for the ambient tests and no projector-order comparison with the old full Hilbert space. If original global rows are kept alongside the ambient tests in a later Gram certificate, their moments are still satisfied by (21); their Hilbert tails must be represented explicitly.

## Scalar rank constraint

The [binomial scalar rank correction](scalar-rank-correction.md) preserves any energy-dependent spin polynomial of degree at most \(2K+1\). On its support \(E<C\), every test in (6) is a polynomial of degree at most \(2K\). Thus for the slope choice (11) and \(a\ge200\), that correction preserves the whole ambient family, not merely the original null generators.

Consequently one may also impose

\[
\langle g_C,n_a+r+q\rangle=0,
\qquad
\langle f,n_a+r+q\rangle=0\quad(f\in\mathcal V_{\rm amb}),
\]

\[
\|(r+q)/H_a\|_\infty
\le3(A_s+4KA_a)+C_Ra^{12}e^{-\delta a},
\tag{22}
\]

with \(C_R\) and \(\delta>3/2\) from that theorem. This retains rate (12). The rank row is independent because its scalar trace \(\sqrt E\) is not analytic with a linear zero at E=0; it adds one Hilbert test. This use of the reserve estimate retains its stated regime \(K=\lfloor a/256\rfloor\); only the algebraic binomial cancellation is general in K.

The enlarged test family and the optional rank constraint remain moment statements. They do not estimate the remaining inverse-weighted cross-Gram spectrum, full Schur energy or true threshold functional.

The complete [independent review](../work/ambient-moment-cost-review.md) records two full audits of the dimension, Hilbert origin and cutoff, complete-space tensor bound, actual source, trace-only containment and rank-lift corollary. Both audits passed after the TeX delimiter correction in (6). No mathematical modification was required.
