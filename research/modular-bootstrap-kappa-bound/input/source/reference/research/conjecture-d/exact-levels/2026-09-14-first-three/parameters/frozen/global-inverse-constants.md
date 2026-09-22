# Explicit global Hilbert and ordinary-measure inverse constants

Date: 2026-09-13. Status: **proved uniform estimates**, subject to the
analytical canonical-kernel and positive-compression inputs identified below.
No central coefficient point evaluator is assumed or supplied here. This is
an estimate on the full function space, not a finite matrix certificate.

For every real `B>=2`, the following integers are valid:

\[
 C_H=51000,\qquad C_M=51100.
\tag{GI1}
\]

They give

\[
 P_B\succeq e^{-C_HB}I,\qquad
 \|P_B^{-1}\|_{\mathcal H_B\to\mathcal H_B}\le e^{C_HB},
\quad
 \|(\mathcal P_B^{\mathcal M})^{-1}\|_{\mathrm{TV}\to\mathrm{TV}},
 \ \|(\mathcal P_B^{\mathcal M})^{-1}\|_{c\to c}
 \le e^{C_MB}.
\tag{GI2}
\]

Here all notation is exactly the imported review's notation. In particular
`d omega_0=de/e`, `d omega_j=de/sqrt(e^2-j^2)` for nonzero spin,
`g_j(e)=1_(j=0)sqrt(e)`, and `R=Q+12 g tensor g`. The ordinary measure band
has **closed** upper endpoint, and contains possible atoms at `E=|J|=B`.
The Hilbert intervals have `|j|<B`. The scalar zero-energy atom is excluded
and remains a separate threshold variable. The threshold weights are
`|c_0|=1`, `|c_J|=2d(|J|)` otherwise. Reduced modular constants and theta
atoms do not become ordinary continuous densities in this argument.

## 1. Dependencies and exact numerical inputs

The canonical continuation, symmetry and positive compression of `P_B` on
every finite band are the analytical inputs in
`../../../conjectures/conjecture-d-review.tex`, especially “The energy-space
Gram identity” and “A controlled inverse, including atomic measures.”
The only continuation-specific new numerical input is the all-spin estimate
proved in `central-route-b.md`, independently reviewed in
`central-b-independent-review.md`:

\[
 |Z_{j,J}(1/2)|\le C_Z\sqrt{|jJ|}\sigma_{-1}(\gcd(|j|,|J|)),
 \qquad C_Z=172947960.
\tag{GI3}
\]

The physically real higher-kernel estimate is `51 sqrt(eE)` and the scalar
refinement is `130 eE`, as proved in `kernel-effectivity.md`. We retain the
intact cosine bracket when continuing in energy. These inputs include both
signs of nonzero spins. Define

\[
 D=2C_Z+63=345895983,\qquad L=2000000000.
\tag{GI4}
\]

The certificate script records source hashes and checks every numerical
absorption below using integers and rational arithmetic. Its finite checks
do not replace the analytical positive-compression theorem or the proof of
(GI3).

## 2. Real kernel, endpoint weights, and operator norm

If `E<=B` and both energies are physical, (GI3) and
`sigma_(-1)(n)<=1+log(n)` give

\[
 |R_{jJ}(e,E)|\le D(1+\log B)\sqrt{eE}
 \le DB\sqrt{eE}\qquad(B\ge2).
\tag{GI5}
\]

This includes the rank term. The bound is uniform at every nonzero-spin
input edge; the scalar `sqrt(E)` vanishing is retained. Set

\[
 S_1(B)=\sum_{|j|<B}\int_{|j|}^B e\,d\omega_j(e).
\]

The scalar integral equals `B`; each other integral equals
`sqrt(B^2-j^2)<=B`, and there are at most `2B` other rows. Consequently

\[
 S_1(B)\le3B^2,\qquad
 S_2(B):=\sum_j\int e^2d\omega_j\le3B^3.
\tag{GI6}
\]

Thus `R_B` is Hilbert–Schmidt and

\[
 \|R_B\|\le3DB^3,\qquad
 \|P_B\|\le(3D+1)B^3<LB^3.
\tag{GI7}
\]

For later ordinary-measure estimates put
`W(B)=sum_j int sqrt(e) d omega_j`. The scalar contribution is `2sqrt(B)`.
Cauchy–Schwarz in each other row gives at most
`sqrt(B log(2B))`, since its unweighted mass is
`arcosh(B/|j|)<=log(2B)`. Hence

\[
 W(B)\le3B^{3/2}\sqrt{\log(2B)}\le3B^2.
\tag{GI8}
\]

The first inequality uses `2<=B sqrt(log(2B))`; the second uses
`log(2B)<=B`. Both hold for `B>=2`. No estimate replaces scalar `de/e`
with a finite measure.

## 3. The entire disk estimate, with radius 1000

Fix `||f||_(H_B)=1`. For every old spin `|j|<B` define the entire function

\[
 F_j(z)=\sum_J\int Q_{jJ}(Bz^2,E)f_J(E)d\omega_J(E)
       +12\mathbf1_{j=0}\sqrt B\,z\,m_g(f),
\quad H_j=F_j\ (j\ne0),\quad H_0=F_0/z.
\tag{GI9}
\]

The scalar quotient has its removable value at zero. Indeed the central
term is zero in that row and the cosine expansion of `Q_(0J)(Bz^2,E)`
starts at `z^2`. Integrating the normal majorant below establishes
holomorphy for Hilbert input by Cauchy–Schwarz, including the scalar edge.

To avoid overloading the cutoff letter, write
`A_+=(E+J)(Bz^2+j)` and `A_-=(E-J)(Bz^2-j)`. Physical input implies

\[
 |A_+|+|A_-|\le2BE(|z|^2+1).
\]

Using `pi<22/7` and `pi^2<10`, the absolute Taylor majorant from
`kernel-effectivity.md`, (K9), is bounded by

\[
 |Q^{\ge1}_{jJ}(Bz^2,E)|
 \le4\sum_{m\ge1}\frac{T^m}{(2m)!}
 \le2T e^{\sqrt T},\qquad
 T=16\pi^2BE(|z|^2+1).
\tag{GI10}
\]

The inequality follows from `cosh(t)-1<=t^2 exp(t)/2`; it also follows
termwise by two integrations of `cosh(t)<=exp(t)`. On the **closed** disk
`|z|<=1000`,

\[
 T\le160000160BE,\qquad \sqrt T\le12650B,
\tag{GI11}
\]

because `E<=B` and `12650^2>160000160`. The finite signed Selberg formula
also gives the weaker version of (GI3),
`|Z_(j,J)|<=C_Z zeta(2)|jJ|<2C_Z BE`, so

\[
 |Q_{jJ}(Bz^2,E)|
 \le(320000320+4C_Z)BEe^{12650B}
 <1100000000BEe^{12650B}.
\tag{GI12}
\]

The central term has been bounded through (GI3), never by a denominator
truncation. By (GI6),
`sum_J int E|f_J|d omega_J<=sqrt(3)B^(3/2)`, and
`|m_g(f)|<=sqrt(B)`. Thus each nonzero `H_j` is bounded by
`1100000000 sqrt(3) B^(5/2) exp(12650B)`. On the scalar circle `|z|=1000`,
division of `F_0` by `z` reduces the kernel bound by 1000 and leaves the
rank contribution at most `12B`; the maximum modulus principle gives the
same bound throughout the disk. In particular all rows satisfy

\[
 \sup_{|z|\le1000}|H_j(z)|
 \le3000000000B^3e^{12650B}\le e^{12700B}=:M_B.
\tag{GI13}
\]

For the final absorption, `3000000000<e^24`, `24<=12B`, and
`log B<=B/2` give exponent at most `12663.5B`. This ample margin also
covers the scalar rank term. The proof uses the full analytic function,
with no omitted finite-dimensional complement or Taylor remainder.

## 4. Propagation and a uniform coercivity bound

Put `q=<f,P_B f>` and extend `f` by zero to the band `3B`. Positive
compression on that larger band and (GI7) imply

\[
 \|P_{3B}f\|^2\le27LB^3q.
\]

On `2B<e<3B` in every old row, the numerator is
`F_j(sqrt(e/B))`. With `I=[sqrt(2),sqrt(3)]`, the substitution `e=Bx^2`
has `d omega_j>=2 dx/sqrt(3)`. The scalar quotient divides by `x>=sqrt(2)`.
Therefore, setting `delta_j=||H_j||_(L2(I))`,

\[
 \sum_{|j|<B}\delta_j^2\le27LB^3q
 =54000000000B^3q.
\tag{GI14}
\]

Apply the imported propagation lemma with its explicit constant 14:

\[
 \sup_{0\le x\le1}|H_j(x)|\le14M_B^{2/3}\delta_j^{1/3}.
\]

For nonzero spin the low interval has measure at most `log(2B)`. In the
scalar row its exact weighted norm is
`2 int_0^1 x |H_0(x)|^2 dx`, bounded by the supremum squared. There are
at most `3B` rows, and `1<log(2B)<=B`. Using (GI14) even separately in
each row gives

\[
 \begin{split}
 \|R_Bf\|
 &\le14\sqrt3(54000000000)^{1/6}
 B\sqrt{\log(2B)} e^{(25400/3)B}q^{1/6}\\
 &\le2000 B^{3/2} e^{(25400/3)B}q^{1/6}
 \le e^{8472B}q^{1/6}.
 \end{split}
\tag{GI15}
\]

The coefficient comparison is certified by taking sixth powers. To absorb
the polynomial, use `2000<e^8`, `8<=4B`, `log B<=B/2`, and
`25400/3+5<8472`. Independently (GI7) gives

\[
 \|P_Bf\|\le\sqrt L B^{3/2}\sqrt q
 \le50000B^{3/2}\sqrt q\le e^{7B}\sqrt q,
\tag{GI16}
\]

using `50000<e^11`. If `q<=1`, then

\[
 1\le\|P_Bf\|+\|R_Bf\|
 \le2e^{8472B}q^{1/6}\le e^{8473B}q^{1/6}.
\]

Consequently `q>=exp(-50838B)>=exp(-51000B)`. If `q>1` the desired
inequality is immediate. This proves the Hilbert part of (GI2), including
invertibility: a bounded self-adjoint operator bounded below by a positive
multiple of the identity is onto as well as injective. Positivity on the
larger band is the substantive analytical input to this step.

## 5. Transfer to all ordinary finite measures

The following polynomial constants hold on the closed measure band:

\[
 \begin{aligned}
 \|R\nu\|_{\mathcal H_B}&\le2DB^3\|\nu\|_{\mathrm{TV}},\\
 \|(R\nu)d\omega\|_{\mathrm{TV}}&\le3DB^4\|\nu\|_{\mathrm{TV}},\\
 \|(R_Bf)d\omega\|_{\mathrm{TV}}&\le6DB^4\|f\|_{\mathcal H_B}.
 \end{aligned}
\tag{GI17}
\]

Indeed use (GI5), `int sqrt(E)d|nu|<=sqrt(B)||nu||`, (GI6), and (GI8).
Before rounding up powers the first estimate is
`sqrt(3) D B^(5/2)`, the second `3D B^(7/2)`, and the third
`3sqrt(3)D B^4`. These arguments evaluate the kernel at endpoint atoms
directly. They do not assign Hilbert intervals to the `|J|=B` channels.

Let `u=P_B^(-1)(R nu)`. Its identity `u=R nu-R_B u` and (GI17) prove that
`u d omega` is an ordinary finite measure, with

\[
 \|u d\omega\|_{\mathrm{TV}}
 \le[3DB^4+12D^2B^7e^{51000B}]\|\nu\|_{\mathrm{TV}}.
\tag{GI18}
\]

Substitution yields the two-sided inverse

\[
 (\mathcal P_B^{\mathcal M})^{-1}\nu=\nu-u d\omega.
\tag{GI19}
\]

For uniqueness, a homogeneous solution `nu=-(R nu)d omega` has a Hilbert
numerator by (GI17); Hilbert invertibility makes it zero. The entire
singular part of `nu` survives (GI19), including edge and upper-endpoint
atoms. In particular this inverse does not discard low theta atoms; it
preserves their signed singular coefficient during a cancellation solve.

Since `B>=2` and `D>=1`,

\[
 1+3DB^4+12D^2B^7e^{51000B}
 \le16D^2B^7e^{51000B}
 \le e^{51026B}.
\tag{GI20}
\]

Here `16D^2<e^44`, `44<=22B`, and `7 log B<=3.5B` suffice. Finally,

\[
 \|\nu\|_{\mathrm{TV}}\le\|\nu\|_c
 \le4\sqrt B\|\nu\|_{\mathrm{TV}},\qquad
 4\sqrt B\le e^B\quad(B\ge2).
\]

The weighted inverse is therefore at most `exp(51027B)`, and the single
choice `C_M=51100` proves both measure assertions of (GI2).

## 6. What this closes and what it does not

This supplies explicit uniform constants for the imported inverse theorem,
with all endpoint factors, the full radius-1000 disk, and finite-measure
transfer. It requires no selection of computed central values. It does not
instantiate a numerical inverse or compute any anchor normalization;
certified point values are still needed to run those algorithms. The
anchor's separate uniform estimate, exterior bounds, and finite-`a`
parameter inequalities must use these constants in the specified order.

Reproduce the arithmetic certificate with:

```sh
python3 notes/research/conjecture-d/construction/src/inverse_global_certificate.py
```

The output is `certificates/inverse-global.json`. It labels imported
analytical dependencies explicitly and contains no purported spectrum.
