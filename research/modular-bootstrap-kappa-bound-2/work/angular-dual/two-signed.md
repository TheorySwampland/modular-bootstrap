# Two signed temperature pairs

This note proves a global tail obstruction for an opposite-sign combination of two distinct temperature pairs in the parity identity. The polynomial at either pair may differ, but each polynomial must be nonzero and nonnegative on every signed odd integer. The conclusion holds above every finite dimension gap and even on strict pure support. No vacuum estimate is needed.

## Identity

Use the notation and exact crossing identity of [the parity report](../angular-obstruction/parity/REPORT.md). Set \(\rho=\pi^2\), \(D=\partial_u-\partial_v\), \(r=\pi/\sqrt{uv}\), and \(J=x-y\). For a real polynomial \(p\), define

\[
H_{p,\sigma}(u,v;x,y)
=\frac{p(-D)\left[r e^{-\sigma(x/u+y/v)}\right]}
{r e^{-\sigma(x/u+y/v)}}.
\]

Applying \(p(-D)\) to the parity identity and moving all primary terms to the left gives the primary kernel

\[
\begin{aligned}
\mathcal A_p(u,v;x,y)
={}&p(J)\mathbf 1_{J\text{ odd}}e^{-ux-vy}\\
&-r e^{-4\rho(x/u+y/v)}H_{p,4\rho}(u,v;x,y)\\
&+\frac r2(-1)^J e^{-\rho(x/u+y/v)}H_{p,\rho}(u,v;x,y).
\end{aligned}
\]

The corresponding exact vacuum side is \(p(-D)K(u,v)\). Derivatives act before numerical temperatures are substituted. Absolute convergence at fixed positive temperatures justifies the finite differentiation and spectral sum.

If a nonzero real polynomial is nonnegative on all odd integers, its degree \(m\) is even and its leading coefficient \(c_m\) is positive. This includes degree zero.

## Theorem

Let \(p_+,p_-\) be nonzero real polynomials nonnegative on all odd integers, let \(a,b>0\), and let \((u_+,v_+)\ne(u_-,v_-)\) be two positive temperature pairs. Then

\[
F(x,y)=a\mathcal A_{p_+}(u_+,v_+;x,y)
-b\mathcal A_{p_-}(u_-,v_-;x,y)
\]

is negative at admissible strict-purity points with arbitrarily large \(x+y\) and integer spin. In particular it cannot be a primary-positive universal gap functional above any finite gap.

### Even-spin axis

Fix \(\epsilon>0\) and set \(x=\epsilon\), \(y=N+\epsilon\) for even positive integers \(N\). The physical odd-spin term vanishes. If \(m=\deg p\), then

\[
H_{p,\sigma}(u,v;\epsilon,N+\epsilon)
=c_m\left(\frac{\sigma}{v^2}\right)^mN^m+O(N^{m-1}),
\]

with the degree-zero formula understood exactly. Consequently the slow cusp term of each individual \(\mathcal A_p\) is positive on this axis and has exponential rate \(\rho/v\); its ordinary-S term has four times this rate.

If \(v_+<v_-\), the negative multiple of the minus-pair slow cusp dominates every other term in \(F\), making \(F<0\) eventually. The reflected axis similarly gives a negative tail when \(u_+<u_-\). Thus eventual nonnegativity requires

\[
u_+\ge u_-,\qquad v_+\ge v_-.
\]

Because the pairs are distinct, at least one inequality is strict.

### Odd-spin ray

Assume these necessary inequalities. Choose \(\epsilon>0\) avoiding the at most two roots of

\[
\frac{\epsilon}{u_i^2}-\frac{1+\epsilon}{v_i^2}=0,
\qquad i\in\{+,-\}.
\]

Set \(x=\epsilon N\), \(y=(1+\epsilon)N\) for odd positive integers \(N\). The spin is \(-N\), both shifted weights are strictly positive, and all six terms have nonzero leading polynomial coefficients. In particular, each physical multiplier and each transformed multiplier has positive leading coefficient because the polynomial degree is even. Define the positive exponential rates

\[
t_i=u_i\epsilon+v_i(1+\epsilon),\qquad
d_i=\rho\left(\frac{\epsilon}{u_i}+
\frac{1+\epsilon}{v_i}\right).
\]

Componentwise ordering gives the strict inequalities

\[
t_+>t_-,\qquad d_+<d_-.
\]

The six terms in \(F\), their leading signs, and their rates are

| Term | Leading sign | Rate |
| --- | --- | --- |
| Physical plus pair | Positive | \(t_+\) |
| Physical minus pair | Negative | \(t_-\) |
| Slow cusp plus pair | Negative | \(d_+\) |
| Slow cusp minus pair | Positive | \(d_-\) |
| Ordinary-S plus pair | Negative | \(4d_+\) |
| Ordinary-S minus pair | Positive | \(4d_-\) |

Every positive term decays strictly faster than one of the negative terms with rates \(t_-\) or \(d_+\). The smallest rate therefore belongs only to negative terms. If the two smallest rates coincide, their negative leading coefficients add; different polynomial degrees do not alter the conclusion. Thus \(F<0\) for all sufficiently large odd \(N\), proving the theorem.

## Scope

All temperatures, coefficients, and polynomial degrees may depend on a fixed central charge. The proof subsequently takes a primary-energy tail at that fixed central charge. It therefore excludes every finite gap, including a prescribed gap proportional to central charge.

Coincident temperature pairs are excluded: they combine into one effective polynomial, which need not be nonnegative on odd spins. More than two signed pairs, arbitrary polynomials without the stated odd-spin positivity, nonpolynomial filters, and genuinely different cusp identities remain outside this theorem. The result is a no-go for this functional family, not a nonexistence theorem for modular spectra.

For the unfiltered case \(p_+=p_-=1\), the previous exact vacuum result \(K>0\) for \(c\ge13\), together with this theorem and the positive even-spin tail of each individual kernel, rules out a useful vacuum-negative, globally primary-positive combination of at most two parity identities with arbitrary real coefficients. The same conclusion for filtered positive mixtures requires the separate radial-tail theorem.

## Review

The root integration reviewer independently read this complete proof on 2026-09-29 and passed the even-axis necessary ordering, generic odd-ray choice, all six exponential signs, unequal polynomial degrees, tied smallest rates, and fixed-central-charge gap quantifiers. No numerical scan is used in this theorem. A separate written review is recorded in [two-signed-review.md](two-signed-review.md).
