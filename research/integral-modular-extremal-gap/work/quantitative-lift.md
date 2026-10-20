# Quantitative range for the signed vacuum lift

The [shaped initialization theorem](shaped-inverse.md) extends the [signed-vacuum completion](vacuum-lift.md) to every fixed shifted-gap ratio $0<\kappa\le0.142351$. The charge cost remains sublinear for subexponential multiplicity amplification. This is a consequence of the new initialization estimate and the previously established reference comparison; it does not extend the numerical lower bound beyond that ratio or settle the integral-versus-real question.

The accepted input is the v2 paper under [the input hierarchy](../input/README.md). The new analytic deductions in the linked notes and this corollary have not received a separate independent review.

## Statement

Fix $0<\kappa\le K=0.142351$. Let $a\to\infty$ through real values and let $m=m(a)$ be positive integers with $\log m=o(a)$. Put

$$
 \delta=\frac{\log(4m)}{\pi\sqrt{2\kappa}},\qquad
 A=a+\delta,\qquad b=\kappa A.
 \tag{1}
$$

For all sufficiently large $a$, there is an exactly modular reduced function

$$
 H=V_A-mV_a+\sqrt y\left[e^{-2\pi yb}
   +\sum_\alpha d_\alpha
       e^{-2\pi yE_\alpha+2\pi ixJ_\alpha}\right],
 \tag{2}
$$

where $d_\alpha\in\mathbb Z_{>0}$, $J_\alpha\in\mathbb Z$, $E_\alpha>b$, and $E_\alpha\ge|J_\alpha|$. The positive remainder is locally finite with multiplicity and converges at every positive temperature. The state at $b$ is a single scalar. There is no threshold atom. The entire vacuum quartet at each charge is included in $V_A-mV_a$.

As before, $H$ has a signed polar part and is not itself an admissible partition function. It becomes one after cancellation against $m$ times a suitable rational input spectrum.

## Initialization

Use the reference from the earlier lift proof,

$$
 R_J(E)=\rho^{(1)}_{A,J}(E)-m\rho^{(1)}_{a,J}(E).
$$

The uniform ratio estimate in that proof, with (1), gives

$$
 \tfrac12\rho^{(1)}_{A,J}(E)\le R_J(E)
       \le\rho^{(1)}_{A,J}(E)
 \quad(E\ge b,\ E>|J|)
 \tag{3}
$$

for sufficiently large $a$. This estimate includes arbitrarily small positive distance from a spin edge. It concerns the positive denominator-one reference, not pointwise positivity of the complete canonical density.

Start from $F^{\rm MWK}_A-mF^{\rm MWK}_a$. Its threshold coefficient is $-6(1-m)$. Use the new shaped inverse and remote anchor with cutoff $B=\beta A$, $\beta=0.3561546$. Fix its observation parameter before taking the limit; that parameter is unrelated to the amplification integer $m$.

Apply the upstream compensation formula separately to the signed source measure

$$
 d\mu^{\rm src}=d\mu^{\rm MWK}_A-m\,d\mu^{\rm MWK}_a.
$$

The formula is linear in that measure. Its multiplier, compensation interval, polynomial projection, and ordinary-measure identities stay unchanged. Add the scalar pin at $b$ and $6(1-m)$ copies of the unit threshold anchor. Consequently the shaped-band change clears the continuum through $b$, retains the desired signed polar source, cancels the threshold exactly, and inserts the unit pin.

Every absolute source estimate used by the finite initialization is bounded by $1+m$ times the corresponding charge-$A$ estimate, up to a fixed polynomial. For the leading source this follows from

$$
 2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)
 \le 2\pi\sqrt A\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr).
$$

For the canonical remainder and the integrable scalar origin, apply the accepted bounds separately at $a$ and $A$, using $a\le A$ and $a/A\to1$. Deep source, thin source, raw response, compensated target, nonraw response, and extra-anchor estimates therefore gain only

$$
 \log(1+m)+O(\log A)=o(A)
 \tag{4}
$$

in their logarithms. The new remote-anchor estimate already has only an $o(A)$ extra loss. All certified leading rates are strictly negative, including the nonraw rate less than $-2.3994\times10^{-9}$. Thus these additional terms are absorbed at sufficiently large $a$. No numerical estimate on $a_0$ is inferred.

Writing $\rho_0$ for the initialized continuum and

$$
 H^\epsilon_{A,J}(E)=\epsilon(A+E+1)^{-10}
 \exp\!\left[2\pi\sqrt A
       \bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right],
$$

the complete initialization consequently satisfies

$$
 |\rho_{0,J}(E)-R_J(E)|\le\tfrac12H^\epsilon_{A,J}(E)
 \qquad(E>b,\ E>|J|).
 \tag{5}
$$

Here $\epsilon>0$ may be any fixed sufficiently small value required by the tail. Replacing one fixed positive envelope coefficient by another does not change the strict exponential initialization margins. The canonical remainder difference is also absorbed, since its normalized logarithm is bounded by

$$
 \log(1+m)-2\pi(\sqrt2-1)\sqrt{AE}
       +O(\log(A+E+1)),
$$

which tends uniformly to $-\infty$ for $E\ge\kappa A$.

## Tail

The [tail-transfer theorem](quantitative-lower.md) applies with reference $R$. Its proof uses the reference only through the polynomial-times-Cardy lower bound and the Cardy upper bound. Equation (3) preserves both, with a factor two change in the lower constant. Choose the envelope coefficient $\epsilon$ smaller by a fixed factor if necessary. The weighted polynomial reserve, movable integer-mass endpoint, unit-weight quadrature, complete repair budget, and least-front schedule then proceed unchanged.

In particular, there is no growing $m$ factor in the tail: $R$ lies between one half and one times the charge-$A$ reference. The direct cell residuals and exterior errors remain thermally summable. The exact modular limit has (2), with the pin protected throughout. This proves the statement.

## Consequence

If $F_a=V_a+P_a$ has positive coefficients in $m^{-1}\mathbb Z$ and shifted gap $g_a$, then

$$
 mF_a+H=V_A+mP_a+P_H
$$

is admissible at charge $12A+1$ and has shifted gap $\min(g_a,b)$. For a prescribed ratio $g_a/a\to\kappa<K$, one may use $b=g_a$ and a fixed lower ratio in (1); the strict initialization margins are uniform on compact subintervals of $(0,K]$. This preserves the gap and its leading slope at charge cost $o(a)$.

The theorem still requires a common denominator with $\log m=o(a)$, and its range is the same one in which integral spectra are already constructed without an input. It therefore supplies a stronger closure property, not a proof of $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$ or a matching extremal sequence.
