# Polynomial moment cost with a spin dependent shell

Date: 2026-09-23. At the benchmark \(\kappa=1/10\), an explicit shell following the shaped boundary matches ordinary energy polynomials through degree \(\lfloor7a/10\rfloor\) on every source spin row, including the scalar row. Its actual-source relative reserve cost has upper exponential rate strictly below \(-391/10000\). The improvement uses the spin dependence of the actual vacuum source before maximizing its extrapolation cost.

## Statement

Fix
\[
\kappa=\frac1{10},\qquad \beta=\frac15,\qquad
\gamma=\frac14,\qquad \varepsilon=\frac1{10000},
\qquad a\ge100.
\tag{1}
\]
Write \(b=\kappa a\), \(B=\beta a\), \(C=\gamma a\), and use the actual continuous vacuum deletion
\[
n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}.
\]
This ordinary numerator excludes theta atoms, scalar threshold atoms and an added marker. Its physical reference measures and reserve are
\[
d\omega_0(E)=\frac{dE}{E},\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0),
\]
\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\tag{2}
\]
For a source row \(|J|\le b\), put \(j=J/a\) and
\[
\alpha_j=\beta+\frac{j^2}{4\beta}+\varepsilon,
\qquad v_j=\gamma+\frac{j^2}{4\gamma}-\varepsilon,
\qquad I_{a,J}=(\alpha_j a,v_j a).
\tag{3}
\]
Define
\[
\alpha_0=\frac{2001}{10000},\quad v_0=\frac{2499}{10000},
\quad
R_0=\frac{1250+\sqrt{1500499}}{249},
\quad \Delta_0=4\pi(\sqrt{\alpha_0}-\sqrt\kappa),
\]
\[
\mathcal C_{\rm spin}=\frac{660(127/100)^{10}}{\epsilon_0}.
\tag{4}
\]

**Theorem.** For every integer \(0\le L\le7a/10\), the explicit real Hilbert numerator below vanishes outside the open row shells (3), and for every integer spin J and every polynomial p of degree at most L it satisfies
\[
\boxed{\int p(E)[n_{a,J}(E)+r_{a,J}(E)]\,d\omega_J(E)=0.}
\tag{5}
\]
Every integral is absolutely convergent. Its finite relative cost obeys
\[
\boxed{\|r_a/H_a\|_\infty\le
\mathcal C_{\rm spin}a^{12}(L+1)^2R_0^L e^{-\Delta_0a}.}
\tag{6}
\]
The closed support may include shell endpoints; all those endpoints remain strictly between the shaped cutoffs, and the induced measure has no endpoint atoms. On \(|J|>b\), both numerators vanish, so (5) is automatic.

In particular,
\[
\boxed{L=\lfloor7a/10\rfloor\quad\Longrightarrow\quad
\limsup_{a\to\infty}\frac1a\log\|r_a/H_a\|_\infty
\le\frac7{10}\log R_0-\Delta_0
<-\frac{391}{10000}.}
\tag{7}
\]
The finite estimate applies at every \(a\ge100\); it does not assert that its large polynomial prefactor is already small at \(a=100\).

## Actual source entropy

Set
\[
S(x,j)=\sqrt{x+j}+\sqrt{x-j}\qquad(x\ge|j|).
\]
The exact denominator-one factorization recorded in [the physical Gram reduction](physical-cost-gram.md), (18a) and (29), is
\[
q^{(1)}_{a,J}(E)=32\pi^4(E^2-J^2)
\chi_a(E+J)\chi_a(E-J),
\]
\[
\chi_a(u)=\operatorname{sinhc}(A_a\sqrt u)
\operatorname{sinhc}(A'_a\sqrt u),\qquad
A_a+A'_a=2\pi\sqrt a,
\tag{8}
\]
where \(A_a,A'_a>0\) and \(\operatorname{sinhc}(0)=1\). The inequality \(\operatorname{sinhc}(t)\le e^t\) for \(t\ge0\), obtained by integrating \(\cosh(st)\le e^t\) over \(0\le s\le1\), gives
\[
0\le q^{(1)}_{a,J}(E)
\le32\pi^4E^2e^{2\pi\sqrt aS(E,J)}.
\tag{9}
\]
The [inherited vacuum bound](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md), (V6), bounds the remainder on every nonzero integer row by
\[
|q^{\rm vac}_{a,J}(E)-q^{(1)}_{a,J}(E)|
\le512aE e^{2\pi\sqrt{aE}}.
\tag{10}
\]
For the scalar row this same estimate holds for every \(E>0\): use (V2), whose constant is \(1280/3<512\), and the vanishing scalar continued central term. This covers the scalar interval below energy one without extending the stated domain of (V6).

On the source, \(E\le\kappa a\), \(S(E,J)\ge\sqrt E\), and
\[
32\pi^4\kappa+512<32\cdot100\kappa+512=832<1100.
\]
Consequently the same convenient constant 1100 bounds the actual source with its spin dependent entropy:
\[
\boxed{|n_{a,J}(E)|\le1100aE
 e^{2\pi aS(E/a,J/a)}\quad(0<E\le b,\ E\ge|J|).}
\tag{11}
\]
The scalar numerator factor E is essential. The source is Hilbert and has finite ordinary mass on every row: the scalar bound is \(O(E)\) at zero, and the nonzero spin reference measure has an integrable square-root edge singularity.

## Shell geometry and reserve

Write \(t=j^2\in[0,1/100]\). Then
\[
\alpha(t)=\alpha_0+\frac54t,
\qquad v(t)=v_0+t,
\qquad d(t)=v(t)-\alpha(t)=\frac{249}{5000}-\frac t4.
\tag{12}
\]
Thus
\[
d(t)\ge\frac{473}{10000}>0,
\qquad v(t)\le\frac{2599}{10000},
\qquad \frac{v(t)}{d(t)}<6,
\qquad 1+v(t)+\frac1a<\frac{127}{100}.
\tag{13}
\]
Every source spin satisfies \(|J|<2B\). The two shaped boundaries on its row are \(B+J^2/(4B)\) and \(C+J^2/(4C)\). Formula (3) places both shell endpoints a distance \(\varepsilon a\) inside those boundaries. Also \(\alpha_j-|j|\ge\alpha_0-\kappa>0\), so the shell is away from the spin opening.

The lower reserve action can retain the small positive margin \(\varepsilon\). Indeed
\[
\alpha_j=\alpha_0+\frac{j^2}{4\beta}
\ge\alpha_0+\frac{j^2}{4\alpha_0},
\qquad |j|<2\alpha_0,
\]
and the exact constant-action identity is
\[
S\left(c+\frac{j^2}{4c},j\right)=2\sqrt c
\quad(|j|\le2c).
\]
Since S is increasing in its energy coordinate,
\[
\boxed{H_{a,J}(E)\ge
\frac{\epsilon_0}{(127a/100)^{10}}
 e^{4\pi\sqrt{\alpha_0}\,a}\qquad(E\in I_{a,J}).}
\tag{14}
\]
This uses the shaped shell, even when its physical energy exceeds the scalar cutoff C.

## Joint source and extrapolation bound

For a fixed row define
\[
\rho_j(x)=
\frac{\alpha_j+v_j-2x+
2\sqrt{(\alpha_j-x)(v_j-x)}}{v_j-\alpha_j},
\qquad |j|\le x\le\kappa,
\qquad R_j=\rho_j(\kappa).
\tag{15}
\]
The exact derivative is
\[
\frac{d}{dx}\log\rho_j(x)
=-\frac1{\sqrt{(\alpha_j-x)(v_j-x)}}.
\]
Convexity of \(u\mapsto u^{-1/2}\) gives
\[
2\pi\partial_xS(x,j)
=\pi\left(\frac1{\sqrt{x+j}}+\frac1{\sqrt{x-j}}\right)
\ge\frac{2\pi}{\sqrt x}\ge\frac{2\pi}{\sqrt\kappa}>18.
\]
Moreover
\[
(\alpha_j-x)(v_j-x)\ge
(\alpha_0-\kappa)(v_0-\kappa)
=\frac{1500499}{10^8}>\left(\frac3{25}\right)^2.
\]
It follows that, for every \(0\le k\le L\),
\[
\partial_x\left[2\pi S(x,j)+\frac{k}{a}\log\rho_j(x)\right]
>18-\frac7{10}\frac{25}{3}=\frac{73}{6}>0.
\tag{16}
\]
The derivative is used on \(x>|j|\); continuity gives the same endpoint maximum on the closed physical source interval. A row \(|j|=\kappa\) has zero continuous source mass.

The spin dependence must also stay coupled. Put
\[
w(t)=\frac{\alpha(t)+v(t)-2\kappa}{d(t)}
=\frac{1/4+(9/4)t}{249/5000-t/4},
\qquad R(t)=w(t)+\sqrt{w(t)^2-1}.
\]
Then
\[
w(t)>5,\qquad
w'(t)=\frac{3491/20000}{(249/5000-t/4)^2}<80,
\qquad \frac{d}{dt}\log R(t)=\frac{w'(t)}{\sqrt{w(t)^2-1}}<20.
\tag{17}
\]
For \(0\le t<\kappa^2\), direct differentiation gives
\[
\frac{d}{dt}\bigl[2\pi S(\kappa,\sqrt t)\bigr]
=-\frac{\pi}{S(\kappa,\sqrt t)\sqrt{\kappa^2-t}}
\le-\frac{\pi}{2\kappa^{3/2}}<-45.
\]
Here \(S(\kappa,\sqrt t)\le2\sqrt\kappa\). Hence
\[
\frac{d}{dt}\left[2\pi S(\kappa,\sqrt t)
+\frac{k}{a}\log R(t)\right]<-45+\frac7{10}20=-31.
\tag{18}
\]
Continuity again covers \(t=\kappa^2\). Equations (16) and (18), in that order, prove the uniform bound
\[
\boxed{e^{2\pi aS(x,j)}\rho_j(x)^k
\le e^{4\pi\sqrt\kappa\,a}R_0^k
\quad(|j|\le x\le\kappa,\ 0\le k\le L).}
\tag{19}
\]
In particular the larger extrapolation factors at nonzero spin are compensated by the smaller actual source entropy.

## Exact ordinary moment matching

Let \(P_k(1)=1\) be the Legendre normalization, and put
\[
T_{a,J}(E)=\frac{2E/a-\alpha_j-v_j}{d(j^2)},
\qquad
\mu_{J,k}=\int_{|J|\le F\le b,\ F>0}
P_k(T_{a,J}(F))n_{a,J}(F)\,d\omega_J(F).
\tag{20}
\]
For source arguments, the elementary exterior bound
\( |P_k(T_{a,J}(F))|\le\rho_j(F/a)^k \)
and (11), (19) give
\[
\begin{aligned}
|\mu_{J,k}|
&\le1100a e^{4\pi\sqrt\kappa\,a}R_0^k
\int_{|J|}^{b}F\,d\omega_J(F)\\
&=1100a\sqrt{b^2-J^2}\,
e^{4\pi\sqrt\kappa\,a}R_0^k\\
&\le110a^2e^{4\pi\sqrt\kappa\,a}R_0^k.
\end{aligned}
\tag{21}
\]
For \(J=0\), the middle integral equals b. No estimate treats \(dF/F\) as a finite measure at the origin.

Define, on each source row,
\[
f_{a,J}(E)=-\frac1{a d(j^2)}
\sum_{k=0}^{L}(2k+1)\mu_{J,k}P_k(T_{a,J}(E)),
\]
\[
\boxed{r_{a,J}(E)=\sqrt{E^2-J^2}\,
f_{a,J}(E)\mathbf1_{I_{a,J}}(E),}
\tag{22}
\]
and set all other rows to zero. Thus \(r_{a,J}\,d\omega_J=f_{a,J}\,dE\), also on the scalar row, where the numerator multiplier is E. Legendre orthogonality on the row interval makes its reproducing kernel
\[
\frac1{a d(j^2)}\sum_{k=0}^{L}(2k+1)
P_k(T_{a,J}(E))P_k(T_{a,J}(F)).
\]
Polynomial reproduction, valid as an identity for every real F, proves (5) with the displayed negative sign. At fixed a, only finitely many rows occur and every shell is compactly away from its spin opening. Thus the output is Hilbert.

Since \(|P_k|\le1\) on the output interval, (13), (21) and \(\sum_{k=0}^L(2k+1)=(L+1)^2\) imply
\[
|r_{a,J}(E)|\le
660a^2(L+1)^2e^{4\pi\sqrt\kappa\,a}R_0^L.
\tag{23}
\]
Division by (14) proves (6). The norm is a maximum over disjoint rows, so no spin-count factor enters this bound.

## Exact rate certificate and scope

The rational square comparisons
\[
\sqrt{\alpha_0}>\frac{4473}{10000},\qquad
\sqrt\kappa<\frac{31623}{100000},\qquad
\pi>\frac{314159}{100000}
\]
give \(\Delta_0>1647/1000\). The displayed lower bound for \(\pi\) follows from Machin's formula using eight alternating terms for \(\arctan(1/5)\) and the upper bound \(\arctan(1/239)<1/239\).

At zero spin, \(w(0)=1250/249\). Comparing this with \((r+r^{-1})/2\) for \(r=825/83>1\) gives \(R_0<825/83\). The positive exponential partial sum of degree twelve at \(2297/1000\) exceeds \(825/83\). Therefore
\[
\log R_0<\frac{2297}{1000},\qquad
\boxed{\Delta_0-\frac7{10}\log R_0>
\frac{1647}{1000}-\frac7{10}\frac{2297}{1000}
=\frac{391}{10000}.}
\tag{24}
\]
The [exact checker](verify-spin-shell-cost.py) records these rational comparisons, the derivative constants and the geometric bounds in [its certificate](spin-shell-cost-certificate.json). It performs no source integration or numerical quadrature. The source identity, continuum monotonicity and polynomial reproduction are the analytic parts of the proof; a finite arithmetic certificate does not replace them. Reproduce the arithmetic from the repository root with

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-spin-shell-cost.py
```

There are \((2\lfloor a/10\rfloor+1)(L+1)=7a^2/50+O(a)\) independent ordinary moment conditions when \(L=\lfloor7a/10\rfloor\). Their Hilbert test family has one fewer dimension: the scalar constant test is an ordinary finite-mass equality, whereas every positive scalar power and each nonzero-row polynomial is a finite-band Hilbert test. In particular the scalar ordinary degree is L, with no halving. This construction does not add the scalar square-root row g, the inverse-response row, or any thermal union. It establishes exact moment matching and a relative reserve cost, without asserting a full-energy budget, a spatial field certificate, or a complete feasible spectrum.
