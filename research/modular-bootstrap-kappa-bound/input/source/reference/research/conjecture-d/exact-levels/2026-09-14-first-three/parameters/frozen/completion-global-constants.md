# Explicit complete moment-cancellation estimates and error constants

Date: 2026-09-13. Status: **uniform analytical bounds with explicit numerical
constants**, dependent on the reviewed canonical kernel and global inverse/
anchor estimates. The scalar and nonzero-spin cases, endpoint weights, and
direct remote anchor density are included. A central-value point evaluator,
actual cell moments, and a certified spectrum are not supplied by this note.

Fix, in the prescribed parameter order,

\[
 \eta=\frac18,\quad \tau_0=\frac1{64},\quad
 \gamma=2\pi\eta=\frac\pi4<1,
 \qquad C_{\rm comp}=373000,\quad C_{1,\rm tail}=5.
\tag{CG1}
\]

The constant multiplying the following bounds can be taken to be **one**.
For an initial cell in the imported regime,

\[
 |q_{\mathscr D_B(\nu),j}(e)|
 \le\|\nu\|_{\mathrm{TV}}\sqrt a\,\rho^{-k}\sqrt e\,
 \exp\{373000B+\gamma\sqrt{aB}+\gamma\sqrt{ae}\}.
\tag{CG2}
\]

For every short cell of width in `[1/2,1]`, with `L>=1`, `B>V`, `B>=2`,

\[
 |q_{\mathscr D_B(\nu),j}(e)|
 \le\|\nu\|_{\mathrm{TV}}\sqrt B\,2^{-k}\sqrt e\,
 \exp\{373000B+5\sqrt e\}.
\tag{CG3}
\]

Both hold at every physical exterior output `e>B`, `|j|<=e`.
Below we also obtain, **before choosing kappa**, the sufficient degree
constant `K_star=1500000` for the `1/64` tail budget, and the initial-error
coefficients `C_0=13`, `C_1=746001` with a full finite-`a` remainder.
These constants close quantitative estimates; they do not close the
separate computable central-input dependency.

## 1. Source, exact moments, and full completion

Let `nu` be an ordinary signed measure in one integer spin `J`, supported
on `[L,V]`, with `|J|<=L<V<B`. Its exact square-root moments satisfy

\[
 \int(E-|J|)^{r/2}\,d\nu(E)=0\qquad(0\le r\le k),\quad k\ge1.
\tag{CG4}
\]

The mass condition cancels the entire canonical central coefficient in
`R nu`; the first moment cancels the scalar rank correction. It also
follows exactly that `a(nu)=m_g(nu)=0`. These cancellations use the actual
moments, not floating residuals.

Following the imported review, write

\[
 \mu=[(R\nu)d\omega]_{\le B},\quad u=T_B\mu,
 \quad t=\mathfrak a(u),\quad
 \sigma_\nu=\nu-u+t\theta_B.
\tag{CG5}
\]

Here `T_B=(P_B^M)^(-1)` acts on ordinary measures, and `theta_B` is the
anchor defined in `global-anchor-constants.md`. Its full exterior numerator
is the sum of **four** terms:

\[
 q_{\mathscr D_B(\nu),j}(e)=
 (R\nu)_j(e)-(Ru)_j(e)+t(R\theta_B)_j(e)
 +t\mathbf1_{j=0}\mathbf1_{[2B,3B]}(e)
        \frac{\zeta_B(e,0)}{I_B}.
\tag{CG6}
\]

The complete low output is exactly `nu`; the threshold is zero. The last
term of (CG6) is the direct remote numerator and is not part of `R sigma`.
The measures `u` and `theta_B` are absolutely continuous, so no exterior
atoms are introduced. Any singular part of `nu` remains at its prescribed
low support, including a spin-edge atom when present.

## 2. An explicit complex cosine-bracket estimate

For arbitrary complex `u,v`, set `h=|Im(u)|+|Im(v)|`. The identities
`cos(u)cos(v)=(cos(u+v)+cos(u-v))/2` and the twice-integrated cosine
remainder give

\[
 2|\cos(u)\cos(v)-1|
 \le\min\{4,|u|^2+|v|^2\}\,e^h.
\tag{CG7}
\]

Indeed `|cos(w)-1|<=|w|^2 exp(|Im(w)|)/2`; summing the two squares uses
the parallelogram identity. The other bound follows from
`|cos(u)cos(v)|+1<=2e^h`.

For `A>=0`, the elementary square-root inequality is
`|Im sqrt(z^2+A)|<=|Im z|`, with either sign of the root. Under
`E=z^2+|J|`, the two input factors are `z^2` and `z^2+2|J|`. Thus for
the two kernel arguments at denominator `s`,

\[
 |u|^2+|v|^2\le\frac{8\pi^2 e}{s^2}(|z|^2+2|J|),
 \qquad h\le\frac{4\pi\sqrt e}{s}|\Im z|.
\tag{CG8}
\]

The cosine-square-root expressions are entire even series, so this bound
does not require choosing a globally holomorphic square-root branch.
Using `|S(j,J;s)|/s<=1` and

\[
 \sum_{s\ge1}\min(4,A/s^2)
 \le\int_0^\infty\min(4,A/x^2)dx=4\sqrt A,
\tag{CG9}
\]

we obtain an ordinarily convergent estimate of the **intact higher
bracket**. The analytically continued central term has already canceled
by (CG4); no estimate of an ordinary central denominator truncation is
being made.

## 3. Initial and short-cell ellipse geometry

Write `x in [alpha,beta]`, `d=beta-alpha`. On the Bernstein ellipse of
parameter `rho`,

\[
 |\Im z|\le\frac d4(\rho-\rho^{-1}),\qquad
 |z|\le\beta+\frac d4(\rho+\rho^{-1}-2).
\tag{CG10}
\]

For an initial cell take
`rho=1+eta sqrt(a)/d`, `V<=tau_0 a`, with `tau_0=eta^2`. Then
`d<=sqrt(V)<=eta sqrt(a)`, so `rho>=2`. Moreover

\[
 |\Im z|\le\eta\sqrt a/2,\qquad
 |z|\le\tfrac54\eta\sqrt a,\qquad
 |z|^2+2|J|\le\tfrac{57}{16}\eta^2a<a.
\tag{CG11}
\]

Equations (CG7)–(CG9) therefore bound the full higher kernel on the
ellipse by

\[
 8\sqrt2\pi\sqrt{ae}\,e^{\gamma\sqrt{ae}}
 <36\sqrt{ae}\,e^{\gamma\sqrt{ae}}.
\tag{CG12}
\]

The square of the numerical coefficient is below `128*pi^2<1280<36^2`.

For a short cell `d<=sqrt(V-L)<=1`. Choose `rho=2`. Then its height is
at most `3/8`, and

\[
 |z|\le\beta+d/8,\qquad
 |z|^2+2|J|\le2V+1/32<3B.
\tag{CG13}
\]

The second inequality uses `(beta+d/8)^2<=2beta^2+d^2/32`. The higher
kernel is consequently bounded on this ellipse by

\[
 8\sqrt6\pi\sqrt{Be}\,e^{(3\pi/2)\sqrt e}
 <64\sqrt{Be}\,e^{5\sqrt e}.
\tag{CG14}
\]

Here `384*pi^2<3840<64^2` and `3pi/2<5`. This estimate holds uniformly
at arbitrarily large input energies and at a spin opening; it makes no
small-energy assumption.

A holomorphic function bounded by `M` on a Bernstein ellipse has a
Chebyshev remainder after degree `k` bounded on the interval by
`2M rho^(-k)/(rho-1)`. This follows by the annulus Cauchy estimate on
the Chebyshev coefficients. Its polynomial integrates to zero by (CG4).
Consequently the complete raw correction obeys

\[
 |(R\nu)_j(e)|\le128\epsilon\sqrt e\,e^{\delta\sqrt e},
\tag{CG15}
\]

where either

\[
 (\epsilon,\delta)=
 (\|\nu\|_{\mathrm{TV}}\sqrt a\,\rho^{-k},\gamma\sqrt a)
 \quad\hbox{or}\quad
 (\|\nu\|_{\mathrm{TV}}\sqrt B\,2^{-k},5).
\tag{CG16}
\]

The initial coefficient can actually be 72; the common 128 is convenient.
There are no omitted spectral directions or energy-series tails in these
analytic bounds.

## 4. Every low solve and anchor term, with numerical losses

From `global-inverse-constants.md`, the low weight integral is
`W(B)<=3B^2`, the threshold weight at each spin is at most `4sqrt(B)`,
and `||T_B||_(c->c)<=exp(51100B)`. Thus (CG15) implies

\[
 \|\mu\|_c\le1536\epsilon B^{5/2}e^{\delta\sqrt B}
 \le\epsilon e^{6B+\delta\sqrt B},\quad
 \|u\|_c,|t|\le\epsilon e^{51106B+\delta\sqrt B}.
\tag{CG17}
\]

Use `1536<e^8`, `8<=4B`, and `(5/2)log B<=1.25B` for the absorption.
In particular `int sqrt(E)d|u|<=epsilon exp(51107B+delta sqrt(B))`.
This is a bound on an ordinary measure, with the scalar `sqrt(e)`
vanishing integrated exactly through `W(B)`.

The compact real-kernel factor satisfies `3DB<=exp(11B)`, where
`D=345895983`. The component anchor estimates from
`global-anchor-constants.md` are

\[
 |(R\theta_B)_j(e)|\le\sqrt e\,e^{179124B},\qquad
 \sup_{[2B,3B]}|\zeta_B/I_B|\le e^{320010B}.
\tag{CG18}
\]

Accordingly the three additional terms of (CG6) satisfy respectively

\[
 \begin{aligned}
 |(Ru)_j(e)|&\le\epsilon\sqrt e\,e^{51118B+\delta\sqrt B},\\
 |t(R\theta_B)_j(e)|&\le\epsilon\sqrt e\,e^{230230B+\delta\sqrt B},\\
 |t\mathbf1_{j=0,[2B,3B]}\zeta_B/I_B|
 &\le\epsilon\sqrt e\,e^{371116B+\delta\sqrt B}.
 \end{aligned}
\tag{CG19}
\]

In the last bound only `sqrt(e)>=1` was used to put the direct remote
term in the common format. It was neither omitted nor reclassified as
an induced term.

The raw coefficient 128 is less than `exp(5)` and hence less than
`exp(371116B)`. All four terms in (CG6) are bounded by
`epsilon sqrt(e) exp(371116B+delta sqrt(B)+delta sqrt(e))`.
The factor four is at most `exp(B)`. Therefore

\[
 |q_{\mathscr D_B(\nu),j}(e)|
 \le\epsilon\sqrt e\,
 e^{371117B+\delta\sqrt B+\delta\sqrt e}.
\tag{CG20}
\]

For the initial case this proves (CG2). For the tail case,
`5sqrt(B)<=5B`, so exponent `371122B` already suffices in (CG3).
The common rounded constant 373000 is thus valid in both regimes.

## 5. Uniform relative bounds and a fixed tail degree

Take `a>=100` and `H_a(e)=exp(7sqrt(ae))`. The function
`sqrt(e)exp(-lambda sqrt(e))` decreases above `B>=2` for all lambdas
appearing here: `lambda>=6sqrt(a)` initially and `lambda=7sqrt(a)-5>=65`
in the tail. Therefore (CG2) and `2gamma<7` imply

\[
 \sup_{e>B,|j|\le e}\frac{|q_{\mathscr D_B(\nu),j}(e)|}{H_a(e)}
 \le\|\nu\|_{\mathrm{TV}}\sqrt{aB}\,e^{373000B}\rho^{-k},
\tag{CG21}
\]

and (CG3) implies

\[
 \sup_{e>B,|j|\le e}\frac{|q_{\mathscr D_B(\nu),j}(e)|}{H_a(e)}
 \le\|\nu\|_{\mathrm{TV}}B\,e^{373000B}2^{-k}.
\tag{CG22}
\]

For the initial bound the discarded exponent is exactly
`-(7-2gamma)sqrt(aB)<0`; it has not been silently replaced by a positive
factor.

Now assume the current-density invariant from `scheduling-and-tails.md`.
On a tail cell, `|q_current|<=q1+H<=3exp(13sqrt(ae))`, since `4pi<13`.
The scalar cell weight is at most one for `L>=1`. In a nonzero row,
the weight of a length-at-most-one interval is at most
`int_0^1 dt/sqrt(2|J|t)<=sqrt(2)<2`, even at a spin opening. The exact
integer replacement has `M=mu(cell)>0`, hence

\[
 \|\nu\|_{\mathrm{TV}}\le2\|\mu|_{\rm cell}\|_{\mathrm{TV}}
 \le12e^{13\sqrt{a(L+1)}}\le e^{14(a+L)}.
\tag{CG23}
\]

The last step uses `L+1<=2L`, `sqrt(2aL)<=a+L`, and `12<e^3` with
`a+L>=101`. This does not replace signed variation by `2M`.

Use the rational-front schedule with `h=1/8`,
`u_front in [L,L+1/8]`, and

\[
 B=2+\max(U+2,u_{\rm front}),\qquad U\le a.
\]

Writing `S=a+L`, it satisfies `B<=S+33/8<=2S`. All preceding endpoints
are protected by the already proved schedule lemma. Since `2S<=exp(S)`,
(CG22)–(CG23) give

\[
 \mathrm{relative\ error}\le e^{746015S}2^{-k}.
\tag{CG24}
\]

Choose, independently of kappa,

\[
 \boxed{K_*=1500000},\qquad
 k=\left\lceil K_*(a+u_{\rm front})\right\rceil.
\tag{CG25}
\]

The quantity inside the ceiling is rational, so the degree is exactly
computable. Since `k>=K_*S` and `log(2)>1/2`,

\[
 \mathrm{relative\ error}\le e^{-3985S}
 <\frac1{64}(2+L)^{-4}.
\tag{CG26}
\]

Indeed `log(64)+4log(2+L)<6+4S<=5S<3985S`. This proves the full
summable error contract with the already certified budget `1/64`. It
does not establish the current-density invariant or integer-node
solvability independently of their initial and reserve prerequisites.
For those reserve checks, the actual degree also satisfies

\[
 k+1\le A(a+L),\qquad A=2K_*+2=3000002.
\tag{CG27}
\]

This follows from the `1/8` upper-front slack and `S>=1`, and can be
inserted into (T5)–(T6) of `vacuum-global-constants.md`.

## 6. The complete finite initial-error remainder

This section uses the explicit reference-mass bound (V11) of
`vacuum-global-constants.md`, including its anchor dependency. Write

\[
 U=Rb=\tau a,\quad W=U+1,\quad B_0=2U+4,\quad
 k=\lfloor\sqrt{aU}\rfloor,\quad
 \rho_*=\eta\sqrt{a/W}.
\tag{CG28}
\]

Assume `a>=100`, `b>=2`, `R>=372000`, `W<=tau_0 a`, and `rho_*>=2`.
These conditions will be checked after the fixed kappa is chosen.
The initial cells are disjoint rowwise and each signed residual has
variation at most twice the source-cell variation. Summing their source
variations first therefore avoids any unnecessary separate spin-count
factor. Equation (V11) implies

\[
 \sum_i\|\nu_i\|_{\mathrm{TV}}
 \le6608aW^2\exp\{4\pi\sqrt{aW}+372000b\}.
\tag{CG29}
\]

This estimate even permits retained theta atoms in the upper bound,
although they are separate from the cell continuum being replaced.
Each cell has `rho>=rho_*`, and (CG21) thus gives the entirely finite
bound for the **sum** of initial relative errors

\[
 \boxed{\mathcal E_{\rm init}\le
 6608aW^2\sqrt{aB_0}\,
 \exp\{373000B_0+4\pi\sqrt{aW}+372000b\}\rho_*^{-k}.}
\tag{CG30}
\]

There is no asymptotic remainder hidden in (CG30).

For the decisive parameter comparison put
`lambda=log(eta/sqrt(tau))>0`. The elementary concavity and logarithm
inequalities give

\[
 4\pi\sqrt{aW}\le13a\sqrt\tau+\frac{13}{2\sqrt\tau},\qquad
 \log\rho_*\ge\lambda-\frac1{2U}.
\]

Since `k>=a sqrt(tau)-1` and `rho_*>=2`, they imply

\[
 -k\log\rho_*\le-a\sqrt\tau\lambda+\lambda+\frac1{2\sqrt\tau}.
\tag{CG31}
\]

Also `373000B_0=746000tau a+1492000` and
`372000b=(372000/R)tau a<=tau a`. Combining these facts with (CG30)
proves the explicit requested form

\[
 \begin{split}
 \log\mathcal E_{\rm init}
 \le{}&a\sqrt\tau\,[13+746001\sqrt\tau-\lambda]\\
 &+1492000+\frac7{\sqrt\tau}+\lambda
 +\log\!\left(6608a(\tau a+1)^2\sqrt{a(2\tau a+4)}\right).
 \end{split}
\tag{CG32}
\]

Thus the numerical coefficients can be taken to be

\[
 \boxed{C_0=13,\qquad C_1=746001.}
\tag{CG33}
\]

In particular the asymptotic sign requirement is exactly the check
`log(eta/sqrt(R kappa))>13+746001sqrt(R kappa)`. A **finite** sufficient
test for the initial error budget `1/8` is

\[
 \begin{split}
 a\sqrt\tau\,[\lambda-13-746001\sqrt\tau]\ge{}&
 1492000+\frac7{\sqrt\tau}+\lambda\\
 &+\log\!\left(52864a(\tau a+1)^2\sqrt{a(2\tau a+4)}\right).
 \end{split}
\tag{CG34}
\]

This keeps the floor loss, the `U+1` and `B_0` increments, the complete
source mass, and all polynomial factors. No kappa or finite-a threshold
is selected or marked certified by this note. The existing candidate
`R=10^10` satisfies the stated lower bound on R and may be used only
after its upstream inverse/anchor/reference dependencies are accepted.

## 7. Arithmetic certificate and remaining application dependencies

Run

```sh
python3 notes/research/conjecture-d/construction/src/completion_global_certificate.py
```

It writes `certificates/completion-global.json`, checks the explicit
finite rational margins and degree/error exponents, and records source
hashes. Canonical kernel identities, whole-space inversion, the exact
anchor identities, and the current-density invariant remain analytical
dependencies; no numerical residual substitutes for them. The certificate
does not claim that (CG34) has been evaluated for an unchosen kappa and a0.
