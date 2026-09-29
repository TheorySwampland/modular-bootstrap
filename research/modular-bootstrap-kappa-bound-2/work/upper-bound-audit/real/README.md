# Mixed real-piece certificate

The previously unaudited round-20 real inequality is independently certified on its full continuous domain, including every strength in the independent six-dimensional coefficient box:

\[
P_u(z)=1-72\sum_{\ell=1}^6u_\ell-12(1-z)(1-2z)\sum_{\ell=1}^6u_\ell\frac{H_\ell'(s)}{H_\ell(s)}>\frac{3141}{10000},
\quad s=z(1-z),\quad 0\le z\le1.
\]

Here the prime is differentiation with respect to \(s\), and

\[
H_\ell(s)=\left[(1-s)^3-\frac{J_\ell s^2}{256}\right]^2+\frac{B_\ell^2s^4}{65536}.
\]

The six triples \((J_\ell,B_\ell,w_\ell)\) are

| \(\ell\) | \(J_\ell\) | \(B_\ell\) | \(w_\ell\) |
|---|---|---|---|
| 1 | 21000 | 6000 | 11692 |
| 2 | 21000 | 16000 | 231413 |
| 3 | 23000 | 2500 | 121173 |
| 4 | 23000 | 6000 | 46115 |
| 5 | 23000 | 10000 | 197463 |
| 6 | 25000 | 2500 | 57864 |

The coefficient box is \(u_\ell\in[0.999n_\ell,1.001n_\ell]\) independently, with \(n_\ell=w_\ell/10^9\). These inputs match [round 20, Section 4](../source/round-20.md) and [round 21, Section 2](../source/round-21.md).

## Proof

Define the integer polynomial

\[
h_\ell(s)=65536H_\ell(s)=[256(1-s)^3-J_\ell s^2]^2+B_\ell^2s^4.
\]

For \(0<s\le1/4\), its second term is strictly positive; at \(s=0\), its value is \(65536\). Therefore \(h_\ell(s)>0\) throughout the required interval. Put

\[
D(z)=\prod_\ell h_\ell(s(z)),
\qquad
T_\ell(z)=-72D(z)-12(1-z)(1-2z)h_\ell'(s(z))\prod_{k\ne\ell}h_k(s(z)).
\]

These are integer polynomials of degree at most 72, and \(D(z)>0\) on \([0,1]\). Write \(u_\ell=(1000+\varepsilon_\ell)w_\ell/10^{12}\), where the six \(\varepsilon_\ell\in[-1,1]\) are independent. The exact denominator-cleared identity is

\[
10^{12}D(z)\left(P_u(z)-\frac{3141}{10000}\right)
=C(z)+\sum_\ell\varepsilon_\ell w_\ell T_\ell(z),
\qquad
C(z)=685900000000D(z)+1000\sum_\ell w_\ell T_\ell(z).
\]

On each closed interval \(I=[a,b]\), express all seven polynomials \(D,w_1T_1,\ldots,w_6T_6\) in the common degree-72 Bernstein basis. If their coefficients are \(d_i,t_{\ell i}\), define

\[
r_i=685900000000d_i+1000\sum_\ell t_{\ell i}-\sum_\ell|t_{\ell i}|.
\]

Every basis function is nonnegative and their sum is one. Thus \(r_i>0\) for all \(0\le i\le72\) proves positivity of the numerator for every point of \(I\) and every independent choice of strengths. This is a sufficient coefficientwise bound for the whole parameter box; it does not discretize that box or the real interval.

The script [certify_mixed_real.py](certify_mixed_real.py) constructs the integer power coefficients directly. For a polynomial \(p(z)=\sum a_kz^k\), its degree-72 Bernstein coefficients on \([0,1]\) are

\[
b_i=\sum_{k\le i}a_k\frac{\binom{i}{k}}{\binom{72}{k}}.
\]

The script multiplies all coefficient vectors by the same positive integer \(\operatorname{lcm}_{0\le k\le72}\binom{72}{k}\), then uses exact integer de Casteljau subdivision at dyadic midpoints. Each child is multiplied by the common positive factor \(2^{72}\), so every sign decision remains exact. The output includes the source hash, every certified interval and its positive rational margin.

## Executed certificate

The command, run from the repository root, is

```sh
uv run --no-project research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/real/certify_mixed_real.py
```

It completed with exit code 0 and `status: PASS`. It visited 17 cells and certified these nine leaves, whose endpoints exactly partition the closed interval \([0,1]\):

\[
0,\quad \frac1{16},\quad \frac3{32},\quad \frac18,\quad \frac14,\quad \frac12,\quad \frac34,\quad \frac78,\quad \frac{15}{16},\quad 1.
\]

All 73 coefficients passed on every cell. The largest subdivision depth was 5. On each leaf, the exact rational bound

\[
P_u(z)-\frac{3141}{10000}
\ge\frac{\min_i r_i}{10^{12}\max_i d_i}>0
\]

uses the same common coefficient scaling in numerator and denominator. The minimum of these nine lower bounds is greater than \(0.000000000247011391722979\). The exact rational value and all cellwise values are saved in [certify_mixed_real.json](certify_mixed_real.json). This margin is deliberately conservative and is not a claim to locate the actual minimum of \(P_u\).

## Independent verification

A separate agent wrote [verify_mixed_real.py](verify_mixed_real.py), which imports no producer code and uses no de Casteljau subdivision. It builds each \(h_\ell\) directly as the sum of two squares, expands \(s^k=z^k(1-z)^k\) by the binomial theorem, substitutes \(z=(k+t)/2^d\) separately on each reported cell, and converts those local power coefficients directly to rational Bernstein coefficients. For every coefficient, it minimizes each linear strength contribution over the corresponding independent interval endpoints.

```sh
uv run --no-project research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/real/verify_mixed_real.py
```

The independent command completed with exit code 0 and `status: PASS`; [verify_mixed_real.json](verify_mixed_real.json) records verification of all 657 positive coefficient bounds, exact agreement with every one of the nine producer margins, and exact verification of the closed interval cover. It also verifies the scaling and rounding arithmetic below. Auxiliary rational point checks compare the polynomial formula with the directly evaluated logarithmic derivative; the continuous certificate itself comes from the full Bernstein proof.

The reviewer also gives an elementary bound for the auxiliary shape size. On \(0\le s\le1/4\), one has \(27/64\le(1-s)^3\le1\), \(J_\ell s^2/256\le25000/4096\), and \(B_\ell s^2/256\le16000/4096\), hence

\[
0<H_\ell(s)\le\frac{23272^2+16000^2}{4096^2}
=\frac{12462281}{262144}<48<128.
\]

## Scaling consequence

For \(\nu_\ell=Lu_\ell\), the exact identity is

\[
P_{Lu}=1+L(P_u-1).
\]

Consequently, for every \(1\le L\le107/100\),

\[
P_{Lu}>1-\frac{6859}{10000}L
\ge\frac{266087}{1000000}
>\frac14.
\]

The last rational margin is \(16087/1000000\). For round-21 rounding boxes \(\nu_\ell\in[Ln_\ell,Ln_\ell+10^{-24}]\), division by the fixed \(L\) puts \(u_\ell\) strictly inside the allowed independent box, since \(10^{-24}/L\le10^{-24}<0.001\min_\ell n_\ell=1.1692\times10^{-8}\).

This closes the mixed real-derivative gap in the independent audit. It does not by itself establish the complex contour estimate, kernel asymptotic, spectral swapping, or complete reported gap theorem.
