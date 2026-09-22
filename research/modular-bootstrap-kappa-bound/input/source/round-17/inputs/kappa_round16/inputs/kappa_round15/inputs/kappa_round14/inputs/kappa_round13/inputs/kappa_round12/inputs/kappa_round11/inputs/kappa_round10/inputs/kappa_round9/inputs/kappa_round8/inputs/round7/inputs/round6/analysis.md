# Conjecture D, round 6: a Schur-complement bound and a wider threshold anchor

Date: 17 September 2026.

## 0. Results, scope, and dependencies

This round supplies two improved **sufficient** parameter families. Throughout
`a=(c-1)/12=100K/31`, `b=kappa*a`, and `c_L=c_R=c`.

| Variant | Explicit finite value of kappa | Open endpoint of the fixed sufficient estimate |
|---|---:|---:|
| Original anchor on [2B,3B] | 0.000063 | 0.0000631673137485260991089283682... |
| New anchor on [2B,20000B] | 0.000306 | 0.0003064345312297140899432233436... |

Both use a delayed common initial cutoff, as already permitted and justified
in round 5. Their cutoff constants differ from round 5. The second variant
additionally changes the threshold anchor. It is not the same individual
spectrum or the same frozen effective implementation.

The larger explicit value is

\[
\boxed{\kappa=\frac{153}{500000}=3.06\times10^{-4}.}
\]

It is approximately 7.3913 times round 5's explicit value 4.14e-5.
For both explicit examples, `a0=10^10`, `K0=3100000000`. The complete initial
relative errors are respectively less than `exp(-2000000)` and
`exp(-2600000)`. All finite conditions persist at every `K>=K0` with the
same selected kappa and auxiliary constants. For each fixed smaller positive
kappa below the appropriate open endpoint, sufficiently large K is covered;
there is no assertion of one K0 uniform as kappa approaches zero or an endpoint.

### Logical strength

The results are conditional on the canonical kernel and its continued
all-spin arithmetic estimate, full positive compression/Gram identity,
round-4 full-space inverse on B>=10000, and the signed prescribed-count
quadrature and complete modular-limit mechanism. The original-anchor case
also uses round 4's normalization and same-interval supremum estimate.

The new mathematical arguments are:

1. Energy-polynomial propagation gives a normalization lower bound for the
   wider anchor.
2. A Schur-complement energy identity controls the completed anchor without
   paying a second full inverse norm in its exterior output.
3. Local analytic approximation converts that energy estimate to a uniform
   pointwise numerator bound, including spin openings.
4. The new pointwise bound, with its extra polynomial energy factor, is
   propagated through reference, moment, source, initial and tail estimates.

The numerical verifier checks the displayed numerical inequalities. It does
not prove the operator identities merely by numerical sampling, formally
verify the inherited analytic premises, or compute a spectrum. The new
analytic proof, particularly Section 3, remains suitable for independent
mathematical scrutiny. An exact inequality certificate is not such scrutiny.

If kappa_* denotes the supremum attainable by the enlarged mechanism, the
conclusion is a lower bound on kappa_*, not an impossibility result above
these endpoints. No global optimization or sharp spectral bound is claimed.

### Preservation

No repository file, adopted spectrum, original certificate, or numerical
runtime has been changed. The supplied package preserves the round-5 inputs,
including its round-4 dependency and arithmetic certificate. Their stated
claims are not silently transferred to the new anchor. In particular, the
new-anchor short-cell completion estimate is rederived in Section 7 instead
of invoking an old theorem for a different repair operator.

## 1. Primitive inputs and exact anchor identities

Write the real symmetric kernel including the rank correction as
`mathcal R=Q+12 g tensor g`, and `P_B=I+mathcal R_B`. All measure bands are
closed at their upper endpoint and retain edge atoms. The scalar zero-energy
atom is separate from the ordinary measure space.

The inputs used below are

\[
P_D\succeq0,\qquad \|P_D\|\le L_0D^3,\quad L_0=2\times10^9,
\tag{1.1}
\]

for every finite D>=2, and, for B>=B_*=10000,

\[
\|P_B^{-1}\|_{\mathcal H_B}\le e^{28B},\qquad
\|T_B\|_{c\to c},\ \|T_B\|_{\mathrm{TV}\to\mathrm{TV}}\le e^{29B}.
\tag{1.2}
\]

Here `T_B` is the corresponding inverse on ordinary finite measures. Its
restriction to a measure with Hilbert numerator is the Hilbert inverse.
It preserves the entire singular part of any prescribed input measure.
The primitive kernel and weight bounds include

\[
D_0=345895983,\quad
|\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}
\quad(E\le C),
\tag{1.3}
\]
\[
|\mathcal R_{j0}(e,E)|\le63\sqrt{eE},\quad
\sum_j\int_{|j|}^B e\,d\omega_j\le3B^2,\quad
\sum_j\int_{|j|}^B e^2\,d\omega_j\le3B^3,
\tag{1.4}
\]
\[
\sum_j\int_{|j|}^B\sqrt e\,d\omega_j\le3B^2,
\qquad |c_j|\le4\sqrt B\quad(|j|\le B).
\tag{1.5}
\]

These formulas retain `d omega_0=de/e`, not a finite scalar reference
measure. The inverse bound (1.2) is inherited, not improved in this round.

### 1.1 The threshold row does not depend on the eventual anchor interval

For a physical scalar input E define

\[
\zeta_B(E,0)=-1-\mathfrak a\bigl(T_B[
  (\mathcal R_{\le B,(E,0)})d\omega]\bigr).
\tag{1.6}
\]

For an interval `[2B,Lambda B]`, Lambda>2, put

\[
I_B^{(\Lambda)}=\int_{2B}^{\Lambda B}\zeta_B(E,0)^2\frac{dE}{E},
\quad
\psi_B=\mathbf1_{j=0,[2B,\Lambda B]}
       \frac{\zeta_B(E,0)}{I_B^{(\Lambda)}}\frac{dE}{E},
\tag{1.7}
\]
\[
v_B=T_B[(\mathcal R\psi_B)_{\le B}d\omega],\qquad
\theta_B=\psi_B-v_B.
\tag{1.8}
\]

Whenever I>0, boundedness and Fubini give the exact identities

\[
[\theta_B+(\mathcal R\theta_B)d\omega]_{\le B}=0,
\qquad
\mathfrak a(\theta_B)=\int\zeta_B\,d\psi_B=1.
\tag{1.9}
\]

The anchor has no atoms; its support lies below Lambda B. The same repair
formula `sigma=T_B nu-a(T_B nu)theta_B` therefore preserves the vacuum,
threshold, prescribed low output, and all input atoms for either Lambda=3
or Lambda=20000. Changing Lambda changes the anchor, not the kernel or T_B.

## 2. A wide-anchor normalization with exponent 42

In this section Lambda=20000. Set E=2Bz. The exact scalar row is

\[
\zeta_B(2Bz,0)=A_B(z)+c_B\sqrt z,\qquad A_B(0)=-1,
\tag{2.1}
\]

where only A_B is asserted to be entire in energy. The exceptional square
root comes from the scalar rank term and is kept exact.

Use the Bernstein ellipse of parameter 3/2 over `[1,10000]`. Its relevant
geometric quantities, already evaluated in round 4, are

\[
\max|z|=83333/8,
\quad \max|\operatorname{Im}\sqrt z|=\sqrt{3325/8},
\quad A_H=101/99.
\tag{2.2}
\]

The factor A_H is the energy-polynomial extrapolation factor to zero.
Because the input energy is now 2Bz, the intact scalar-input cosine bracket
has complex growth at most

\[
\exp\{4\pi\sqrt2\,B\max|\operatorname{Im}\sqrt z|\}<e^{364B}.
\]

It has no continued central term. Retaining the scalar endpoint factor gives

\[
|Q_{j0}(e,2Bz)|\le3\times10^6 Be\,e^{364B},\quad |j|\le e\le B.
\tag{2.3}
\]

For example, the unrounded prefactor is bounded by
`16 pi^2 (83333/8) zeta(2)`, less than 3e6. The threshold-weighted ordinary
column norm is consequently at most `10^8 B^4 exp(364B)`. Applying (1.2)
and including the constant -1 yields

\[
\sup_{\mathcal E}|A_B|\le e^{395B}=:M_B\quad(B\ge B_*).
\tag{2.4}
\]

### 2.1 Polynomial elimination of the rank term

Approximate A_B by a degree-N Chebyshev truncation p_N on `[1,10000]`.
The polynomial `q_N(s)=p_N(s^2)+c_B s` has degree at most 2N on `[1,100]`.
Writing n=N+1 and
`delta=||zeta_B(2Bs^2,0)||_{L2([1,100],ds)}`, one has

\[
\|q_N\|_2\le\delta+40M_B(3/2)^{-N},\quad
\|q_N\|_\infty\le n\|q_N\|_2,\quad
\|q_N'\|_\infty\le n^3\|q_N\|_\infty.
\tag{2.5}
\]

These are the elementary Legendre norm and cubic derivative bounds.
Now

\[
(s\partial_s-1)q_N(s)=r_N(s^2),\qquad
r_N(z)=(2z\partial_z-1)p_N(z).
\]

The rank term cancels exactly, and r_N has degree N in energy. Since
`r_N(0)=-p_N(0)`, extrapolation of r_N and the analytic remainder give

\[
1\le101n^4 A_H^N\delta
 +5000n^4e^{395B}\left(\frac{A_H}{3/2}\right)^N.
\tag{2.6}
\]

No analyticity of sqrt(z) at zero is used.
Take N=ceil(1030B). The second term is below 1/4 for B>=10000 because

\[
1030\log\frac{3/2}{A_H}-395=2.0283746435\ldots>0.
\]

The actual normalization satisfies

\[
I_B^{(20000)}=2\int_1^{100}\zeta_B(2Bs^2,0)^2\frac{ds}{s}
\ge\frac{\delta^2}{50}
\ge\frac9{50\cdot404^2 n^8 A_H^{2N}}.
\]

The last lower bound is at least exp(-42B) throughout this domain: its main
cost is `2060 log(A_H) B=41.2013734... B`; the remaining logarithmic
factors are explicitly checked and extended by differentiation. Thus

\[
\boxed{I_B^{(20000)}\ge e^{-42B}.}
\tag{2.7}
\]

### 2.2 Direct numerator and the useful Hilbert normalization

The Hilbert numerator of psi_B has exact norm

\[
\|\psi_B\|_{\mathcal H}=(I_B^{(\Lambda)})^{-1/2}=:A_\psi.
\tag{2.8}
\]

A second truncation of degree ceil(1100B) controls the supremum on the
same real interval. Its remainder relative to sqrt(I) decays since
`1100 log(3/2)-395-21>0`. Using delta<=sqrt(50) sqrt(I) in (2.5) gives

\[
\sup_{[2B,20000B]}|\zeta_B|\le10000B\sqrt I\le e^B\sqrt I.
\]

Consequently

\[
\boxed{\sup|\zeta_B/I|\le e^B A_\psi\le e^{22B}.}
\tag{2.9}
\]

Also `||psi_B||TV<=sqrt(log 10000) A_psi<4A_psi`. For the original anchor,
round 4 already supplies I>=exp(-184B) and the same form `sup|zeta/I|<=e^B
I^{-1/2}`. We will write

\[
A_\psi\le e^{qB},\qquad
q=92\ \text{(original)},\qquad q=21\ \text{(wide)}.
\tag{2.10}
\]

## 3. The new Schur-complement estimate

Here either anchor is allowed. Both can be embedded in H_C with C=20000B;
zero extension does not change the original anchor. In this section symbols
for measures also denote their Hilbert numerators when a Hilbert norm or
pairing is used. All such numerators are well defined: psi is on a compact
positive scalar interval, and v is a Hilbert inverse of a Hilbert column.

Decompose H_C into the low band and its orthogonal complement. Let
`h_B=(mathcal R psi_B)_{<=B}`. Then

\[
v_B=P_B^{-1}h_B,\qquad \theta_B=(-v_B,\psi_B).
\]

Direct expansion of the quadratic form gives

\[
\boxed{
0\le\langle\theta_B,P_C\theta_B\rangle
=\langle\psi_B,P_A\psi_B\rangle
 -\langle h_B,P_B^{-1}h_B\rangle
\le\|P_C\|A_\psi^2.
}
\tag{3.1}
\]

Here P_A is the compression to the high band. This is the Schur-complement
identity: positivity is used in the full Hilbert space, not in a sampled
matrix. The expensive low inverse term is **subtracted**. Bounding ||v||
first and then treating psi and v separately loses this cancellation.

For every D>=C, extend theta by zero. The quadratic form is unchanged and
positive compression implies

\[
\|P_D\theta_B\|\le L_0(CD)^{3/2} A_\psi.
\tag{3.2}
\]

Thus the exterior output can be controlled without another e^{29B} factor.
An L2 estimate alone is not a pointwise estimate. The next step supplies the
missing pointwise argument explicitly.

### 3.1 From the energy bound to every exterior numerator value

Fix a physical output e>B, |j|<=e and use the interval `[e,e+1]` in its row.
Choose D=max(C,e+1). On that interval theta is its direct high seed psi;
there is no low v term. Therefore

\[
\|\mathcal R\theta_B\|_{L^2([e,e+1],d\omega_j)}
\le[1+L_0(CD)^{3/2}]A_\psi.
\]

Because `d omega_j>=dE/(e+1)` and `D<=C(e+2)`,

\[
\|\mathcal R\theta_B\|_{L^2([e,e+1],dE)}
\le[1+L_0C^3](e+2)^2A_\psi.
\tag{3.3}
\]

This includes an output spin edge; its reference-weight singularity is
integrable, and the inequality is in the safe direction.

We approximate the analytic function mathcal R theta on the parameter-2
ellipse over this same interval. Its real part lies between e-1/8 and
e+9/8, and its imaginary part has magnitude at most 3/8. Hence, for either
output chiral factor z+/-j,

\[
|\operatorname{Im}\sqrt{z\pm j}|^2\le5/16<1.
\]

The intact cosine bracket has growth at most `exp(4 pi sqrt(C))`. Its
prefactor is at most `51 sqrt((e+2)E)`. The continued central term is
bounded separately by the all-spin arithmetic estimate and the scalar
rank term is analytic here, since e-1/8>0. Consequently

\[
|\mathcal R_{jJ}(z,E)|
\le D_0(1+\log C)\sqrt{(e+2)E}\,e^{4\pi\sqrt C}.
\tag{3.4}
\]

Only for this approximation remainder we use a rough size estimate on the
seed. The real scalar-column estimate (1.4) and ||psi||TV<4A_psi give

\[
\|h_Bd\omega\|_c\le10^6B^3A_\psi\le e^B A_\psi,
\]
\[
\|v_B\|_c\le e^{30B}A_\psi,\quad
\|\theta_B\|_c\le e^{31B}A_\psi,\quad
\int\sqrt E\,d|\theta_B|\le e^{32B}A_\psi.
\tag{3.5}
\]

All absorptions hold at B>=10000. Also `D_0(1+log C)<=e^B` and
`4 pi sqrt(20000B)<=18B`. Thus a deliberately loose complex bound is

\[
\sup_{\mathcal E_2([e,e+1])}|\mathcal R\theta_B|
\le\sqrt{e+2}\,e^{60B}A_\psi.
\tag{3.6}
\]

Truncate at N=ceil(100B). Its supremum error on the interval is at most

\[
2\sqrt{e+2}\,e^{-(100\log2-60)B}A_\psi.
\]

For the resulting degree-N polynomial use `||p||infty <=(N+1)||p||L2`
on a unit interval. Combining this with (3.3), and including the remainder
in both norms, proves the concrete uniform bound

\[
\boxed{
|\mathcal R\theta_{B,j}(e)|
\le10^{26}B^4(e+2)^2 A_\psi,
\quad e>B,\quad |j|\le e.
}
\tag{3.7}
\]

For the polynomial coefficient one may use
`101 L_0 20000^3+102<10^26`. The remainder is less than one additional
`(e+2)^2 A_psi` throughout the domain, since `100 log2-60>9`.

The inverse loss in (3.5) appears only in a remainder that was made
exponentially negligible. The surviving estimate (3.7) has no e^{29B}
factor beyond the normalization A_psi. This distinction is essential.

The price is a polynomial `(e+2)^2`, rather than the previous sqrt(e).
It is not discarded in the following reference or moment estimates.

## 4. Complete repairs and the new reference bound

For an initial-cell residual with k vanishing xi moments set

\[
\epsilon=\|\nu\|_{\mathrm{TV}}\sqrt a\,\rho^{-k},\quad
\gamma_a=\pi(\rho-\rho^{-1})\sqrt{(U+1-b)/a}.
\]

The unchanged raw analytic moment estimate is
`|mathcal R nu_j(e)|<=128 epsilon sqrt(e) exp(gamma_a sqrt(ae))`.
Integration over the low band costs at most e^B; the inverse costs e^{29B}.
The usual correcting low seed u and its threshold t thus satisfy

\[
\|u\|_c,\ |t|\le\epsilon e^{30B+\gamma_a\sqrt{aB}}.
\tag{4.1}
\]

The complete four-term correction is raw - inverse + induced anchor +
direct anchor. The inverse term is at most
`epsilon sqrt(e) exp(32B+gamma_a sqrt(aB))`. For the induced anchor use
(3.7), not a total-variation bound on theta:

\[
|t\mathcal R\theta_{B,j}(e)|\le
\epsilon 10^{26}B^4(e+2)^2
 e^{(30+q)B+\gamma_a\sqrt{aB}}.
\tag{4.2}
\]

The direct term is at most `epsilon exp((31+q)B+gamma_a sqrt(aB))`,
supported on `[2B,Lambda B]` in the scalar row. It is included throughout.

Divide by H_a(e)=exp(h sqrt(ae)), h=44/5. The polynomial-weighted expression
`(e+2)^2 exp(-h sqrt(ae))` decreases above B when h sqrt(aB)>4, which holds
here. Moreover

\[
10^{26}B^4(B+2)^2\le\sqrt B e^B\quad(B\ge10000).
\]

Therefore the four relative bounds have the common forms

\[
\begin{array}{ll}
\text{raw:}&128\epsilon\sqrt B e^{(\gamma_a-h)\sqrt{aB}},\\
\text{inverse:}&\epsilon\sqrt B e^{32B+(\gamma_a-h)\sqrt{aB}},\\
\text{induced:}&\epsilon\sqrt B e^{CB+(\gamma_a-h)\sqrt{aB}},\\
\text{direct:}&\epsilon\sqrt{2B}e^{CB+\gamma_a\sqrt{aB}-h\sqrt{2aB}},
\end{array}
\tag{4.3}
\]

where

\[
\boxed{C=q+31=123\ \text{(original anchor)},\quad C=52\ \text{(wide anchor)}.}
\tag{4.4}
\]

The complete induced estimate has improved from 155; the inverse itself
has not been changed. The direct term starts at 2B and is strictly easier.

### 4.1 Arbitrary low-gap input, including its atoms

For w=T_B nu, `||w||c<=exp(29B)||nu||c`. Bound its induced output with the
real kernel, its threshold times (3.7), and the direct numerator (2.9).
Absorb `10^26 B^4<=exp(B)` and the sum of three terms by exp(B). The full
exterior obeys

\[
|r_B[\nu]_j(e)|\le(e+2)^2e^{(q+31)B}\|\nu\|_c.
\]

The low baseline source bound, including the cancelled theta atoms, is
`||nu_gap||c<=13400 a b^(5/2) exp(4 pi sqrt(ab))`. Its polynomial prefactor
costs at most exp(b). Consequently

\[
\boxed{
|q_j^{\mathrm{ref}}(e)-q_j^{\mathrm{vac}}(e)|
\le a(e+2)^2e^{4\pi\sqrt{ab}+C_{\rm ref}b},\quad
C_{\rm ref}=q+32=C+1.
}
\tag{4.5}
\]

Thus C_ref=124 or 53. This is a numerator bound, not an ordinary density.
Its extra polynomial energy factor is genuine and is carried below.

## 5. Reference, initial moments and source variations

Keep round 5's validated positive vacuum lower bound

\[
q^{(1)}\ge\frac{81}{31250}(e^2-j^2)e^{(177/20)\sqrt{ae}},
\quad H_a(e)=e^{(44/5)\sqrt{ae}}.
\tag{5.1}
\]

Set R0=12/5, R=63/20, T=R0 b, U=Rb, W=U+1, t=79/100,
and k=floor(sqrt(aU)). We retain the original cell intervals, degree,
integer-mass endpoint condition, and prescribed-count quadrature.

Fix a prospective envelope before selecting the final kappa:

- Original-anchor case: `0<kappa<=0.0000632`.
- Wide-anchor case: `0<kappa<=0.000308`.

In each case use its own C_ref. On both envelopes

\[
h\sqrt{R_0}-4\pi-C_{\rm ref}\sqrt{\bar\kappa}>1/20,
\qquad h-2\pi>5/2.
\tag{5.2}
\]

The reference half-budget follows from the finite tests

\[
\frac52\sqrt{aT}>\log(2048aT),\qquad
\frac1{20}\sqrt{ab}>\log(4a(T+2)^2).
\tag{5.3}
\]

The second logarithm is larger than the old sqrt(T) prefactor; it is not
silently reused from round 5. Both ratios decrease for e>=T. The direct
remote anchor is included, also when T lies inside its support.

### 5.1 Signed error through the initial cells

Since e>=b>=10000 in these cells, `(e+2)^2<=4e^2`. Using (1.4) gives

\[
\|q^{\rm ref}-q^{(1)}\|_{\mathrm{TV},\le W}
\le aW^3[1536e^{2\pi\sqrt{aW}}
              +12e^{4\pi\sqrt{ab}+C_{\rm ref}b}]
\le1548aW^3e^{7.66x},\quad x=\sqrt{aU}.
\tag{5.4}
\]

Both exponent comparisons are checked uniformly using b>=10000 and the
respective kappa envelope.

The unchanged action argument on the upper 21% of the xi-cell gives

\[
\int p\,d\mu_1\ge\frac\kappa{25n^3}e^{s_0x}S_+,\quad
s_0=10.537006861057835\ldots,
\]
\[
\sup_I p\le e^{\chi k}S_+,\quad
\chi=\log\frac{1+\sqrt{79/100}}{1-\sqrt{79/100}}
=2.832551748068648\ldots,
\quad n=k+1.
\tag{5.5}
\]

Here the minimum action is explicitly checked between spins b and T, and
the cell-length minimum is the smaller of sqrt(R)-1 and sqrt(R-R0).
The positive prefactor check is the same as round 5. No nodes are restricted
to the upper integration interval.

Set `m=s0-chi-7.66=0.044455112989187...>0`. The correct finite tests now are

\[
mx>\log(77400/\kappa)+\log a+3\log W+3\log(x+1),
\tag{5.6}
\]
\[
(s_0-\chi)x>\log(50/\kappa)+5\log(x+1).
\tag{5.7}
\]

They give positivity and beta_init>k+1/2. The extra W power in (5.4) has
been retained. Initial endpoint positivity and a mass increase greater
than one follow from (5.1), the reference invariant, and U>T; their finite
inequalities are separately checked.

### 5.2 Entire initial source variation

The vacuum plus retained theta contribution and the gap repair obey

\[
\sum_i\|\nu_i\|_{\rm TV}
\le2aW^3[3301e^{4\pi\sqrt{aW}}+
                  12e^{4\pi\sqrt{ab}+C_{\rm ref}b}].
\]

On both envelopes `4pi+C_ref sqrt(kapbar)<4pi sqrt(R)`. Hence

\[
\boxed{\sum_i\|\nu_i\|_{\rm TV}\le6626aW^3e^{4\pi\sqrt{aW}}.}
\tag{5.8}
\]

This bound already sums over rows; there is no additional spin factor.
The replaced measure is only the continuum. Counting retained theta atoms
in the upper bound is harmless overcounting, not a subtraction of them.

## 6. Fixed sufficient endpoints and finite examples

Take a common initial cutoff `B=u^2 a+4` and ellipse parameter rho>=2.
The worst cell length remains `d_xi<=sqrt(W-b)`. The complete raw analytic
bound is valid because the complex input modulus is less than one in units
of a on both envelopes; this is explicitly rechecked for the new rho values.

Define

\[
\delta=\sqrt{R\kappa},\quad
\gamma=\pi(\rho-\rho^{-1})\sqrt{(R-1)\kappa}.
\]

The induced-anchor rate following from (4.3) and (5.8) is

\[
\Phi=\delta(4\pi-\log\rho)+Cu^2+(\gamma-h)u
      =D\sqrt\kappa-M,
\tag{6.1}
\]
\[
D=\sqrt R(4\pi-\log\rho)+\pi(\rho-\rho^{-1})u\sqrt{R-1},
\quad M=hu-Cu^2.
\tag{6.2}
\]

The other three rates are smaller: the raw and inverse coefficients are
0 and 32<C; the direct coefficient equals C but its h is h sqrt(2).
For fixed positive M,D the exact endpoint of this sufficient rate is

\[
\boxed{\kappa_6=(M/D)^2.}
\tag{6.3}
\]

The chosen rational constants are:

| Case | u | rho | C | C_ref | Envelope |
|---|---:|---:|---:|---:|---:|
| Original anchor | 17/500 | 56/5 | 123 | 124 | 0.0000632 |
| Wide anchor | 813/10000 | 113/25 | 52 | 53 | 0.000308 |

Both cutoffs exceed all initial endpoints uniformly on their envelopes.
The original-anchor case preserves the original anchor definition, but
not round 5's chosen cutoff coefficient or the former individual spectrum.

Exact rational signs enclose the endpoints by

\[
0.00006316731374852609910892<\kappa_{6,\rm original}
<0.00006316731374852609910894,
\]
\[
\boxed{
0.00030643453122971408994322<\kappa_{6,\rm wide}
<0.00030643453122971408994324.
}
\tag{6.4}
\]

They are not floating root-finder certificates. The function D sqrt(kappa)-M
is strictly increasing. The endpoints themselves are not included and are
not asserted to be globally optimal choices of u, rho, R or the anchor.

### 6.1 Full finite remainder

Put

\[
P=\log(6626aW^3\sqrt{aB}),\qquad q_\rho=\pi(\rho-\rho^{-1}).
\]

For raw, inverse, induced and direct terms take
`c_i=(0,32,C,C)`, `h_i=(h,h,h,h sqrt(2))`,
`ell_i=(log128,0,0,log(2)/2)`. Let

\[
\Phi_i=\delta(4\pi-\log\rho)+c_i u^2+(\gamma-h_i)u.
\]

Concavity, `k>=a delta-1`, and `gamma_a<h_i` yield the full bound

\[
\boxed{
\log\mathcal E_i\le a\Phi_i+4c_i+\frac{2\pi}{\delta}+\log\rho
 +\frac{q_\rho u}{2\sqrt{(R-1)\kappa}}+P+\ell_i.
}
\tag{6.5}
\]

It retains the shifts W=U+1 and B=u^2 a+4, the exact degree floor, all
source variation, and the direct anchor's actual support. The induced
term's polynomial output factor was explicitly absorbed only after taking
its exterior maximum; it has not disappeared without a bound.

At `a0=10^10`, `K0=3100000000`, the finite examples are

| Quantity | Original anchor | Wide anchor |
|---|---:|---:|
| kappa | 63/1000000 | 153/500000 |
| b0 | 630000 | 3060000 |
| T | 1512000 | 7344000 |
| U | 1984500 | 9639000 |
| B_initial | 11560004 | 66096904 |
| k_initial | 140872282 | 310467389 |
| Initial direct-anchor upper support | 34680012 | 1321938080000 |
| Total initial relative error | < exp(-2000000) | < exp(-2600000) |

The wide anchor extends very far in energy. This is a deliberate analytic
variant, not a practical algorithmic speedup. Its numerical node and moment
costs are not assessed by these parameter certificates.

All four bounds (6.5) are below minus the displayed error exponent minus 2,
so summing four terms preserves the displayed total error. The program also
checks the more direct finite expression without the concavity remainder.

## 7. The complete infinite tail for the changed operator

The stronger vacuum lower bound and H from round 5 are unchanged. Its
all-energy signed-tail argument remains valid once the new reference and
initial budgets are established. In particular the two tests at T are

\[
\frac1{40}\sqrt{aT}>\log60000000+6\log(3000002(a+T)),
\]
\[
\frac{177}{20}\sqrt{aT}>\log640000000+\log(T+1)
 +11\log(3000002(a+T)).
\tag{7.1}
\]

Their derivative arguments apply for every L>=T, including new spin rows.

The old completion bound cannot simply be asserted for a different anchor.
Here is the new one. For a short cell the raw bound has
`epsilon=||nu||TV sqrt(B) 2^{-k}` and growth `exp(5 sqrt(e))`. Repeat
Section 4 with gamma_a sqrt(a)=5. All exterior maxima and polynomial
absorptions remain valid. Since h sqrt(a)>5, the four relative terms are
bounded in sum by

\[
132\|\nu\|_{\rm TV}B\,2^{-k}e^{CB}
\le\|\nu\|_{\rm TV}B\,2^{-k}e^{(C+1)B}.
\tag{7.2}
\]

This includes the new anchor's entire direct support. For S=a+L, the
invariant gives `||nu||TV<=exp(14S)` as before, and the unchanged tail cutoff
obeys B<=2S. Hence

\[
\mathrm{relative\ tail\ error}\le
 e^{[2(C+1)+15]S}2^{-k}.
\tag{7.3}
\]

The bracket is 263 in the original-anchor case and 121 in the wide-anchor
case. The retained `K_*=1500000`, with log2>1/2, therefore easily ensures
`relative error < (1/64)(2+L)^{-4}`. The old shell count sums this to at
most 9/128<1/8. The invariant closes with

\[
\tfrac12+\tfrac18+\tfrac9{128}<1.
\]

Endpoint positivity, prescribed-count reserve, and the least-front schedule
are unchanged in form. A later cutoff need only protect previously inserted
endpoints, not the upper support of an earlier anchor's continuous tail.
New anchor support endpoints need not be ordered and no atoms occur there.
Thus local stabilization, positive integer multiplicities, and full modular
completion continue to hold conditionally on the named construction lemmas.

The polynomial `(e+2)^2` is harmless in every positive-temperature norm.
The final common majorant still grows only exponentially in sqrt(e), and
the entire corrections, including direct anchors, have a summable relative
budget. Full thermal convergence is not inferred from separate incomplete
Poincare terms. The retained theta atoms give the same gap squeeze

\[
a+b\le\Delta_1\le a+b+\sqrt{2b}+\tfrac12,
\qquad \Delta_1/c\longrightarrow(1+\kappa)/12.
\]

### 7.1 All larger a, not just the finite examples

At fixed kappa, u, rho and auxiliary constants, replacing a by r a, r>=1,
scales the positive linear coefficients by r. The logarithmic losses in
the two reference, two initial-moment, and two tail tests grow by at most
`2,3,7,5,6,12` times log(r), respectively. The logarithmic prefactor in
(6.5) grows by at most 5 log(r), not the old 4 log(r), because the source
bound now has W^3. Every positive linear coefficient is checked to exceed
its corresponding logarithmic growth coefficient at a0. All large-band,
complex-modulus, endpoint, and support domains persist.

For each fixed smaller kappa in an open endpoint range the same conditions
hold for sufficiently large a. This last existence claim is distinct from
the explicit K0 for each displayed numerical tuple.

## 8. Reproduction, source ledger, and limitations

Run from this directory, using Python's standard library:

```sh
python verify_round6.py --verify --replay-prior
python verify_round6.py --precision 256 --output verification_256.json --verify
```

Without --verify the selected certificate is regenerated. Arithmetic uses
exact Fraction intervals; square roots use integer square roots, logarithms
use reduced atanh series with a positive remainder, and pi uses Machin's
identity with alternating-series bounds. Decimal displays do not decide a
comparison. The included preceding files are preserved byte-for-byte.

The current run passes 197 numerical comparisons. A higher-precision run
passes them again. The prior 146-check round-5 and its 121-check round-4
arithmetic certificates have been replayed. These counts are not counts of
independently proved analytic theorems.

Repository inputs reread through GitHub in this round:

- `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md`, blob `545c5c5ba49aa144f0eb9aaffffaace2f7556026`: actual threshold row, anchor, support, and exact identities.
- `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md`, blob `a97d926fa304eea10732d4c815cfd02d9cd8b92a`: GI3--GI8, real kernel, weights, and full operator norm.

The full round-5 analysis and embedded round-4 analysis were read, including
their qualifications. The source version identifiers are provenance, not a
formal verification of the claims in those sources.

External cross-checks of elementary ingredients:

- Nick Higham, "What Is the Schur Complement of a Matrix?", 1 June 2023,
  https://nhigham.com/2023/06/01/what-is-the-schur-complement-of-a-matrix/ .
  Only the block quadratic-form identity is needed here; Section 3 proves
  its bounded-Hilbert-operator application directly.
- NIST DLMF, Section 18.5, https://dlmf.nist.gov/18.5 . The Chebyshev explicit
  representation, together with Cauchy's estimate, gives the approximation
  formulas. The Legendre and derivative inequalities are recorded and
  derived in the included round-4 input.

The essential new analytical point is that a completed anchor has a small
positive quadratic form even when its low cancelling seed has a large norm.
The local analytic approximation is necessary to turn that into a pointwise
statement. Neither implication is replaced by a numerical experiment.

The new endpoints optimize neither the anchor interval nor all propagation,
cutoff, degree and spin-dependent estimates. A failed sufficient inequality
above them does not prove the actual construction impossible there. No new
spectral levels, exact cell moments, numerical inverse, or effective all-m
query has been computed or asserted.
