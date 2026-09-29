# Moving-temperature separation under the self-dual cap

Date: 2026-09-29. This extension of the [window countermodel](PROOF.md) addresses the precise moving temperatures in the [positive odd-spin Laplace test](../parity/REPORT.md). All spectra here are positive integer, pure, locally finite and thermally convergent. They can retain the exact gap, self-dual cap and first self-dual derivative identity through the scalar completion already proved there. They are **not modular spectra**.

Write \(k=A\pi^2>0\), fix \(\gamma=3/2\), and set

\[
\sigma=\frac{\gamma^2k}{4}=\frac{9k}{16}.
\]

Keep the common background \(m_J=\lfloor e^{4\pi\sqrt{AJ}}\rfloor\) at \(y=J^{-1/2}\), and the odd packet multiplicity \(n_J=\lfloor e^{\gamma\pi\sqrt{AJ}}\rfloor\), in both spin orientations. Replace the inside packet by

\[
y_J^-=e^{-J},\qquad y_J^+=2w_J,
\qquad w_J=\frac{e^{-2\pi\sqrt{AJ}}}{8\pi^2}.
\tag{1}
\]

Choose the common onset sufficiently large that \(e^{-J}<w_J/2\). All structural conclusions and the exact scalar completion in the main proof remain valid. In particular the moving-window count difference is still \(n_J\). The fixed-spin transform difference satisfies

\[
0\le L_J^-(s)-L_J^+(s)
\le2s n_Jw_J
\le\frac{s}{4\pi^2}e^{-(2-\gamma)\pi\sqrt{AJ}},
\qquad s\ge0.
\tag{2}
\]

Its fixed-order \(s\)-derivatives also tend to zero by the same bound on powers of \(y\) used in the main proof. The difference consequently retains the smooth fixed-\(s\) hot-boundary property.

## Positive filtered sum

Use independent inverse temperatures, write \(x_\alpha=h_\alpha-A\) and \(y_\alpha=\bar h_\alpha-A\), and define

\[
T(u,v)=\sum_\alpha d_\alpha e^{-ux_\alpha-vy_\alpha},
\qquad
O_2(u,v)=\sum_{J_\alpha\text{ odd}}
(J_\alpha^2-1)d_\alpha e^{-ux_\alpha-vy_\alpha}.
\tag{3}
\]

The operator \((\partial_u-\partial_v)^2-1\) gives the displayed nonnegative weight on the odd-spin projection. The scalar pin and compensator have spin zero and make no contribution to \(O_2\).

Fix any \(\lambda>0\), take \(u\to0^+\), and set \(v=e^{\lambda/u}\). Choose an odd integer

\[
J(u)=\frac{\sigma}{u^2}+O(1).
\]

This spin eventually exceeds the fixed onset. Its inside-packet contribution to \(T\) is

\[
n_{J(u)}e^{-uJ(u)-(u+v)e^{-J(u)}}.
\]

Here

\[
\log n_{J(u)}=\frac{2\sigma}{u}+O(u)+o(1),\qquad
uJ(u)=\frac{\sigma}{u}+O(u),
\]

and \((u+e^{\lambda/u})e^{-J(u)}\to0\). Thus this single atom has contribution \((1+o(1))e^{\sigma/u}\), proving

\[
\boxed{
O_2^-(u,e^{\lambda/u})
\ge(\sigma^2+o(1))u^{-4}e^{\sigma/u}.}
\tag{4}
\]

No saddle approximation or exchange of a sum and limit is needed for this lower bound. Every other summand in \(O_2^-\) is nonnegative. A fixed nonzero polynomial filter nonnegative on odd integers has even degree and positive leading coefficient, so the same argument retains \(e^{\sigma/u}\), with only its power of \(u\) changed.

## Outside spectrum

For the chosen \(\gamma=3/2\), if \(\lambda>3k\), the entire outside filtered sum instead satisfies

\[
\boxed{O_2^+(u,e^{\lambda/u})\longrightarrow0.}
\tag{5}
\]

Here is a direct bound. Choose \(r_0\) with

\[
\gamma\pi\sqrt A<r_0<\frac{\lambda}{2\pi\sqrt A},
\]

which is possible because \(\lambda>2\gamma k=3k\). Split the positive-spin packet at \(J=r_0^2/u^2\). Below the split,

\[
2vw_J\ge\frac1{4\pi^2}
\exp\left(\frac{\lambda-2\pi\sqrt A\,r_0}{u}\right).
\]

There are \(O(u^{-2})\) terms, their \(J^2\) weights are \(O(u^{-4})\), and \(n_J\le e^{\gamma\pi\sqrt A\,r_0/u}\). The displayed suppression therefore makes their total tend to zero faster than \(e^{-C/u}\) for every fixed \(C>0\).

Above the split, put \(\alpha=1-\gamma\pi\sqrt A/r_0>0\). Then

\[
-uJ+\gamma\pi\sqrt{AJ}\le-\alpha uJ.
\]

Discarding the nonpositive twist exponent gives a geometric-moment tail

\[
\sum_{J\ge r_0^2/u^2}J^2e^{-\alpha uJ}
=O(u^{-5})e^{-\alpha r_0^2/u},
\]

which also tends to zero.

The common positive-spin background tends to zero even after the \(J^2\) weight. Split it at \(J=v\). For \(J\le v\), its twist factor is at most \(e^{-\sqrt v}\), and its spin weight is at most \(v^2\). The elementary inequality

\[
4\pi\sqrt{AJ}\le\frac{uJ}{2}+\frac{8k}{u}
\]

bounds its remaining thermal sum by \(e^{8k/u}/(1-e^{-u/2})\). Thus this part is at most \(v^2e^{-\sqrt v}e^{8k/u}/(1-e^{-u/2})\to0\). For \(J>v\), eventually \(4\pi\sqrt{AJ}\le uJ/2\), and the tail \(\sum_{J>v}J^2e^{-uJ/2}\) tends to zero. Every reflected negative-spin contribution has the stronger factor \(e^{-vJ}\); the same subexponential multiplicities and polynomial weights give a vanishing geometric tail. This proves (5).

## Relation to the vacuum sign

The independently derived odd-spin filtered vacuum term in [the parity note](../parity/REPORT.md#negative-transformed-vacuum) has, for \(\lambda>3k\), magnitude

\[
N_{A,\lambda}(u)
=\pi k^2u^{-9/2}e^{(k-\lambda/2)/u}\longrightarrow0.
\]

The ratio of the inside lower bound (4) to this scale diverges, since

\[
\frac{(\sigma^2+o(1))u^{-4}e^{\sigma/u}}
{N_{A,\lambda}(u)}
=\left(\frac{\sigma^2}{\pi k^2}+o(1)\right)
u^{1/2}\exp\left(\frac{\sigma-k+\lambda/2}{u}\right)
\longrightarrow\infty.
\]

These two capped spectra therefore have vanishing fixed-\(s\) transform differences and identical broad-window logarithmic counts, while their positive filtered sums differ radically at the exact temperatures used by the angular test. The self-dual cap and first derivative relation cannot supply a small moving-temperature bound on their own. For an actual modular spectrum, the equality between the positive sum, transformed vacuum and transformed remainder is additional information; this construction asserts neither that equality nor any value of the actual modular remainder. It leaves open sharper control using the complete modular equations.
