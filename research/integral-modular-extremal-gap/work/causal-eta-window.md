# A flat causal window and its complete scalar constraint

A causal inverse of the full scalar differential operator produces an exactly flat positive scalar prefix. This removes the normalized Jacobi lobe growth in [the previous normalization test](delayed-eta-normalization.md): the previously obstructing first negative angular row becomes affordable at the full present source-envelope rate.

There is nevertheless a different obstruction. For the same delayed eta/Faber form, **every even window**, including arbitrary linear combinations of windows used to cancel the mean, obeys an exact weighted identity on its complete scalar row. At the actual endpoint \(g/A\to .15\), a flat positive prefix through \(.175A\) can be amplified only at rate
\[
\limsup_{A\to\infty}A^{-1}\log t_A
\le 4.663735655634\ldots
\tag{1}
\]
against a donor whose scalar density has the canonical-order upper bound on this compact energy interval. The present source-envelope rate is \(5.219205700775\ldots\). Even supplying a canonical-order scalar floor at \(.15A\), whose rate is \(4.866934411168\ldots\), exceeds (1).

This is a constraint on the **complete scalar measure**, rather than on an isolated summand or an upper bound for the response. It covers the later scalar Fourier terms and any same-form mean correction. It does not cover combinations of distinct Faber forms, a larger Fourier cancellation prefix, different limiting parameters, or a reserve with a larger actual exponent. Nor does a source upper envelope establish the size of the actual deficit.

The [entry](../ENTRY.md) was read in full. This note uses the delayed holomorphic form and boost construction proved in [delayed eta response](delayed-eta-response.md). The `charge_difference` helper derived the angular transfer identity and audited the complete scalar adjoint and endpoint regularity. Only this new note is written.

## Parameter

Fix the limiting parameters
\[
\kappa=.15,\qquad b=.175,\qquad T=1/4.
\tag{2}
\]
Use
\[
N=2m+1,\qquad e_0=N/12,\qquad
g=e^{-2T}e_0,\qquad g/A\longrightarrow\kappa,
\]
and choose the smallest delayed prefix
\[
K=L+1
=\left\lceil 2e^{2T}A
\bigl(b-\sqrt{b g/A}\bigr)\right\rceil,
\qquad d=m+12L.
\tag{3}
\]
Bounded rounding does not affect any action below. Set
\[
u=e^{2T}\kappa=.247308190605019\ldots,
\quad
\ell=2e^{2T}(b-\sqrt{b\kappa})
=.042805692777193\ldots,
\]
\[
\nu=12u,
\qquad D=6u+12\ell=1.997517456956428\ldots.
\tag{4}
\]
Thus \(e_0/A\to u\), \(N/A\to\nu\), \(L/A\to\ell\), and \(d/A\to D\).

The fixed holomorphic form is
\[
f_{N,L}(q)=q^{N/24}\sum_{n\ge0}a_nq^n,
\qquad a_0=1,\quad a_1=\cdots=a_L=0.
\tag{5}
\]
It has weight \(d+1/2\). The underlying homogeneous modular function is \(y^{d+1/2}|f_{N,L}|^2\), with distributional inputs
\[
\frac{a_n a_l}{(2\pi)^d}\,
\delta^{(d)}_{E=e_0+n+l},\qquad J=n-l.
\tag{6}
\]
An even compact boost window turns (6) into ordinary signed row measures. A window in \(C^{d-1,1}\) is sufficient: its \(d\)-th weak derivative is bounded, so the input derivatives produce a density, with no delta at a window endpoint. The usual \(d\omega_J=dE/\sqrt{E^2-J^2}\) reference measure absorbs the boost fold.

Write
\[
R(E,J)=\frac{E+\sqrt{E^2-J^2}}2.
\]
The choice (3) puts every nonleading outer response at \(R\ge bA\). A window of width at most \(T\) has gap at least \(g\) and zero threshold.

## Exact causal normalization

For a scalar input at \(e_0\), put
\[
P_d(X)=\prod_{r=0}^{d-1}(X+2r),
\qquad u_E=\frac12\log(E/e_0).
\]
Its ordinary scalar density is
\[
h(E)=\frac{P_d(\partial_u)w(u_E)}
{2E(4\pi e_0)^d}.
\tag{7}
\]
This formula includes the entire differential operator. Define
\[
v(E)=E^{d-1}w(u_E).
\]
The elementary operator identity
\[
P_d(2E\partial_E)w
=2^d E\,\partial_E^d(E^{d-1}w)
\]
gives the particularly simple physical normalization
\[
\boxed{\displaystyle
h(E)=\frac{v^{(d)}(E)}{2(2\pi e_0)^d}.}
\tag{8}
\]
Consequently the causal solution with \(h(E)=1\) at onset is
\[
v(E)=\frac{2(2\pi e_0)^d}{d!}(E-g)_+^d,
\qquad
w(u)=\frac{2e_0(2\pi e_0)^d}{d!}
e^{2u}\bigl(1-e^{-2(u+T)}\bigr)_+^d.
\tag{9}
\]
It is exactly flat in ordinary physical energy density; no small packet mass is divided out.

Equivalently, the causal inverse of \(P_d\) has Green function
\[
G_d(s)=\mathbf 1_{s\ge0}
\frac{(1-e^{-2s})^{d-1}}{2^{d-1}(d-1)!}.
\tag{10}
\]
Applying it to \(2e_0(4\pi e_0)^d e^{2u}\mathbf1_{u>-T}\) gives (9). The causal onset lies exactly at \(g\); no smaller starting gap is needed for an ordinary-density deficit.

Here is an explicit compact, even completion. Choose \(d+1\) distinct donor nodes
\[
bA=E_1<\cdots<E_{d+1}=cA<e_0,
\]
where \(b<c<u\) is fixed. Let \(\ell_i(x)\) be the degree-\(d\) Lagrange cardinal polynomial for those nodes. On the negative half of the boost axis set
\[
v_-(E)=\frac{2(2\pi e_0)^d}{d!}
\left[(E-g)_+^d-
\sum_{i=1}^{d+1}\ell_i(g)(E-E_i)_+^d\right],
\quad
w_-(u)=E^{1-d}v_-(E).
\tag{11}
\]
Polynomial interpolation makes the bracket zero above \(cA\). It is nonnegative: writing \(\xi_0=g,\xi_i=E_i\), the coefficients are \(D_0/D_i\), where \(D_i=\prod_{j\ne i}(\xi_i-\xi_j)\); the divided difference of \((E-x)_+^d\) has the same sign as \(D_0\). Thus
\[
w_{\rm out}(u)=w_-(u)+w_-(-u)
\tag{12}
\]
is a nonnegative even window in \(C^{d-1,1}\), compactly supported in \([-T,T]\). Below \(e_0\), its leading scalar density is exactly
\[
h(E)=\mathbf1_{E\ge g}
-\sum_i\ell_i(g)\mathbf1_{E\ge E_i}.
\tag{13}
\]
In particular it is one on \([g,bA)\). The reflected half first contributes at \(E=e_0^2/(cA)>e_0\).

To cancel the mean, choose any nonzero smooth even nonnegative window \(w_{\rm in}\), supported in
\[
|u|\le T_b:=\frac12\log\frac{e_0}{bA}.
\]
Set
\[
W=w_{\rm out}-\lambda w_{\rm in},
\qquad
\lambda=
\frac{\int w_{\rm out}(u)\cosh u\,du}
{\int w_{\rm in}(u)\cosh u\,du}.
\tag{14}
\]
The boost mean identity gives exact zero mean. Every response of the inner copy has \(R\ge bA\). Thus the full correction has exact zero mean and threshold, gap at least \(g\), and complete scalar density one on \([g,bA)\); all its negative measure lies at \(R\ge bA\).

This is an actual normalized family, although it will fail the required amplitude budget. For example, Chebyshev–Lobatto donor nodes give the exact coefficient norm
\[
\sum_i|\ell_i(g)|
=\left|T_d\!\left(\frac{2g/A-b-c}{c-b}\right)\right|
=\exp[O(A)].
\tag{15}
\]
On each polynomial piece of (11), the boost derivatives through order \(d\) are bounded by \(\exp(CA)(Cd)^k\). The finite-jet composition estimate used for the delayed eta construction then gives an \(\exp(CA)\) input-kernel bound: \(d!/(e-|J|)^d\) costs only \(\exp(CA)\), since \(e-|J|\ge e_0\asymp A\). The holomorphic coefficient estimate in the delayed construction supplies a complete all-row bound of the form
\[
|d\rho_J/d\omega_J|(E)
\le \exp\bigl(CA+C\sqrt{AE}\bigr).
\tag{16}
\]
A polynomial inner window of degree at least \(d+1\) has the same bound. Hence the whole family is an ordinary signed measure with joint all-temperature absolute convergence. Equation (16) is an existence bound, not a proof that the canonical reserve pays for this family.

## Complete angular transfer before the donor region

For an angular input \((e,j)\), let
\[
\Lambda=\sqrt{e^2-j^2},\qquad x=e/\Lambda\ge1.
\]
On the first boost branch define \(A_d\) by
\[
(-\partial_e)^d w
=(2\Lambda)^{-d}A_d(\partial_u,x)w.
\]
Direct differentiation gives
\[
A_1(X,x)=X,
\quad
A_{d+1}=(X+2dx)A_d+2(x^2-1)\partial_xA_d,
\quad A_d(X,1)=P_d(X).
\]
The exact rational identity is
\[
\frac{A_d(X,x)}{P_d(X)}
=\sum_{k=0}^{d-1}
\frac{(d+k-1)!}{(d-1-k)!k!}
\frac{(x-1)^k}{\prod_{r=1}^k(X+2r)}.
\tag{17}
\]
It follows by substitution in the recurrence. Each term is a positive causal operator. Its impulse kernel is also
\[
\delta_0(s)+\partial_s
\mathsf P_{d-1}\!\left(x-(x-1)e^{-2s}\right),
\qquad s\ge0,
\tag{18}
\]
where \(\mathsf P_n\) is the Legendre polynomial.

Let the causal history length be \(S=u+T\ge0\). Since the forcing in (9) is nondecreasing, (18) implies
\[
\frac{(A_dP_d^{-1}H)(u)}{H(u)}
\le
\mathsf P_{d-1}\!\left(x-(x-1)e^{-2S}\right)
\le
\exp\left[(d-1)\operatorname{arcosh}
\left(x-(x-1)e^{-2S}\right)\right].
\tag{19}
\]
This bound concerns the complete derivative, not its top term. For the exponential forcing, the transfer ratio is exactly
\[
z_0\mathsf P_{d-1}(x-(x-1)z_0)
+\int_{z_0}^{1}\mathsf P_{d-1}(x-(x-1)z)\,dz,
\qquad z_0=e^{-2S}.
\tag{20}
\]

Apply this to the first negative Fourier input \(j=L+2,e=e_0+j\), whose sign and coefficient action were proved in the previous note. Let \(r\) solve
\[
2D\sum_{n\ge1}\sigma_1(n)r^n=\ell,
\qquad
\Phi=-2D\log V(r)-\ell\log r,
\quad V(q)=\prod_{n\ge1}(1-q^n).
\]
At (2),
\[
r=.010386519522657\ldots,
\qquad \Phi=.237651185007429\ldots.
\]
Also put
\[
a=\tfrac12\log(1+2\ell/u)=.148632826840199\ldots,
\qquad x=\cosh a=1.011066208753182\ldots,
\quad C_b=4\pi\sqrt b.
\tag{21}
\]
After multiplication by an amplitude of rate \(s\), the negative input has action at most
\[
s+\Phi-Da+
D\operatorname{arcosh}\bigl(x-(x-1)e^{-2S}\bigr).
\tag{22}
\]
Its shaped radius is \(bAe^{2S}+o(A)\), where the canonical-order reserve has rate \(C_be^S\). Using
\(\operatorname{arcosh}(1+z)\le\sqrt{2z}\),
\(1-e^{-2S}\le2S\), and \(e^S\ge1+S\), the reserve minus (22) is at least
\[
C_b-(s+\Phi-Da)-\frac{D^2(x-1)}{C_b}.
\tag{23}
\]
For \(s=5.219205700775\ldots\), this is
\[
.088530310764\ldots>0.
\tag{24}
\]
Thus the previously obstructing actual first negative angular input is affordable before the donor region. Equation (24) does not estimate the window completion or all other rows.

## An even window forces a scalar moment

Let now \(W\) be **any** even window supported in \([-T,T]\), with sufficient regularity for ordinary row measures. It may be signed and may already contain any same-form mean correction. Let \(h\) denote its leading ordinary scalar density (7), and define \(v=E^{d-1}W(u_E)\).

Causal integration of (8), with all endpoint jets through order \(d-1\) zero, gives
\[
v(E)=\frac{2(2\pi e_0)^d}{(d-1)!}
\int_g^E(E-t)^{d-1}h(t)\,dt.
\tag{25}
\]
For \(d\ge2\), differentiating \(W(u_E)=E^{1-d}v(E)\) yields
\[
W'(0)=
\frac{4(2\pi e_0)^d e_0^{1-d}}{(d-2)!}
\int_g^{e_0}t(e_0-t)^{d-2}h(t)\,dt.
\tag{26}
\]
Evenness forces \(W'(0)=0\). Therefore, with
\[
F_A(t)=t(e_0-t)^{d-2}\mathbf1_{[g,e_0]}(t),
\]
every such window obeys
\[
\int F_A(t)h(t)\,dt=0.
\tag{27}
\]
The identity also holds for the \(C^{d-1,1}\) endpoint in (9); it uses ordinary integration and continuous endpoint jets, not an analyticity assumption.

## Passing to the complete scalar row

The scalar inputs of the form are \(e_n=e_0+2n\), with coefficients \(a_n^2\). Put
\[
c_n=e_0/e_n.
\]
Scaling (7) exactly gives the complete ordinary scalar row
\[
H(E)=h(E)+(Bh)(E),
\qquad
(Bh)(E)=\sum_{n\ge K}a_n^2 c_n^{d+1}h(c_nE).
\tag{28}
\]
Only finitely many summands occur on \([g,e_0]\). The adjoint acts by
\[
(B^*F_A)(t)
=\sum_{n\ge K}a_n^2c_n\,
t(c_ne_0-t)^{d-2}\mathbf1_{g\le t<c_ne_0}.
\tag{29}
\]
In particular
\[
0\le\frac{B^*F_A(t)}{F_A(t)}
\le\sum_{n\ge K}a_n^2c_n
\left(\frac{c_ne_0-g}{e_0-g}\right)_+^{d-2}.
\tag{30}
\]

Here is a direct coefficient bound sufficient for the full sum. It is independent of the window. Use
\[
U(q)=E_4(q)^3,
\quad z(q)=qV(q)^{24}/U(q),
\quad
b_r=[z^r]V(q(z))^{-N}U(q(z))^{-L}.
\]
Then
\[
\sum a_nq^n
=\sum_{r=0}^L b_r q^r V(q)^{N+24r}U(q)^{L-r},
\]
and Lagrange inversion gives, for \(r\ge1\),
\[
b_r=\frac1r[q^r]
\bigl(NS(q)-L D_U(q)\bigr)
U(q)^{r-L}V(q)^{-(N+24r)},
\tag{31}
\]
where \(S=\sum\sigma_1(n)q^n\) and \(D_U=qU'/U\).

Choose \(\rho=.001\) and \(R=.01\), and define
\[
V_+(R)=\prod_{n\ge1}(1+R^n),
\quad U_-=\bigl(2-E_4(\rho)\bigr)^3>0,
\quad U_R=E_4(R)^3.
\]
On \(|q|=\rho\), \(|U(q)|\ge U_-\), \(|V(q)|\ge V(\rho)\), and
\[
|D_U(q)|\le
\frac{3\rho E_4'(\rho)}{2-E_4(\rho)}.
\]
Thus (31) bounds \(|b_r|\) by a factor polynomial in \(A\), times
\[
U_-^{-L}V(\rho)^{-N}
\bigl(\rho^{-1}U_-V(\rho)^{-24}\bigr)^r.
\]
The corresponding geometric ratio in the coefficient majorant at \(R\) is
\[
\rho^{-1}U_-V(\rho)^{-24}
\frac{R V_+(R)^{24}}{U_R}
=.119332032011\ldots<1.
\tag{32}
\]
Consequently, uniformly for every \(n\ge0\),
\[
|a_n|\le \operatorname{poly}(A)
\exp\bigl((B_0+o(1))A\bigr)R^{-n},
\]
\[
B_0=
\nu\log\frac{V_+(R)}{V(\rho)}
+\ell\log\frac{U_R}{U_-}
=.233718509728\ldots.
\tag{33}
\]

For \(y=n/A\), the exponential upper bound for a summand of (30) is
\[
\Psi(y)=2B_0+2y\log(1/R)
+D\log\left(
\frac{u^2/(u+2y)-\kappa}{u-\kappa}
\right),
\tag{34}
\]
on the range where the logarithm is defined. The function is decreasing for \(y\ge\ell\). Indeed
\[
\Psi'(y)=2\log(1/R)
-2D\left[
\frac{\kappa}{u(u-\kappa)-2\kappa y}
+\frac1{u+2y}\right].
\]
The derivative is already negative at \(\ell\), and decreases thereafter because \(\kappa>u/2\). Numerically,
\[
\Psi(\ell)=-1.255731473440\ldots,
\qquad \Psi'(\ell)=-56.183015051653\ldots.
\tag{35}
\]
There are only \(O(A)\) nonzero summands. Hence, for some fixed \(\delta>1.25\) and all sufficiently large \(A\),
\[
0\le B^*F_A\le e^{-\delta A}F_A.
\tag{36}
\]
The displayed numerical inequalities have ample room. For a direct certification, truncate at \(M=20\), use \(\sigma_3(n)\le2n^3\), and bound the Eisenstein tail by
\[
\sum_{n>M}\sigma_3(n)q^n
\le\frac{2(M+1)^3q^{M+1}}
{1-q((M+2)/(M+1))^3}.
\]
The tails of \(\log V_+(q)\) and \(-\log V(q)\) are bounded respectively by
\(q^{M+1}/(1-q)\) and
\(q^{M+1}/[(1-q)(1-q^{M+1})]\).
These bounds certify, for example, \(B_0<.234\), ratio (32) below \(.12\), and \(\Psi(\ell)<-1.25\).

There is no infinite inverse issue. The largest dilation is \(c_K\), and
\[
\frac{c_K^2e_0}{A}\longrightarrow
\left(\frac{u}{u+2\ell}\right)^2u
=.136469887615\ldots<\kappa.
\tag{37}
\]
Thus \((B^*)^2F_A=0\) on the causal domain \(t\ge g\), exactly for all sufficiently large \(A\). Define
\[
\widetilde F_A=F_A-B^*F_A.
\]
Then
\[
(1-e^{-\delta A})F_A\le\widetilde F_A\le F_A,
\qquad
(I+B^*)\widetilde F_A=F_A.
\tag{38}
\]
Equations (27)–(28) therefore imply the exact complete-row identity
\[
\boxed{\displaystyle
\int_g^{e_0}\widetilde F_A(E)H(E)\,dE=0,
\qquad \widetilde F_A>0\text{ on }(g,e_0).}
\tag{39}
\]

## Actual reserve and the amplification cap

Suppose the complete correction has scalar density
\[
H(E)=1\qquad(g<E<bA),
\tag{40}
\]
as in the explicit family (11)–(14). More generally, \(H\ge1\) on this interval gives the same conclusion. Let the actual positive donor \(\mu_A\) have ordinary scalar density \(p_A\) on \([g,e_0]\), with the uniform canonical-order upper bound
\[
p_A(Az)\le
\exp\bigl((4\pi\sqrt z+o(1))A\bigr),
\qquad \kappa\le z\le u.
\tag{41}
\]
Polynomial factors are absorbed in \(o(A)\). If \(\mu_A+t_A\rho_A\) is positive, (39) forces
\[
t_A\int_g^{bA}\widetilde F_A(E)\,dE
\le
\int_{bA}^{e_0}\widetilde F_A(E)p_A(E)\,dE.
\tag{42}
\]
This comparison uses the actual complete scalar row, so cancellation by later scalar inputs has already been included.

The common powers of \(A\) in the two integrals cancel. By (38), their exponential ratio is bounded by
\[
\limsup A^{-1}\log t_A
\le
\sup_{b\le z<u}\bigl[4\pi\sqrt z+D\log(u-z)\bigr]
-D\log(u-\kappa).
\tag{43}
\]
The function in brackets is strictly decreasing on \([b,u)\): its derivative is
\(2\pi/\sqrt z-D/(u-z)<0\) already at \(b\), and decreases thereafter. Thus (43) becomes
\[
\boxed{\displaystyle
\limsup A^{-1}\log t_A
\le4\pi\sqrt b+D\log\frac{u-b}{u-\kappa}
=4.663735655634\ldots.}
\tag{44}
\]
The flat causal prefix is therefore affordable only below this necessary rate for a donor satisfying (41). The full source-envelope rate exceeds it by
\[
5.219205700775\ldots-4.663735655634\ldots
=.555470045141\ldots.
\tag{45}
\]
Adding a canonical-order positive scalar floor at the target endpoint would require rate at least \(4\pi\sqrt{.15}=4.866934411168\ldots\), also above (44).

The causal construction eliminates the old local lobe obstruction but cannot complete the requested repair at the presently required upper-envelope amplitude. The remaining viable changes must alter something outside this theorem: for example, use distinct holomorphic forms whose complete scalar moment constraints can cancel, change the limiting delay parameters, or establish a smaller actual deficit. No affordable complete correction or improved extremal-gap coefficient is claimed here.
