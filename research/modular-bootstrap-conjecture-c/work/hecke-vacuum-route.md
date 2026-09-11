# Signed Hecke construction and the vacuum row

Date: 12 September 2026. This note tests a way to scale a seed spectrum to large central charge while using signed combinations to cancel the extra chiral states of products. The test fails for every finite homogeneous polynomial of ordinary scalar Hecke transforms of a seed with the isolated Virasoro vacuum. The obstruction holds for arbitrary complex coefficients and every integer covering degree \(N\geq2\).

The proof concerns an exact vacuum row. It does not assume Virasoro-primary positivity of individual Hecke ingredients or a finite-dimensional modular representation of the seed. It does not exclude other modular constructions, singular infinite sums whose vacuum projection does not commute with the sum, or a change of central charge through cancellation of higher vacuum poles. Conjecture C remains unresolved.

## Vacuum character and cycle product

Write

\[
\mathcal E(q)=\prod_{n\geq1}(1-q^n)^{-1},
\qquad
D(q)=(1-q)\mathcal E(q)
=\prod_{n\geq2}(1-q^n)^{-1}.
\tag{1}
\]

For \(c>1\), the exact vacuum character in the authoritative spectrum class is

\[
\chi_{0}^{(c)}(\tau)=q^{-c/24}D(q).
\tag{2}
\]

Let \(\mathbf m=(m_1,m_2,\ldots)\) be a finite sequence of nonnegative integers. Its cycle product, length and total covering degree are

\[
P_{\mathbf m}(q)=\prod_{k\geq1}D(q^k)^{m_k},
\qquad
\ell_{\mathbf m}=\sum_km_k,\qquad
N_{\mathbf m}=\sum_k k m_k.
\tag{3}
\]

The empty product is one.

**Row theorem.** The function \(D(q)\) is not a finite complex linear combination of cycle products other than the single product \(D(q)\) itself. In particular, for every fixed \(N\geq2\),

\[
D\notin\mathcal V_N
:=
\operatorname{span}_{\mathbb C}
\{P_{\mathbf m}:N_{\mathbf m}=N\}.
\tag{4}
\]

Both analytic identities on \(|q|<1\) and identities of formal power series are excluded. No independence assertion about all the other cycle products is needed.

## Exact cusp expansion

Put \(q=e^{-t}\), \(t>0\), and \(A=\pi^2/6\). The Dedekind transformation gives the exact identity

\[
\mathcal E(e^{-kt})
=\sqrt{\frac{kt}{2\pi}}\,
\exp\!\left(\frac{A}{kt}-\frac{kt}{24}\right)
\mathcal E\!\left(e^{-4\pi^2/(kt)}\right).
\tag{5}
\]

The sign of the term \(-kt/24\) follows from
\(\eta(ikt/(2\pi))=e^{-kt/24}/\mathcal E(e^{-kt})\) and
\(\eta(ikt/(2\pi))=\sqrt{2\pi/(kt)}\,\eta(2\pi i/(kt))\).

Consider any finite collection of cycle products. Choose \(L\) divisible by every occurring \(k\), and take \(L\geq1\). Define

\[
z=e^{-4\pi^2/(Lt)}=e^{-24A/(Lt)},
\qquad
s_{\mathbf m}=\sum_k\frac{m_k}{k},
\]

\[
\begin{aligned}
f_{\mathbf m}(t)
&=(2\pi)^{-\ell_{\mathbf m}/2}
\prod_k k^{m_k/2}\,
t^{\ell_{\mathbf m}/2}
e^{-N_{\mathbf m}t/24}
\prod_k(1-e^{-kt})^{m_k},\\
\Phi_{\mathbf m}(z)
&=\prod_k\mathcal E(z^{L/k})^{m_k}.
\end{aligned}
\tag{6}
\]

Multiplying (5) gives

\[
P_{\mathbf m}(e^{-t})
=e^{A s_{\mathbf m}/t}
f_{\mathbf m}(t)\Phi_{\mathbf m}(z).
\tag{7}
\]

Every \(\Phi_{\mathbf m}\) is analytic on \(|z|<1\), with a convergent power series

\[
\Phi_{\mathbf m}(z)=\sum_{j\geq0}a_{\mathbf m,j}z^j.
\tag{8}
\]

The coefficients in (8) are nonnegative integers, although their sign is not used in the separation argument. The function \(f_{\mathbf m}(x^2)\) is analytic near \(x=0\), and for a nonempty product

\[
f_{\mathbf m}(t)=O(t^{3\ell_{\mathbf m}/2}).
\tag{9}
\]

The factor \(t^{\ell_{\mathbf m}/2}\) comes from the oscillator determinant; each missing level-one vacuum descendant supplies another factor of \(t\).

## Finite separation of exponential rates

Suppose, for contradiction, that \(D=\sum_{\mathbf m}c_{\mathbf m}P_{\mathbf m}\), with finitely many products and none equal to \(D\). Each term in (7)–(8) has exponential rate

\[
r_{\mathbf m,j}=s_{\mathbf m}-\frac{24j}{L}.
\tag{10}
\]

These rates lie in \(L^{-1}\mathbb Z\). Keep exactly the finitely many terms with \(r_{\mathbf m,j}\geq1\). If \(s_{\mathbf m}<1\), keep none. Analytic Taylor remainder bounds in (8) imply that every omitted contribution is

\[
O\!\left(e^{A(1-1/L)/t}\right),
\tag{11}
\]

because all its remaining rates are at most \(1-1/L\), and the finitely many prefactors in (6) are bounded near zero. This is an estimate for a convergent expansion, rather than a formal asymptotic series.

The target has the exact expression

\[
D(e^{-t})
=e^{A/t}b(t)\mathcal E(z^L),
\qquad
b(t)=\frac{t^{1/2}}{\sqrt{2\pi}}
(1-e^{-t})e^{-t/24}.
\tag{12}
\]

Here \(\mathcal E(z^L)=1+O(e^{-24A/t})\), so its omitted part also obeys (11). Grouping equal retained rates yields

\[
\sum_{r\geq1}C_r(t)e^{Ar/t}
-b(t)e^{A/t}
=O\!\left(e^{A(1-1/L)/t}\right),
\tag{13}
\]

where

\[
C_r(t)=
\sum_{r_{\mathbf m,j}=r}
c_{\mathbf m}a_{\mathbf m,j}f_{\mathbf m}(t).
\tag{14}
\]

The sum over \(r\) is finite. Every \(C_r(x^2)\) and \(b(x^2)\) is analytic near \(x=0\).

Take the largest retained rate greater than one and divide (13) by its exponential. Every other term is bounded by an exponentially decreasing factor times a bounded analytic prefactor. A nonzero analytic function of \(x=\sqrt t\) has a first nonzero Taylor coefficient, and hence cannot decrease faster than every power of \(t\) along \(t>0\). Therefore the coefficient of this largest rate vanishes identically near zero. Repeating this finite argument gives

\[
C_r\equiv0\quad(r>1),
\qquad
C_1\equiv b.
\tag{15}
\]

If no rate one is present, the second conclusion already contradicts (12).

A product contributing to rate one must satisfy \(s_{\mathbf m}\geq1\). A product of length one has the form \(D(q^k)\), with rate \(1/k\). The case \(k=1\) was excluded, and every other such rate is strictly less than one. The empty product has rate zero. Hence every contribution to \(C_1\) has length at least two. Equations (9) and (14) give

\[
C_1(t)=O(t^3),
\qquad
b(t)\sim\frac{t^{3/2}}{\sqrt{2\pi}},
\tag{16}
\]

contradicting (15). This proves the row theorem. All the products converge for \(|q|<1\), so a formal identity would also be an analytic identity and is excluded.

The argument permits collisions of leading rates, cancellations of their entire analytic coefficients and contributions from subleading transformed oscillator terms. Comparing only the leading exponential of each product would not suffice.

## Ordinary scalar Hecke transform

Let \(Z\in\mathcal T_{c_0}\), \(c_0>1\), be any seed in the authoritative spectrum class. In particular it is fully modular invariant, has locally finite nonnegative integer state multiplicities, nonnegative state weights, integer spin and all-temperature convergence. Its exact right-vacuum row is (2). Define the unnormalized weight-zero scalar Hecke operator

\[
\mathsf H_n Z(\tau,\bar\tau)
=\sum_{\substack{ad=n\\a,d>0}}
\sum_{b=0}^{d-1}
Z\!\left(\frac{a\tau+b}{d},
         \frac{a\bar\tau+b}{d}\right).
\tag{17}
\]

The antiholomorphic argument has the same displayed \(b\), as appropriate for the physical pair. In two independent upper-half-plane character variables the right variable instead transforms with \(-b\). Modular invariance of (17) follows from right multiplication permuting the determinant-\(n\) integer matrices modulo left \(SL(2,\mathbb Z)\); their upper-triangular representatives are the matrices appearing in (17).

For a seed state of weights \((h,\bar h)\), the \(b\)-sum vanishes unless \(J=h-\bar h\) is divisible by \(d\), in which case it gives the positive integer factor \(d\). Relative to output central charge \(nc_0\), the surviving state's weights are

\[
h'=\frac ad h+\frac{nc_0}{24}(1-d^{-2}),
\qquad
\bar h'=\frac ad\bar h+\frac{nc_0}{24}(1-d^{-2}).
\tag{18}
\]

Its spin is \(aJ/d\in\mathbb Z\). The finite sum preserves local finiteness and all-temperature convergence of the state expansion. It also preserves nonnegative integer state multiplicities when the seed has them. These are state coefficients; positive Virasoro-primary coefficients do not follow, since a Hecke transform can omit required low vacuum descendants.

Since \(c_0>0\) and all seed weights are nonnegative, \(\bar h'=0\) occurs precisely in the \(d=1,a=n\) term and only for seed states with \(\bar h=0\). Thus the exact right-vacuum row of (17) is

\[
\mathsf H_n Z\big|_{\bar h'=0}
=q^{-nc_0/24}D(q^n).
\tag{19}
\]

This projection is also the limit after multiplying the independent right-temperature trace by \(e^{-\pi nc_0Y/12}\) and sending \(Y\to\infty\). At each fixed transform, positivity and a fixed finite thermal moment justify dominated convergence. There is no limit in \(n\) at this step.

The common normalization \(T_n=\mathsf H_n/n\) changes the row by \(1/n\), which has no effect on its finite linear span. For the torus Hecke convention and symmetric-product generating function, see P. Bantay, [Symmetric products, permutation orbifolds and discrete torsion](https://arxiv.org/pdf/hep-th/0004025v1), arXiv:hep-th/0004025v1, submitted 5 April 2000, equations (5), (7)–(9), printed pages 3–4. The source identifies ordinary torus partition functions here, rather than only an elliptic genus. The spectral weight and vacuum-row formulas (18)–(19) are derived directly above.

## Obstruction to signed Hecke polynomials

Consider any finite signed or complex homogeneous polynomial of weighted degree \(N\) in the transforms \(\mathsf H_k Z\), where \(\mathsf H_k\) has degree \(k\). At central charge \(Nc_0\), the product indexed by \(\mathbf m\) has exact right-vacuum row

\[
q^{-Nc_0/24}P_{\mathbf m}(q),
\qquad N_{\mathbf m}=N.
\tag{20}
\]

Indeed, all output right weights in every factor are nonnegative, so zero total right weight requires zero right weight in every factor. Finite linearity then applies to the signed polynomial. Multiple seed spectra of the same central charge and the same isolated vacuum row give the same row space.

If the resulting function belonged to \(\mathcal T_{Nc_0}\), its row would have to be \(q^{-Nc_0/24}D(q)\). This contradicts (4) for every \(N\geq2\). Therefore

\[
\boxed{\text{No such finite homogeneous signed Hecke polynomial
has the isolated Virasoro vacuum at }Nc_0.}
\tag{21}
\]

The result covers arbitrary coefficients chosen separately at every \(N\), including coefficients growing with \(N\). It does not require termwise primary positivity, and it applies before checking the proposed nonvacuum gap. Adding lower-degree terms while retaining the same output central charge contributes no right-vacuum row and cannot fix (21).

Ordinary symmetric products lie in the tested polynomial space, but their previously known chiral obstruction alone would not justify (21) for signed combinations. The new row theorem rules out cancellation of all those extra states within this entire finite space. It is distinct from the bounded-polynomial oscillator numerator in [oscillator-correction-route.md](oscillator-correction-route.md): the individual row functions in \(\mathcal V_N\) are nonpolynomial.

For any fixed \(N\), \(\mathcal V_N\) is finite-dimensional and closed in the topology of locally uniform convergence on the disk. An infinite sum or regulator limit whose normalized right-vacuum rows, after removing \(q^{-Nc_0/24}\), remain in this space obeys the same obstruction if vacuum projection commutes with that operation. Mere local normal convergence of full partition functions does not imply such commutation.

If every regulator has a positive Virasoro-primary decomposition with one vacuum, the [finite-dimensional row theorem](modular-vacuum-limit-route.md#positive-regulators-in-a-finite-dimensional-row-space) gives a stronger conclusion without uniform projection. Set \(W=\mathcal E^{-1}\mathcal V_N\); it is finite-dimensional and analytic on the disk. Since \(\mathcal E(1-q)=D\notin\mathcal V_N\), the normalized isolated vacuum \(1-q\) is not in \(W\). That theorem therefore supplies a uniform positive amount of chiral primary mass below some finite weight. A positive regulator limit at every independent temperature pair cannot have the isolated vacuum. Here \(N\) and \(c_0\) are fixed during the regulator limit; neither the weight cutoff nor the lower mass bound is claimed uniform as \(N\) grows.

No bound for the complete torus class follows. Other exact rows, different modular operations, nonuniform signed limits, and cancellation of higher central-charge vacuum poles are outside the construction just ruled out. In particular, the theorem is not a classification of modular functions with the prescribed vacuum.

## Verification

An independent reviewer reconstructed the exact cusp transformation, the finite rate truncation, the analytic-germ separation, the rate-one power mismatch and the Hecke state-weight dictionary. A separate subreview checked the right-vacuum projection and normalization. Exact coefficient checks at \(N=2,3\) already contradict the proposed span at order \(q^4\); these checks illustrate the result but do not replace the arbitrary-\(N\) proof. The general finite-product strengthening was also independently accepted.

The complete written artifact received independent mathematical and source review. The final seed hypothesis was made explicit as \(Z\in\mathcal T_{c_0}\), distinguishing the inherited positive state expansion from unproved primary positivity of its Hecke transforms. The fixed-\(N\) positive-regulator corollary additionally uses the independently reviewed finite-dimensional row theorem. No numerical optimization or assumption of a physical Hecke spectrum is used.
