# Universal torus bound

## Result

Let \(\mathcal T^{\rm pure}_c\) be the full spectrum class in [the problem statement](../input/statement.md), with \(c_L=c_R=c\). The published Hartman–Mazáč–Rastelli analytic modular bound gives

\[
\limsup_{c\to\infty}\ \sup\left(\{0\}\cup
\left\{\frac{\Delta_1(Z)}c:Z\in\mathcal T^{\rm pure}_c\right\}\right)
\leq\mu_{\rm HMR},
\qquad
\kappa_*(\mathfrak C)\leq K_{\rm HMR}
\]

for every construction class \(\mathfrak C(c)\subseteq\mathcal T^{\rm pure}_c\), where

\[
\begin{split}
&(2r-1)\mathbf K(r)^2=\frac{\pi^2}{2},\qquad \frac12<r<1,\\
&K_{\rm HMR}=\left[\frac{\mathbf K(1-r)}{\mathbf K(r)}\right]^2,
\qquad \mu_{\rm HMR}=\frac{1+K_{\rm HMR}}{12}.
\end{split}
\]

Here \(\mathbf K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}\,d\theta\) uses the elliptic **parameter** convention. The unique root and numerical values are

\[
\begin{split}
r&=0.88757818631872164207015279895024714558\ldots,\\
\mu_{\rm HMR}&=0.11760078134238993709580124806439764585\ldots,\\
K_{\rm HMR}&=0.41120937610867924514961497677277175014\ldots.
\end{split}
\]

The exact defining equation, rather than a rounded reciprocal such as \(1/8.503\), specifies the bound. The value of K is also enclosed rigorously by [verify-rate.py](verify-rate.py) and [its rational certificate](rate-certificate.json). This is an upper bound; it supplies neither a matching construction nor an endpoint exclusion or realization.

## Published input

The source is Thomas Hartman, Dalimil Mazáč, and Leonardo Rastelli, *Sphere Packing and Quantum Gravity*, [arXiv:1905.01319v2](https://arxiv.org/abs/1905.01319v2), 17 September 2019; [versioned full text](https://arxiv.org/html/1905.01319v2), JHEP 12 (2019) 048.

Sections 2.2–2.3, equations (5)–(13), formulate the positive-character, spinless \(S\)-bootstrap with single-sided central charge \(c\). Sections 7.2–7.3 derive its Virasoro asymptotic slope \(\mu_*\) through equations (216), (232), and (233). The functional combines \(\beta\) and \(\widetilde\alpha\); the endpoint decay conditions are in sections 5.2–5.3. The large-dimension positivity check is at the end of section 7.3. The claimed \(c/9.08\) slope is a numerical extrapolation, not this analytic result.

We retain the source's analytic functional positivity and large-\(c\) asymptotics as an external theorem. We do not claim an independent proof of those special-function estimates. The transfer to the present formal torus class and the exact constant conversion are proved below; neither introduces OPE or higher-genus assumptions.

## Transfer to the spectrum class

Fix a spectrum satisfying the unit's full contract. On the imaginary axis its partition function equals the restriction of the holomorphic function

\[
\mathcal Z(w)=\chi_{\rm vac}(w)+\sum_\alpha d_\alpha\chi_{\Delta_\alpha}(w),
\qquad \operatorname{Im}w>0,
\]

where

\[
\chi_\Delta(w)=\frac{e^{2\pi iw[\Delta-(c-1)/12]}}{\eta(w)^2},
\qquad
\chi_{\rm vac}(w)=(1-e^{2\pi iw})^2\chi_0(w).
\]

These are exactly the positive thermal characters used in the cited bound. The hypothesis \(h_\alpha,\bar h_\alpha>0\) ensures that every nonvacuum summand has this generic character. Regrouping by \(\Delta\) is legitimate by local finiteness and thermal absolute convergence. The gap of the regrouped expansion is the gap across **all** spins.

For each compact subset of the upper half-plane, choose a positive lower bound on \(\operatorname{Im}w\). Thermal convergence at that lower bound dominates the primary series; the descendant products converge there as well. Thus \(\mathcal Z\) is holomorphic. Full physical \(S\)-invariance implies

\[
\mathcal Z(iy)=\mathcal Z(i/y)\quad(y>0).
\]

The holomorphic identity theorem then gives \(\mathcal Z(w)=\mathcal Z(-1/w)\) throughout the upper half-plane. No independent-variable extension of the original two-variable partition function is needed.

There is one analytic detail when using contour functionals: thermal convergence in the interior must also permit exchanging the spectral sum with the functional's integrals. It follows directly from the given axioms. Expanding each prescribed character into its descendants gives nonnegative **state** coefficients, including the vacuum, since its chiral descendant product is \(\prod_{n\geq2}(1-q^n)^{-1}\). Consequently

\[
\sum_{\text{module}}d\,|\chi_{\text{module}}(u+iv)|
\leq \mathcal Z(iv).
\]

The vacuum coefficient is one and all other state dimensions are positive. Thermal convergence and dominated convergence imply

\[
\mathcal Z(iT)=e^{\pi cT/6}(1+o(1))\quad(T\to\infty),
\qquad
\mathcal Z(iv)=O(e^{\pi c/(6v)})\quad(v\downarrow0),
\]

where the second estimate uses \(S\)-invariance. Constants here may depend on the fixed spectrum and on \(c\); uniformity in spectra is unnecessary for swapping at a fixed spectrum.

For clarity, put

\[
P_c(z)=[256z(1-z)]^{-c/12},\qquad
w(z)=i\frac{\mathbf K(1-z)}{\mathbf K(z)}.
\]

The functional integrands involve

\[
F_{\Delta}(z)=P_c(z)
\{\chi_\Delta(w(z))-\chi_\Delta(-1/w(z))\}.
\]

The two contours are \(z\in(1/2,1)\) and \(z=1/2+iY\), \(Y>0\). Write \(u=1-z\) on the real contour. The elementary elliptic cusp asymptotic gives

\[
\operatorname{Im}w(z)\sim\frac{\pi}{\log(16/u)},\qquad
\sum_{\text{module}}d\,|F_{\text{module}}(z)|=O(u^{-c/4}).
\]

On the vertical contour, the cusp is \(w\to1\). With \(L=\log(16|z|)\), the inverse map has

\[
\frac1{\operatorname{Im}w(z)}=\frac L\pi+O(L^{-1}),\qquad
\frac1{\operatorname{Im}[-1/w(z)]}=\frac L\pi+O(L^{-1}).
\]

Both thermal majorants are therefore \(O(|z|^{c/6})\), while \(|P_c(z)|=O(|z|^{-c/6})\). Hence the absolute module sum in the last display for \(F\) is \(O(1)\) on this contour.

The vertical cusp estimate can be checked explicitly: on \(z=1/2+iY\), one has \(|w|=1\). Set \(t=-1/(w-1)=1/2+iT\). The modular lambda identity \(\lambda(t)=1/(1-z)\) gives \(T=\log(16|z|)/\pi+O(|z|^{-1})\); hence \(1/\operatorname{Im}w=T+1/(4T)\) and \(\operatorname{Im}(-1/w)=\operatorname{Im}w\). The endpoint kernel bounds are

\[
Q(z)=O((1-z)^{c/4}),\qquad R(z)=O(|z|^{-2}).
\]

The resulting majorants are integrable at both contour endpoints. On compact contour segments, ordinary thermal convergence dominates the sum. Absolute integration therefore justifies exchanging the module sum with each functional. The functional contradiction applies exactly to this spectrum class.

This argument uses positivity, the prescribed characters, thermal convergence, and imaginary-axis \(S\)-invariance. The full contract supplies all of these. Integer spin, \(T\)-invariance, integrality of multiplicity, and purity impose further restrictions, so they do not weaken the resulting upper bound. The source's interpretation through twist-field correlators does not require adding an actual OPE to the present objects: the inequalities act on the explicit character functions, and the sum exchange has just been checked directly.

## Exact conversion

Using the source's saddle equation, define

\[
H(z;\mu)=-\frac1{12}\log[256z(1-z)]
-2\pi\frac{\mathbf K(1-z)}{\mathbf K(z)}\left(\mu-\frac1{12}\right).
\]

The elliptic derivative identity

\[
\frac{d}{dz}\frac{\mathbf K(1-z)}{\mathbf K(z)}
=-\frac{\pi}{4z(1-z)\mathbf K(z)^2}
\]

shows that \(\partial_zH=0\) is equivalent to

\[
12\mu-1=\frac{2(1-2z)\mathbf K(z)^2}{\pi^2}.
\]

At \(\mu=0\), its saddle is the root \(r\) above. The left side of \((2r-1)\mathbf K(r)^2=\pi^2/2\) increases strictly from zero to infinity on \((1/2,1)\), proving uniqueness. The optimal reflected saddle is \(z=1-r\), so

\[
12\mu_{\rm HMR}-1
=\frac{2(2r-1)\mathbf K(1-r)^2}{\pi^2}
=\frac{\mathbf K(1-r)^2}{\mathbf K(r)^2}.
\]

Finally, suppose a fixed \(\kappa>0\) is realized along \(c_n\to\infty\) in any admissible construction class. Then

\[
\frac{1+\kappa}{12}
\leq\liminf_n\frac{\Delta_1(Z_n)}{c_n}
\leq\limsup_n\frac{\Delta_1(Z_n)}{c_n}
\leq\mu_{\rm HMR},
\]

because \((c_n-1)/c_n\to1\). Thus \(\kappa\leq K_{\rm HMR}\); taking the supremum gives the stated construction-independent upper bound. For each \(\kappa>K_{\rm HMR}\), the same asymptotic bound excludes every admissible spectrum with the required gap at every sufficiently large \(c\). It makes no assertion at \(\kappa=K_{\rm HMR}\).

## Reproduction

The following computation uses 80 decimal digits. The two displayed formulas for the constant provide an algebraic consistency check, not a rigorous error bound on numerical root finding.

```sh
uv run --with mpmath python - <<'PY'
import mpmath as mp

mp.mp.dps = 80
r = mp.findroot(lambda z: (2*z - 1)*mp.ellipk(z)**2 - mp.pi**2/2,
                (mp.mpf('0.88'), mp.mpf('0.89')))
kappa = (mp.ellipk(1-r)/mp.ellipk(r))**2
alternate = 2*(2*r-1)*mp.ellipk(1-r)**2/mp.pi**2
print('r =', mp.nstr(r, 70))
print('mu =', mp.nstr((1+kappa)/12, 70))
print('kappa =', mp.nstr(kappa, 70))
print('formula difference =', mp.nstr(abs(kappa-alternate), 5))
PY
```

An independent subagent derived the same scalar equation and evaluated it at 80 digits on 2026-09-22. Its result agreed with the displayed \(K_{\rm HMR}\); the two formulas differed by less than \(10^{-80}\).

For exact interval reproduction, [verify-rate.py](verify-rate.py) uses \(A(m)=\operatorname{AGM}(1,\sqrt{1-m})\) and \(\mathbf K(m)=\pi/(2A(m))\). The root equation becomes \(2r-1-2A(r)^2=0\), and \(K_{\rm HMR}=[A(r)/A(1-r)]^2\). Arithmetic and geometric AGM iterates enclose the exact limit. Twelve iterations with 256-bit directed square-root bounds and 160 rational bisections give

\[
0.41120937610867924514961497677
<K_{\rm HMR}<
0.41120937610867924514961497678.
\]

That certificate verifies the constant, not the published analytic-functional theorem. Independent review of the transfer and convergence argument is recorded in [the review](../work/universal-review.md).
