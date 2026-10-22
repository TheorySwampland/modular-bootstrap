# Edge obstruction for separate window channels and causal cutoffs

A positive nonzero edge trace cannot be repaired by a response whose negative part is bounded by the canonical density and whose entire window channel vanishes separately. An imaginary-frequency limit detects the mismatch: the source contributes one power of the large frequency more than canonical-bounded removal.

For the compact \(K^{98}\) causal-cutoff construction, there is a stronger local failure. Its translated atomic wavefronts force a negative inverse-square-root singularity on at least one strictly interior sheet whenever a nonzero edge trace is filled. The initialized density is finite at that interior point, so it cannot absorb this negative singularity. The resulting response also lies outside the band Hilbert space.

These conclusions do not give a no-go theorem for full tilted-window cancellation without separate channel vanishing. When support reaches a physical edge, the compact and entire components need not separate. Their endpoint coupling is a possible route outside the present construction.

The [entry](../ENTRY.md) was reread in full. The exact transform and distinction between its two channels are those of [integer-window-transform.md](integer-window-transform.md). The causal operator and its atomic Green components are those of [integer-window-repair.md](integer-window-repair.md). The curved cutoff is the one in [curved-window-reservoir.md](curved-window-reservoir.md). No old construction is modified here.

## Ordinary edge trace

Fix the charge and a shaped cutoff \(C\). On a nonzero integer row \(J\), put

$$
R_J=C-\frac{|J|}{2}>0,\qquad
\ell=R_J-R,\qquad
R=\sqrt{C^2-CE+J^2/4}.
\tag{1}
$$

The physical edge \(E=|J|\) is \(\ell=0\). The exact relation is

$$
E-|J|=\frac{\ell(2R_J-\ell)}{C}.
\tag{2}
$$

Thus the ordinary measure associated with a nonzero constant numerator trace has an expansion

$$
d\mu_J
=\left[A_J\ell^{-1/2}+O(\ell^{1/2})\right]d\ell,
\qquad A_J>0.
\tag{3}
$$

For example, an initialized numerator \(r_J(|J|+x)=T_J+O(x)\) with \(T_J<0\) produces a positive deficit of this form. The canonical numerator vanishes linearly at this edge. Consequently a measure bounded by a fixed charge-dependent multiple of the canonical density has ordinary edge density

$$
d\nu_J=O(\ell^{1/2})\,d\ell.
\tag{4}
$$

All constants in this note may depend on the fixed charge. A small but nonzero \(A_J\) is enough for the conclusions.

## The separate entire-channel obstruction

Let \(q=n+\frac32\), \(n=32\), and \(\lambda=4\pi\). The entire-channel transform is

$$
\mathcal T y(\xi)
=\sum_J\int
e^{i\xi J/2}
G_q\!\left(\frac{R^2(\lambda^2-\xi^2)}4\right)
dy_J(R),
\qquad G_q(w)={}_0F_1(;q;w).
\tag{5}
$$

Assume finite integer-row support and bounded energy support in the shaped physical band. For simplicity, assume the relevant supports have \(R\ge r_*>0\); this includes the source and donor fronts considered here. Compact support makes (5) entire in \(\xi\).

Suppose

$$
y=\mu-\nu+\pi,\qquad
\mu,\nu,\pi\ge0,\qquad
\mathcal T y\equiv0,
\tag{6}
$$

where \(\mu\) has a positive trace (3) on at least one nonzero row, and \(\nu\) is bounded by canonical density as in (4). The added positive measure \(\pi\) is otherwise unrestricted within the stated compact support.

Take a positive source row first, and evaluate \(\xi=-it\), \(t\to+\infty\). The kernel is positive. Uniformly for \(R\) in a compact positive interval,

$$
G_q\!\left(\frac{R^2(\lambda^2+t^2)}4\right)
=c_q\,t^{1/2-q}R^{1/2-q}
e^{tR}\left(1+O(t^{-1})\right),
\qquad c_q>0.
\tag{7}
$$

On a positive-spin edge, \(R+J/2=C-\ell\). Equations (3) and (7), followed by the elementary Laplace integral of \(\ell^{-1/2}\), give

$$
\mathcal T\mu(-it)
\ge c\,e^{Ct}t^{-q}(1+o(1)),
\qquad c>0.
\tag{8}
$$

Canonical-bounded removal contributes one lower power:

$$
\mathcal T\nu(-it)
=O(e^{Ct}t^{-q-1})
+O(e^{(C-\epsilon)t}\operatorname{poly}(t))
\tag{9}
$$

for a suitable decomposition into small edge neighborhoods and their compact complement. There are only finitely many rows. The contributions from \(\pi\) are nonnegative. Thus (8) cannot be canceled by (9), contradicting (6).

For a negative source row, use \(\xi=+it\); the exponent is then \(t(R-J/2)\), with the same conclusion. Therefore

$$
\boxed{
\text{A nonzero positive edge trace is incompatible with }
\mathcal T y=0
\text{ and canonical-bounded removal.}
}
\tag{10}
$$

The bound on removal may have an arbitrarily large finite charge-dependent constant. It still cannot compensate for the different power of \(t\).

The condition \(\mathcal T y=0\) is essential. Without an edge gap, exact cancellation of the complete normalized window does not by itself imply separate vanishing of the compact and entire channels. The compact term need not disappear on a real open interval near an endpoint of the tilt range. Thus (10) applies directly to the exact two-channel \(K\) family, but it is not a no-go theorem for unrestricted full-window cancellation.

Removal from an actual positive nonzero edge trace could also evade the canonical-bound hypothesis: such a donor has the same ordinary \(\ell^{-1/2}\) order as the source. Its availability and sign require an actual edge budget, not the canonical reserve estimate.

## Atomic propagation of the leading singularity

The concrete causal family has an additional obstruction even if one tries to use other edge traces. Let

$$
h=\frac12,\qquad N=98,\qquad M=R^{65},\qquad
K=S+S^{-1}-2\mathcal C_h.
\tag{11}
$$

The atomic part of the radial cosine gives

$$
K_0=S+S^{-1}-T_h-T_{-h}.
\tag{12}
$$

The remainder is a bounded compactly supported radial density. Here \(T_{\pm h}\) are radial translations. Similarly, each causal Green summand has a translated atom and a locally bounded Bessel density:
\[
H_l=\delta_l+
\mathbf1_{T>l}
\frac{\lambda l I_1(\lambda\sqrt{T^2-l^2})}
{\sqrt{T^2-l^2}}\,dT.
\]
Its density has a finite limit at \(T=l\).

Convolving \(\ell^{-1/2}\) with a bounded one-sided density gives \(O(\ell^{1/2})\) at the propagated front. Thus the leading inverse-square-root coefficients are transported only by the atomic parts \(K_0\) and the atomic part of \(G_N\). The interior Bessel terms cannot cancel a nonzero coefficient at that leading order.

Assume the source has finitely many expansions (3), with no other inverse-square-root singularities in the physical interior. Assume also that the cutoff has a one-sided trace at each relevant propagated sheet. Sharp canonical-height cutoffs, and smooth cutoffs, satisfy this condition. After the cutoff, assume compact support sufficiently far from \(R=0\) that the final finite stencil still lies at \(R>0\), as in the common-front construction.

## Discrete light-cone factorization

At a singular sheet introduce the nonnegative integer indices

$$
a=C-R+\frac J2,\qquad
b=C-R-\frac J2.
\tag{13}
$$

More precisely, the sheet \((a,b)\) means
\[
J=a-b,\qquad R=C-\frac{a+b}{2}-\epsilon,
\qquad \epsilon\downarrow0.
\]
Its leading ordinary density is proportional to \(\epsilon^{-1/2}\). The positive physical edge is \(b=0\), and the negative physical edge is \(a=0\). A sheet with \(a,b>0\) is strictly inside the physical region.

Let \(X,Y\) be formal variables for future null steps along these two coordinates. If \(D\) is the forward radial-time step of length \(h\), then

$$
K_0=-D^{-1}(1-DS)(1-DS^{-1}).
\tag{14}
$$

The two factors \(DS\) and \(DS^{-1}\) are precisely the null steps represented by \(X\) and \(Y\). Since \(N=98\) is even, the atomic causal inverse has generating series

$$
G_{0,N}(X,Y)
=\frac{(XY)^{49}}{(1-X)^{98}(1-Y)^{98}}.
\tag{15}
$$

This is the same binomial expansion obtained from the delayed atoms in the exact positive Green kernel.

Divide each source coefficient in (3) by \(R_J^{65}\), to account for \(M^{-1}\). Its finite edge polynomial is

$$
F(X,Y)=
\sum_{J>0}\alpha_J X^J+
\sum_{J<0}\alpha_J Y^{-J},
\qquad \alpha_J\ge0.
\tag{16}
$$

The scalar origin is not part of the source. Before applying the cutoff, the leading coefficient array of
\[
W=G_N*(M^{-1}\mu)
\]
is therefore given by \(G_{0,N}F\).

Multiplication by the cutoff retains a finite coefficient array. Call its polynomial \(V(X,Y)\). The causal delay implies that it is divisible by \((XY)^{49}\), so write
\[
V(X,Y)=(XY)^{49}Z(X,Y),
\]
where \(Z\) is a finite polynomial. The coefficients of \(Z\) include the cutoff's one-sided values; no derivative of the cutoff is used.

Now apply \(K^N\). At leading singular order only \(K_0^N\) contributes. Thus the \(R^{-65}\)-weighted coefficients of
\[
y=M K^N(\chi W)
\]
have the finite polynomial

$$
\boxed{
P(X,Y)=(1-X)^{98}(1-Y)^{98}Z(X,Y).
}
\tag{17}
$$

Consequently

$$
P(X,1)=P(1,Y)=0.
\tag{18}
$$

Writing \(P_{a,b}\) for its coefficients, each finite coefficient line has zero sum:

$$
\sum_b P_{a,b}=0,\qquad
\sum_a P_{a,b}=0.
\tag{19}
$$

The final physical support and the separation from \(R=0\) ensure that every nonzero coefficient in this calculation represents an admitted physical sheet. Multiplication back by \(R^{65}>0\) does not change its sign.

## A negative interior sheet is unavoidable

Suppose the repair actually fills a nonzero positive-spin edge trace on row \(J_s>0\). Source preservation implies
\[
P_{J_s,0}>0.
\]
The first identity in (19), at \(a=J_s\), then forces

$$
P_{J_s,b}<0
\quad\text{for at least one }b\ge1.
\tag{20}
$$

This sheet is strictly interior because both its indices are positive. The negative-spin case follows from the other line sum. Therefore

$$
\boxed{
\text{A compact causal cutoff preserving a positive nonzero edge trace}
\ \text{forces a negative interior }\epsilon^{-1/2}\text{ sheet.}
}
\tag{21}
$$

At such an interior point, the reference density is smooth and nonzero, and the initialized numerator is locally bounded, including at a direct-anchor or band boundary. The negative correction diverges as \(-c\epsilon^{-1/2}\), \(c>0\), and hence exceeds every available finite positive density in magnitude sufficiently close to the sheet. This is a pointwise positivity failure, regardless of how small the coefficient is as a function of the charge.

It also causes a Hilbert-space failure. At an interior point the reference measure is smooth and nonzero, so the square of this density has a logarithmically divergent integral. The ordinary finite-measure inverse still makes formal sense, but the response is not an admissible finite-energy Hilbert datum. Its interior singularity cannot be removed by the analytic induced density of that inverse.

A cutoff constant along one family of characteristics may eliminate selected atomic fronts. It cannot eliminate all interior fronts while preserving the source: (17)–(20) continue to apply to every compact cutoff with the stated traces. If a nonzero polynomial divisible by both factors in (17) were supported only on the two physical edges, evaluation at \(X=1\) and \(Y=1\) would force it to vanish entirely.

## Scope of the obstruction

The imaginary-frequency argument excludes canonical-bounded removal for any compact response with separately vanishing entire channel and a nonzero filled edge trace. The atomic argument is specific to the compact \(K^N\) causal family and is stronger there: preserving such a trace forces a negative interior singularity, even before estimating its exponential size.

Neither argument asserts that the specified initializer has a negative edge trace on a particular row. That sign is an actual initializer question. If all relevant deficit traces vanish, this inverse-square-root obstruction is absent and the existing interior-collar analysis may apply.

An extension to a nonzero edge trace must change a material feature of the construction. Possibilities include using the coupled full-window endpoint condition instead of separate channel vanishing, or replacing the compact causal cutoff by a mechanism with different edge transfer. The existing canonical reserve and fixed compact cutoff do not supply that extension.
