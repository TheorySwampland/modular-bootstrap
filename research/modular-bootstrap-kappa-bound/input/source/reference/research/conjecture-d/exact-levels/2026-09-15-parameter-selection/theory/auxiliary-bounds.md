# Smaller auxiliary scales with the full finite error retained

Date: 2026-09-15. This is an analytical parameter-domain extension of the
frozen estimates below. It is not a computation of moments, a selected
spectrum, or a proof of the proposed replacement selector. No historical
certificate is being changed or applied to a new tuple without rechecking
its hypotheses.

The sources are the frozen
[vacuum bounds](../../2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md),
[completion bounds](../../2026-09-14-first-three/parameters/frozen/completion-global-constants.md),
and [ordered certificate](../../2026-09-14-first-three/parameters/frozen/ordered-parameter-certificate.md).
All canonical-kernel, inverse, and anchor dependencies of those proofs
remain assumptions of this parameter calculation.

## 1. Fixing the auxiliary constants before the final kappa

Retain

\[
\eta=\frac18,\quad \tau_0=\frac1{64},\quad
\gamma=\frac\pi4,\quad C_{\rm comp}=373000,\quad
c_{\rm bud}=\frac1{64},\quad K_*=1500000,\quad A=3000002.
\]

First restrict the prospective parameter domain to

\[
0<\kappa\le2^{-40},\qquad a\ge100,\qquad b=\kappa a\ge2.
\tag{A1}
\]

This domain is fixed before selecting an individual kappa. Uniformly on
this domain, choose the absolute constants

\[
\boxed{R_0=5,\qquad C_N=31,\qquad R=1024.}
\tag{A2}
\]

Thus \(R_0>3\), \(R\ge16R_0\), and \(R\ge C_N^2\), by the
integer comparisons \(1024\ge80\) and \(1024\ge961\). Set
\(T=R_0b\), \(U=Rb\). In particular \(T\ge10\); the frozen tail
proof allows equality at 10 and does not require a larger threshold.

## 2. Retain sqrt(kappa) in the reference bound

Equation (V10) of the vacuum source gives, without a choice of R0,

\[
|q_j^{\rm ref}(e)-q_{B_a,j}(e)|
\le a\sqrt e\,
\exp\{4\pi\sqrt{ab}+372000b\}.
\]

Since \(b=\sqrt\kappa\sqrt{ab}\) and \(4\pi<13\), division by
\(H_a(e)=\exp(7\sqrt{ae})\) yields the ratio bound

\[
a\sqrt e\,
\exp\{(13+372000\sqrt\kappa)\sqrt{ab}-7\sqrt{ae}\}.
\tag{A3}
\]

The frozen example replaced \(\sqrt\kappa\) by \(1/10\), producing
the much larger coefficient 37213. That replacement is sufficient but
unnecessary on (A1). Here

\[
7\sqrt{R_0}-13-372000\sqrt\kappa
>1-\frac{372000}{2^{20}}>\frac12,
\tag{A4}
\]

where \(\sqrt5>2\) and \(744000<2^{20}\). This leaves a uniform
positive reference-repair margin before choosing the final kappa.

Both the vacuum remainder ratio and (A3) decrease with e above T. Thus
the following finite endpoint tests imply
\(|q_j^{\rm ref}-q_j^{(1)}|\le H_a/2\) for every physical
\(e\ge T\):

\[
\log(2048aT)\le\frac57\sqrt{aT},\qquad
\log(4a\sqrt T)\le\frac12\sqrt{ab}.
\tag{A5}
\]

These allocate at most H/4 to each term. The second test uses a deliberately
smaller margin than the actual margin in (A4). Monotonicity follows by
differentiating the logarithms of \(ae\exp[-(5/7)\sqrt{ae}]\) and
\(a\sqrt e\exp[-7\sqrt{ae}]\); their derivatives are negative for
\(a\ge100,e\ge T\ge10\).

Once this reference invariant holds, the old rows are positive above
T+1 by the unchanged denominator-one comparison in the frozen vacuum
proof. Apply (V11) at \(W=T+1\). Since \(b\ge2\),

\[
T+1\le(R_0+1/2)b,\qquad
4\pi\sqrt{a(T+1)}<13\sqrt{R_0+1/2}\sqrt{ab}.
\]

Moreover,

\[
169\left(5+\frac12\right)=\frac{1859}{2}<31^2,
\qquad 13+\frac{372000}{2^{20}}<14<31.
\]

Consequently the rederived negative-mass estimate is

\[
\boxed{N_-\le3304a(T+1)^2\exp(31\sqrt{ab}).}
\tag{A6}
\]

The frozen statement with CN=78013, or its displayed generic condition
CN≥37213, is not being substituted verbatim. Formula (A6) is derived
anew from (V11), retaining the smaller coefficient justified by (A1).

More generally, this argument permits

\[
C_N\ge\max\{13\sqrt{R_0+1/2},\ 13+372000\sqrt\kappa\},
\tag{A7}
\]

or a constant uniform upper bound for the right-hand side over a
preselected kappa domain.

## 3. The complete initial error for R below 372000

Let

\[
\tau=R\kappa,\quad W=U+1,\quad B_0=2U+4,\quad
x=\sqrt{aU}=a\sqrt\tau,\quad k=\lfloor x\rfloor,
\quad\rho_*=\eta\sqrt{a/W},\quad
\lambda=\log\frac\eta{\sqrt\tau}>0.
\]

Require \(W\le\tau_0a\), \(\rho_*\ge2\), and the initial-cell
geometry already used in Section 1. Equation (CG21), whose derivation
uses no lower bound \(R\ge372000\), applies to each initial residual.
The sum of their source variations is bounded by (V11); the initial
cells are disjoint rowwise. This proves the full bound

\[
\mathcal E_{\rm init}\le
6608aW^2\sqrt{aB_0}\,
\exp\{373000B_0+4\pi\sqrt{aW}+372000b\}\rho_*^{-k}.
\tag{A8}
\]

Although Section 6 of the frozen completion note states R≥372000 as
a common hypothesis, inspection of (CG21) and (V11) shows that it is
not needed for (A8). Its first use is the later simplification
\(372000b\le\tau a\). That simplification is **not valid** at
R=1024 and is not made here.

Retaining the exact identity
\(372000b=(372000/R)\tau a\), together with the unchanged concavity
and floor estimates (CG31), gives

\[
\begin{split}
\log\mathcal E_{\rm init}\le{}&
x\,[13+C_1(R)\sqrt\tau-\lambda]+\mathcal R(a),\\
C_1(R)={}&746000+\frac{372000}{R},\\
\mathcal R(a)={}&1492000+\frac7{\sqrt\tau}+\lambda
+\log\big(6608aW^2\sqrt{aB_0}\big).
\end{split}
\tag{A9}
\]

In particular \(C_1(1024)=746363+9/32\). Reusing 746001 here
would discard an error term and would be incorrect. Formula (A9)
retains the degree floor, the unit increase U+1, all prefactors, and
the direct remote anchor contribution included in (A8).

A fully finite sufficient condition for the initial budget is

\[
x[\lambda-13-C_1(R)\sqrt\tau]
>1492000+\frac7{\sqrt\tau}+\lambda
+\log\big(52864aW^2\sqrt{aB_0}\big).
\tag{A10}
\]

This is a direct condition for \(\mathcal E_{\rm init}<1/8\).
It does not assert the stronger displayed exponential kappa restriction
of the notes.

## 4. Every remaining reserve has a finite check

The proofs (I1)–(I6) need only R≥16R0 and the reference invariant, so
they carry over. Substitute (A6) into (I4). A sufficient initial
positivity and prescribed-count selector certificate is

\[
\begin{aligned}
4x&>\log12288+5\log(k+1)+k\log6,\\
4x-k\log6-31\sqrt{ab}
&\ge\log(12288\cdot3304)+\log a+2\log(T+1)+3\log(k+1).
\end{aligned}
\tag{A11}
\]

It yields the same strict degree-k positivity and
\(\beta_{\rm init}>k+1/2\) reserve as the frozen proof. Since
\(\sqrt R=32\), \(k\le x\), and \(\log6<2\), the two left sides
after moving the k log6 term are bounded below by 2x and
\((2-31/32)x>x\), respectively.

The uniform tail checks also remain unchanged:

\[
\frac12\sqrt{aT}\ge\log600000+6\log(A(a+T)),
\tag{A12}
\]

\[
8\sqrt{aT}>\log6400000+\log(T+1)+11\log(A(a+T)).
\tag{A13}
\]

The frozen derivative arguments show that these two endpoint checks
imply positivity and \(\beta_{\rm tail}>k+1/2\) for every later cell,
including new spin rows. T=10 is in their stated domain. The exact
endpoint-derivative reserves (I-section and T7) follow under these
same hypotheses. The tail degree rule, the bound \(k+1\le A(a+L)\),
the full completion error budget, and the shell-count proof are
unchanged. In particular, once (A5), (A10)–(A13) and the elementary
geometry are checked, the invariant closes with
\(1/2+1/8+1/64=41/64<1\).

For fixed kappa, these checks can also be extended from a starting
value a0 to every \(a=r a_0\), r≥1. The quantities b,T,U,x scale by r;
T+1, W, B0 and x+1 grow by at most r. The logarithmic right sides of
the two reference, two initial-reserve, and two tail tests grow by at
most \(2,3/2,5,6,6,12\) times log r, respectively. Their sufficient
left sides scale by r. The logarithmic prefactor of (A9) grows by at
most 4 log r. Checking the respective linear coefficients against
these small growth coefficients at a0 therefore proves the uniform
claims without ignoring degree floors or tail-degree ceilings.

## 5. Proposed simple tuple and comparison scope

The proposed starting member is

\[
\boxed{a=200\,2^{48},\quad K=62\,2^{48},\quad
\kappa=\frac1{100\,2^{48}},\quad b=2,}
\tag{A14}
\]

with (A2) and the constants of Section 1. It satisfies
\(a=100K/31\), and its exact cell scales are

\[
T=10,\quad U=2048,\quad
x=k=640\,2^{24}=5\,2^{31}=10737418240,
\quad\sqrt\tau=\frac1{5\,2^{20}}.
\]

The final kappa lies strictly inside the preliminary domain (A1).
The accompanying parameter certificate must evaluate all of the
conditions above using certified rational bounds, rather than infer
validity from the favorable asymptotic bracket alone.

As an exploratory comparison within the same family
\(a=200\,2^{2P}\), taking R=961=31² at P=24 reduces the initial
degree to 10401873920, a reduction of 3.125% from (A14). R=1024
provides simpler power-of-two scales and additional geometric slack.
Keeping the more conservative R0=9 and R=4096 needs P=25 for the
finite (A10) test in this comparison, and gives degree 42949672960.
These are comparisons within a chosen analytic proof and parameter
family, not a proof of global optimality or of a lower bound on every
possible construction.

Even (A14) still has more than ten billion initial moments. Its much
smaller parameter magnitudes do not make a full moment-vector
calculation practical. No low-energy positions or full multiplicities
are asserted here, and old selected-node or moment certificates do
not transfer to (A14). This result supplies a candidate parameter
domain for a future, separately proved spectrum construction.
