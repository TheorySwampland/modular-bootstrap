# A growing angular filter with linear derivative cost

A growing block of first angular inputs can be cancelled exactly with a derivative overhead linear in the number of cancelled rows. The construction uses \(2R+1\) consecutive even weights, a tridiagonal angular operator, and explicitly prescribed Fourier coefficients. It avoids the quadratic derivative overhead of a determinant construction.

The resulting correction has zero mean and threshold, retains the gap and flat scalar prefix of a base repair, and has an exactly positive complete old scalar moment. Its physical filter normalization costs \(\exp(O(R))\), with explicit actions when \(R\) is proportional to \(A\). The same coefficient prescription also gives an exact formula for all scalar and spinning cross inputs inside the prescribed Fourier block.

The complete uncontrolled Fourier tail and the profile's high derivatives are not yet paid by the actual reserve. This is a growing-complexity construction and a quantitative normalization result, not an affordable repair or a determination of the extremal-gap coefficient.

The [entry](../ENTRY.md) was reread in full at the clean `f53ca34` start. The single `charge_difference` helper derived the tridiagonal construction, form realization, and moment normalization; it is finished. This note uses the previous [angular cancellation](angular-cancellation-budget.md) and [complete scalar test](causal-eta-window.md), without replaying old producers. Only this new note is written.

## Parameter

Keep
\[
\kappa=.15,\quad b=.175,\quad T=1/4,
\quad N=2m+1,\quad e_0=N/12,
\quad g=e^{-2T}e_0,
\quad g/A\to\kappa,
\]
\[
K=L+1=
\left\lceil2e^{2T}A\bigl(b-\sqrt{b g/A}\bigr)\right\rceil,
\qquad d=m+12L.
\tag{1}
\]
Write
\[
u=.247308190605019\ldots,
\quad\ell=.042805692777193\ldots,
\quad D=1.997517456956428\ldots
\tag{2}
\]
for the limits of \(e_0/A,L/A,d/A\). Let \(R=R(A)\ge1\) be an integer, with \(R/A\) bounded. The targeted first inputs have spins
\[
j=K,K+1,\ldots,K+R-1,
\quad
\Lambda_j=\sqrt{e_0(e_0+2j)},
\quad x_j=(e_0+j)/\Lambda_j.
\tag{3}
\]
All formulas below are finite and exact before taking limits.

## Tridiagonal angular filter

The angular polynomials satisfy
\[
\mathscr A_{n+2}(X,x)
=2(2n+1)x\mathscr A_{n+1}(X,x)
+(X^2-4n^2)\mathscr A_n(X,x).
\tag{4}
\]
On formal basis vectors \(e_n\), define
\[
\mathcal L_z e_n=
\frac{e_{n+1}+[4(n-1)^2-z]e_{n-1}}
{2(2n-1)}.
\tag{5}
\]
Evaluation \(e_n\mapsto\mathscr A_n(X,x)\), with \(z=X^2\), intertwines \(\mathcal L_z\) with multiplication by \(x\).

Use the orders
\[
n_i=d+12R+12+2i,
\qquad 0\le i\le2R,
\]
\[
n_c=d+14R+12,
\qquad n_{\max}=d+16R+12.
\tag{6}
\]
Set
\[
p_R(x)=\prod_{j=K}^{K+R-1}(x^2-x_j^2),
\qquad
p_R(\mathcal L_z)e_{n_c}
=\sum_{i=0}^{2R}b_i(z)e_{n_i}.
\tag{7}
\]
Each application changes the order by one, so only the displayed even orders occur. Counting downward steps gives
\[
\deg b_i\le2R-i.
\tag{8}
\]
Evaluation gives the exact identity
\[
\boxed{\displaystyle
\sum_{i=0}^{2R}b_i(X^2)\mathscr A_{n_i}(X,x)
=p_R(x)\mathscr A_{n_c}(X,x).}
\tag{9}
\]
In particular every selected angular argument \(x_j\) is annihilated. The total derivative order of any term is at most
\(n_i+2\deg b_i\le n_{\max}\), which is linear in \(R\).

## Holomorphic realization of the coefficient prescription

For each \(i\), choose a holomorphic form of weight \(n_i+1/2\) with the same leading eta multiplier:
\[
f_i(q)=q^{N/24}\sum_{n\ge0}a_{i,n}q^n.
\]
Prescribe
\[
a_{i,0}=1,
\qquad a_{i,n}=0\quad(1\le n\le L),
\]
\[
\boxed{\displaystyle
a_{i,j}=\gamma_j
\left(\frac{\Lambda_j}{e_0}\right)^{n_i-n_c}
\quad(K\le j\le K+R-1).}
\tag{10}
\]
One may take every \(\gamma_j=1\). Negative exponents in (10) cause no singularity because \(\Lambda_j>0\).

Here is an explicit triangular basis proving existence. Put
\[
k_i=n_i-m=12(L+R+1)+2i,
\]
and choose \(\beta_i\in\{0,1\}\) so that \(k_i-6\beta_i\) is divisible by four. Then the forms
\[
\eta^N\Delta^r
E_4^{(k_i-6\beta_i)/4-3r}E_6^{\beta_i},
\qquad 0\le r\le L+R,
\tag{11}
\]
all have weight \(n_i+1/2\), and every exponent of \(E_4\) is nonnegative. Their leading Fourier orders are successively \(r=0,\ldots,L+R\), with leading coefficient one. The coefficient system for (10) is therefore triangular and invertible.

The larger weights in (6) pay for these interpolation conditions. Keeping the original three weights while prescribing a growing number of independent coefficients would not provide this freedom.

## Physical window and exact cancellation

Choose an even compact profile \(Z\), and define the physical windows
\[
\boxed{\displaystyle
W_i(t)=
\frac{(4\pi e_0)^{n_i-n_c}}{p_R(1)}
b_i(\partial_t^2)Z(t).}
\tag{12}
\]
The denominator is nonzero:
\[
p_R(1)=(-1)^R
\prod_{j=K}^{K+R-1}
\frac{j^2}{e_0(e_0+2j)}.
\tag{13}
\]
For a selected first input \((e_0+j,j)\), its coefficient (10) and the physical factors in (12) give
\[
\frac{\gamma_j}{2(4\pi\Lambda_j)^{n_c}p_R(1)}
\sum_i b_i(\partial_t^2)
\mathscr A_{n_i}(\partial_t,x_j)Z(t)=0.
\tag{14}
\]
Thus the entire first-input kernel cancels on both boost branches in each of the \(R\) selected rows. This is not just a cancellation of endpoint jets.

For the leading scalar input, \(x=1\) and \(\Lambda=e_0\). Equation (9) instead gives
\[
\boxed{\displaystyle
h_{\rm lead}(E)=
\frac{P_{n_c}(\partial_t)Z(t_E)}
{2E(4\pi e_0)^{n_c}},
\qquad t_E=\tfrac12\log(E/e_0).}
\tag{15}
\]
The effective scalar order has increased from \(d\) to \(n_c\); this matters for the old scalar moment.

## Mean, regularity, and the complete old moment

Use support width \(\varepsilon=.145\). Choose an even cutoff \(\chi_A\), equal to one near zero and zero outside \([-\varepsilon,\varepsilon]\), with regularity at least \(C^{n_{\max}+4}\). A beta-polynomial transition of order \(n_{\max}+6\) supplies such a cutoff. Fix a constant \(\lambda>1\), and set
\[
Z(t)=(\partial_t^2-1)
[\chi_A(t)\cosh(\lambda t)].
\tag{16}
\]
Every window in (12) is even and has zero \(\cosh t\) moment. Hence every modular component has zero mean separately. The maximum derivative order, including (16), is
\[
n_{\max}+2=d+16R+14.
\tag{17}
\]
The chosen cutoff regularity makes all rows ordinary measures. The support lies at shaped radius at least
\(e_0e^{-2\varepsilon}>bA\), preserving the flat prefix and gap of a base correction. Zero threshold follows from the positive gap.

Let
\[
q=n_c-d=14R+12,
\qquad
\mathcal R_q(X)=\prod_{r=d}^{n_c-1}(X+2r).
\]
Relative to the old order-\(d\) scalar operator, (15) has effective profile
\[
Q_{\rm eff}=(4\pi e_0)^{-q}
\mathcal R_q(\partial_t)Z.
\]
Because \(\chi_A=1\) near zero,
\[
\boxed{\displaystyle
\mathcal L_{A,R}:=Q_{\rm eff}'(0)
=(4\pi e_0)^{-q}(\lambda^2-1)\lambda
\frac{\mathcal R_q(\lambda)-\mathcal R_q(-\lambda)}2>0.}
\tag{18}
\]
The inequality holds for all sufficiently large \(A\), since \(1<\lambda<2d\). Evenness of \(Z\) does not annul this old moment: the ratio \(P_{n_c}/P_d\) has a nonzero odd part.

The old adjoint correction ends below
\(.183712059969\ldots A\), whereas the control's leading response starts at
\(.185051708994\ldots A\). All forms vanish at Fourier indices \(1,\ldots,L\), so every nonleading scalar response starts above
\(.249111589774\ldots A>e_0\). Consequently the full old scalar test sees exactly (15), including after the growing coefficient interpolation. If \(\sigma_{A,R}\) denotes the sum of the complete responses in (12), then
\[
\boxed{\displaystyle
\int\widetilde F_A\,d\sigma_{A,R,0}
=\mathcal L_{A,R}
\frac{(d-2)!}{4(2\pi)^d e_0}>0.}
\tag{19}
\]
Dividing by \(\mathcal L_{A,R}\) gives the same physical scalar-moment normalization used in the preceding actual-reserve inequalities.

A base completion intended to use this control must place its scalar donor deficit in the overlapping region. For example, its causal flat profile can be retained through \(e_0e^{-2\varepsilon}\), and closed only above that energy. Reusing the earlier completion that closes entirely below \(.18A\) would leave a scalar deficit below the support of this control. No such unsupported repair is asserted here.

## Cost when the number of rows grows

There is no hidden factor \(A^R\) in the filter normalization. Weight the basis vectors in (5) by the physical powers \((4\pi e_0)^{n-n_c}\). On the derivative scale \(z=O(A^2)\), with \(n/A\) bounded above and away from zero, each tridiagonal step has coefficient norm \(O(1)\). The polynomial in (7) has degree \(2R\), so the weighted coefficient norm is at most \(\exp(CR)\). The roots \(x_j\) stay in a fixed compact interval when \(R/A\) is bounded.

Suppose \(R/A\to\rho\ge0\). The explicit filter normalization has action
\[
\frac1A\log\frac1{|p_R(1)|}
\longrightarrow
\mathcal F(\rho):=
-\int_0^\rho
\log\frac{(\ell+y)^2}{u(u+2\ell+2y)}\,dy.
\tag{20}
\]
The useful old scalar-moment factor in (18) has action
\[
\frac1A\log\mathcal L_{A,R}
\longrightarrow
\mathcal G(\rho):=
\int_D^{D+14\rho}\log\frac{v}{2\pi u}\,dv.
\tag{21}
\]
The fixed \(\lambda\) factor and the difference between \(\mathcal R_q(\lambda)\) and \(\mathcal R_q(-\lambda)\) change no action. Thus the two explicit divisions in the moment-normalized windows contribute \(\mathcal F(\rho)-\mathcal G(\rho)\), in addition to the weighted filter coefficient norm and the profile cost. These terms must be combined; treating \(p_R(1)\) alone as the entire normalization price would be incorrect.

The regimes are therefore distinct:

* Fixed \(R\): finitely many forms and a fixed derivative overhead; normalization has at most polynomial additional factors.
* \(R\to\infty\) with \(R=o(A)\): the filter and old-moment normalization add \(e^{o(A)}\), but the cancelled block has vanishing width in scaled spin.
* \(R/A\to\rho>0\): a macroscopic block is cancelled, with derivative order \((D+16\rho)A+o(A)\), the explicit actions (20)–(21), and further profile and Fourier costs that must be paid.

The last regime is genuinely outside the bounded-complexity obstruction of the preceding batch. Linear derivative overhead does not itself prove affordability.

## Exact control of cross inputs inside the block

The prescription (10) gives more than a first-column identity. Define
\[
\Lambda_n=\sqrt{e_0(e_0+2n)},
\qquad \Lambda_0=e_0,\qquad \gamma_0=1.
\]
For any two prescribed indices
\[
n,l\in\{0\}\cup\{K,\ldots,K+R-1\},
\]
put
\[
e_{n,l}=e_0+n+l,\quad j=n-l,
\quad
\Lambda_{n,l}=\sqrt{e_{n,l}^2-j^2}
=\sqrt{(e_0+2n)(e_0+2l)}.
\tag{22}
\]
The multiplicative identity
\[
\Lambda_n\Lambda_l/e_0=\Lambda_{n,l}
\]
implies
\[
a_{i,n}a_{i,l}
=\gamma_n\gamma_l
\left(\frac{\Lambda_{n,l}}{e_0}\right)^{n_i-n_c}.
\]
Therefore the sum of the **complete contributions of this input pair**, including either boost branch, is exactly the order-\(n_c\) kernel with coefficient
\[
\boxed{\displaystyle
\gamma_n\gamma_l\,
\frac{p_R(x_{n,l})}{p_R(1)},
\qquad
x_{n,l}=\frac{e_0+n+l}{\Lambda_{n,l}}.}
\tag{23}
\]
In particular, first-column selected inputs vanish, diagonal scalar inputs have multiplier one, and the internal spinning cross inputs have an explicit scalar multiplier. Their kernels are not being discarded.

For an internal pair \(n,l\ge K\),
\[
0\le x_{n,l}^2-1
\le\frac{(R-1)^2}{(e_0+2K)^2}.
\]
If
\[
R-1\le K\sqrt{\frac{e_0+2K}{e_0}},
\tag{24}
\]
then this quantity is below every \(x_j^2-1\) in the filter. Consequently
\[
0\le\frac{p_R(x_{n,l})}{p_R(1)}
=\prod_{j=K}^{K+R-1}
\left(1-\frac{x_{n,l}^2-1}{x_j^2-1}\right)
\le1.
\tag{25}
\]
The scaled sufficient condition is
\(\rho\le\ell\sqrt{(u+2\ell)/u}\). This attenuation does not make the underlying order-\(n_c\) signed kernel positive, but it prevents amplification of internal-pair coefficients in that block.

## Complete-tail bound and the unresolved reserve

The construction produces genuine ordinary complete responses. A coarse all-input bound follows directly from the triangular form interpolation. To see this without an uncontrolled recursion, write a form in (11) as
\[
\eta^N E_4^{a_i}E_6^{\beta_i}P_i(z(q)),
\qquad z(q)=qV(q)^{24}/E_4(q)^3.
\]
On a fixed sufficiently small complex disk, the inverse \(q(z)\) is analytic and \(V,E_4,E_6\) are nonzero. The truncated coefficient prescription (10), with \(\gamma_j=1\), has size at most \(\exp(CR)\). Cauchy estimates then bound the coefficients of \(P_i\) by \(\exp(C(A+R))\), including the truncation degree \(L+R\); they do not force an \(A\log A\) loss.

The usual eta/Eisenstein majorants therefore give
\[
\sum_{n\ge0}|a_{i,n}|e^{-tn}
\le\exp\left[C(A+R)+\frac{C(A+R)}t\right].
\tag{26}
\]
Together with the cutoff derivative bounds, (8), and physical normalization, this yields a complete response bound of the form
\[
|d\rho_J/d\omega_J|(E)
\le\exp\bigl[C(A+R)+C\sqrt{(A+R)E}\bigr]
\tag{27}
\]
when \(R/A\) stays bounded. The number of forms contributes only a polynomial factor. Thus all spins, all inputs, folds, and temperatures are included in the existence and convergence statement.

The constants in (27) are not sharp enough for the actual canonical reserve. The following costs remain unresolved: the cutoff's high derivatives at order \(d+16R+14\), the coefficients beyond the prescribed Fourier block, later inputs in the cancelled spin rows, and possible cancellations between those terms and a suitably overlapping base completion. Equation (23) handles the controlled block exactly; it does not supply the missing tail estimate.

The completed advance is an exact growing-row filter with linear derivative overhead, holomorphic realization, positive complete scalar normalization, termwise zero mean, and an explicit formula for internal scalar and spinning inputs. It provides a route outside fixed-degree profile arguments. No amplitude above the old ceiling, affordable all-spin repair, or improved extremal-gap coefficient is claimed.
