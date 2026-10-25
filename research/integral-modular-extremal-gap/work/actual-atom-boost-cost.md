# Actual atom cost under narrow boost smoothing

There are actual canonical integer spectra for which the polynomial density constant of the complete restored-vacuum smoothing grows at least stretched exponentially as the boost support shrinks. If the boost support is exponentially narrow in the charge, this constant grows faster than every exponential in the charge. The same lower rate holds for every finite-energy source realizing the complete residual, if such a source exists.

The argument uses the literal critical-rate scalar packets in [infinite packet inclusion](infinite-packet-inclusion.md), the exact Lorentz action in [asymptotic transfer](asymptotic-transfer.md), and the full canonical MWK bounds in [Appendix D](../input/paper/appendices/D-global-estimates.tex). The [entry](../ENTRY.md) was read in full. The residual here is exactly the one estimated in [onset comparison](onset-comparison.md), equations (18)–(20); it includes the canonical restoration, the scalar threshold and the constant spectral contribution. No positive-energy part of that restoration is dropped.

## Actual input and complete residual

Fix

$$
0<\kappa\le .142351,\qquad K>\kappa,\qquad p>5,\qquad A>0.
\tag{AAB-1}
$$

For every sufficiently large charge parameter \(a\), the packet inclusion theorem supplies an actual positive integer primary spectrum \(Q_a\), with unit canonical vacuum and first shifted energy \(\kappa a\), containing scalar atoms

$$
d_n\delta_{(n,0)},\qquad
d_n\ge A n^{-p}e^{S_n},\qquad
S_n=4\pi\sqrt{an},\qquad
n\ge R_a^{\mathrm{pkt}}:=\lceil Ka\rceil+2.
\tag{AAB-2}
$$

One spectrum contains the entire infinite packet. It is not chosen anew for each boost width. The amplitude \(A\) and onset slope \(K\) are fixed uniformly in \(a\).

Write \(R_a\) for the canonical MWK primary reference, including its scalar threshold. Let \(w\) be any nonnegative even probability measure supported in \([-T,T]\), and let \(\mathcal L_w\) be the exact Lorentz averaging operator. Define

$$
h_{a,w}=\mathcal L_w(Q_a-R_a),\qquad
\zeta_{a,w}=R_a+h_{a,w}.
\tag{AAB-3}
$$

The difference before averaging is vacuum-free. Therefore \(\zeta_{a,w}\) is the exactly modular signed measure with the original canonical vacuum restored. Formula (AAB-3) retains the full subtraction \(-\mathcal L_wR_a\), not just the positive boost \(\mathcal L_wQ_a\). Evenness is consistent with the established smoothing convention; the interval estimates below only use positivity, normalization and the support restriction.

All interval masses below refer to the scalar row. Its reference measure is \(d\omega_0=dE/E\). For sufficiently large \(a\), uniformly for \(E\ge Ka\), the full MWK scalar numerator obeys

$$
|\rho_{R_a,0}(E)|
\le 2e^{4\pi\sqrt{aE}}+CaE e^{2\pi\sqrt{aE}}
\le 3e^{4\pi\sqrt{aE}}.
\tag{AAB-4}
$$

The first inequality combines the leading-density and complete remainder bounds in Appendix D. The second follows because \(CaE e^{-2\pi\sqrt{aE}}\to0\) uniformly on \(E\ge Ka\) as \(a\to\infty\). This controls every arithmetic denominator and both vacuum null factors. The threshold atom lies outside every interval used below.

## Interval excess after full restoration

For a given \(T\), choose

$$
n=n(T):=\left\lfloor
\left(\frac{A}{96eT}\right)^{1/p}
\right\rfloor.
\tag{AAB-5}
$$

Assume

$$
0<T\le\frac1{10},\qquad
n\ge\max\{R_a^{\mathrm{pkt}},2Ka\},\qquad
T\sqrt{an}\le\frac1{16\pi}.
\tag{AAB-6}
$$

These conditions hold at every fixed sufficiently large \(a\) once \(T\) is small enough. They also hold eventually for \(T=e^{-\tau a}\), for every fixed \(\tau>0\).

Set

$$
I=[ne^{-2T},ne^{2T}],\qquad
J=[ne^{-4T},ne^{4T}].
\tag{AAB-7}
$$

The exact scalar boost sends an atom at energy \(E\) to the two energies \(Ee^{\pm2t}\), with weights \(1/2\). Consequently all the boosted mass of the atom in (AAB-2) lies in \(I\), and every scalar preimage of \(I\) under a boost in the support of \(w\) lies in \(J\). Positivity and mass preservation give

$$
(\mathcal L_wQ_a)(I)\ge d_n,\qquad
|(\mathcal L_wR_a)(I)|\le |R_a|(J).
\tag{AAB-8}
$$

Since \(ne^{-4T}\ge2Ka e^{-.4}>Ka\), (AAB-4) applies throughout \(J\). Its logarithmic length is \(8T\), so

$$
|R_a|(J)
\le24T\exp(S_ne^{2T})
\le24eT e^{S_n}
\le\frac14d_n.
\tag{AAB-9}
$$

For the middle inequality, \(T\le.1\) gives \(e^{2T}-1\le3T\), and hence \(S_n(e^{2T}-1)\le12\pi T\sqrt{an}\le3/4<1\). The last inequality uses \(A n^{-p}\ge96eT\), which follows directly from the floor in (AAB-5).

It follows that

$$
\boxed{
h_{a,w}(I)\ge\frac34d_n,
\qquad
\zeta_{a,w}(I)\ge\frac12d_n.
}
\tag{AAB-10}
$$

The second bound uses \(|R_a|(I)\le|R_a|(J)\le d_n/4\). In particular, the complete canonical restoration cannot cancel the interval excess. No sign assumption on the MWK reference was needed.

## Necessary density constant

Suppose the scalar positive-energy part of \(h_{a,w}\) has an ordinary density \(r_{a,w}(E)\) satisfying the envelope used in onset comparison,

$$
|r_{a,w}(E)|\le C_{a,w}(1+E)^{-1/2},\qquad E>0.
\tag{AAB-11}
$$

This is a density relative to \(dE\), distinct from the numerator in (AAB-4). If no such finite constant exists, the following lower bound is interpreted as automatic. Integrating the envelope over \(I\) gives

$$
\int_I |r_{a,w}(E)|\,dE
\le C_{a,w}\int_I E^{-1/2}\,dE
=4C_{a,w}\sqrt n\sinh T
\le6C_{a,w}T\sqrt n.
\tag{AAB-12}
$$

Combining with (AAB-10),

$$
\boxed{
C_{a,w}\ge\frac{d_n}{8T\sqrt n}
\ge12e\,n^{-1/2}e^{4\pi\sqrt{an}}.
}
\tag{AAB-13}
$$

This applies to every probability profile with the stated support, including the adapted smooth profile of onset comparison. It therefore supplies a necessary divergence as the support shrinks, rather than merely a loss in the known upper estimate \(\operatorname{poly}(a,T^{-1})e^{Ca/T}\).

At a fixed sufficiently large charge, for any family \(w_T\) with these supports,

$$
\liminf_{T\downarrow0}
T^{1/(2p)}\log C_{a,w_T}
\ge
4\pi\sqrt a\left(\frac{A}{96e}\right)^{1/(2p)}.
\tag{AAB-14}
$$

For the same actual input family and \(T(a)=e^{-\tau a}\),

$$
\boxed{
\liminf_{a\to\infty}
\frac{\log C_{a,w_a}}{\sqrt a\,e^{\tau a/(2p)}}
\ge4\pi\left(\frac{A}{96e}\right)^{1/(2p)}.
}
\tag{AAB-15}
$$

In particular, \(a^{-1}\log C_{a,w_a}\to+\infty\). Since \(p>5\) is arbitrary, the power \(1/(2p)\) in the fixed-charge bound can approach \(1/10\) from below. No sharp power is asserted.

## Conditional energy cost

The density estimate alone is not a claim that the residual has a finite-energy ordinary source representation. A source-independent interval observation gives the correct conditional implication.

Use the accepted positive form \(\mathcal Q\) for \(P=I+R\). For compact ordinary sources it is defined by restriction to any rectangular band containing their supports. Positivity and the bound

$$
P_B\ge0,\qquad \|P_B\|\le CB^3\quad(B\ge2)
\tag{AAB-16}
$$

are recalled in [shaped inversion](shaped-inverse.md), equation (3). The consistent form extends to the completion of compact ordinary sources in its energy seminorm.

Let \(v\) be an admitted finite-energy source in this form domain, and assume its complete positive-energy response realizes \(h_{a,w}\) on the scalar interval \(I\). For the bound below it is enough to assume the resulting identity for the scalar indicator \(u=\mathbf1_I\):

$$
\mathcal Q(u,v)=h_{a,w}(I).
\tag{AAB-17}
$$

This explicit realization premise is the only connection being made between the smoothing and a source. Threshold distributions are outside \(I\). The indicator is supported below energy \(2n\), and \(\|u\|_{L^2(d\omega)}^2=4T\). Thus

$$
\mathcal Q(u)
\le \|P_{2n}\|\,4T
\le Cn^3T.
\tag{AAB-18}
$$

Positive-form Cauchy–Schwarz and (AAB-10) now imply

$$
\boxed{
\sqrt{\mathcal Q(v)}
\ge c\,\frac{d_n}{n^{3/2}\sqrt T}
\ge cA\,n^{-p-3/2}T^{-1/2}e^{4\pi\sqrt{an}}.
}
\tag{AAB-19}
$$

The constant is independent of the support cutoff of \(v\). For compact \(v\), both sources may first be embedded into any common larger band to apply Cauchy–Schwarz; (AAB-18) still uses only the support of the test \(u\). The extension to the form completion follows by continuity. It does not use an operator norm with the source's possibly much larger cutoff.

Consequently the limits (AAB-14) and (AAB-15) hold with \(C_{a,w}\) replaced by \(\sqrt{\mathcal Q(v)}\), whenever the realization premise holds for the family in question. Indeed the logarithm of the prefactor in (AAB-19) is only \(O(\log(1/T))\) at fixed charge, and \(O(a)\) when \(T=e^{-\tau a}\).

## Scope

The theorem excludes a uniform global residual-density budget of size \(e^{O(a)}\) for exponentially narrow compact boost support, even on this actual canonical integer input family. It also excludes a global source-energy budget of that size for any source realizing the complete residual as in (AAB-17). The conclusion is compatible with the larger established upper bound and does not prove that every smoothing admits such a source.

The selected observation energy satisfies \(n\asymp T^{-1/p}\), which is exponentially larger than \(a\) when \(T=e^{-\tau a}\). The result therefore does not obstruct a construction that truncates or modifies the input before smoothing, controls only a finite observation band, or uses a different completion. It does not treat a probability profile with a substantially larger support and very small variance. It does not prove a lower onset for positivity of \(\zeta_{a,w}\), and it does not rule out an arbitrary canonical tail transplant.

Validation checked the exact boost support and mass, the full MWK remainder, the uniform packet amplitude and onset, the interval constants, and the distinction between ordinary density and numerator density. A separate helper checked the interval calculation and the conditional positive-form argument against the cited local sources.
