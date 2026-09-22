# Independent review of augmented threshold capacity

Date: 2026-09-23. Scope: equations (1)–(20) of [augmented-threshold-capacity.md](../output/augmented-threshold-capacity.md), together with its domain, attainment, and quantitative-scope claims. Verdict: accepted under the explicitly inherited canonical-kernel, positive-compression, inverse, and ordinary-threshold premises. No numerical inverse or spectrum certificate is asserted. A second independent derivation checked the Bessel growth argument and equations (12)–(20).

## Kernel domain and independence

The decomposition \(u_C=c-v\), \(v=P_C^{-1}h\in\mathcal H_C\), proves both weighted integrability statements in (4). The scalar constant is integrable against \(\sqrt E\,dE/E\) and \(E\,dE/E\); the remaining compact rows have finite reference mass. For the Hilbert part, Cauchy–Schwarz uses the finite moments \(\int E\,d\omega\) and \(\int E^2\,d\omega\). Thus the integral in (5) is meaningful even though neither Hilbert membership nor finite ordinary mass holds for \(u_C\) itself. Symmetry identifies the smoothed row with the absolutely convergent integral \(h=\mathcal R_Cc\), and \(P_Cv=h\) then proves \(\mathcal R_Cu_C=v\).

The cited [global inverse input](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md), (GI5), explicitly assumes only that the input energy is at most the fixed band bound and that both energies are physical. It does not bound the output energy. Taking that band bound to be \(2C\) proves (6) for every physical scalar output \(e>0\). The supplementary scalar estimate \(|Q_{0J}(e,E)|\le130eE\), combined with the rank term and (4), also gives \(U_C(e)=O_C(1+e)\), which independently suffices for the growth contradiction.

The scalar central coefficient vanishes. The higher kernel's entire series in output energy has a compact-disk majorant proportional to the input energy, so (4) justifies normal convergence after integration. Consequently (7) retains precisely one possible odd term in \(z=\sqrt e\): \(-12M_Cz\), while \(A_C(0)=-1\).

Equality almost everywhere on a positive-length scalar interval first becomes pointwise equality by continuity, then becomes an identity of entire functions in \(z\). Its odd part forces \(M_C=0\); evaluation at zero forces the proposed finite window combination to be nonzero. For its largest nonzero index \(m\), the exact continuations in (10) and the fixed-order asymptotic yield (11). Every lower-index term has strictly smaller growth. Along the stated sequence \(t_k\), the leading cosine is one and the magnitude grows like a nonzero constant times \(t_k^{m-1/2}\), contradicting either the sharp \(O(t_k)\) bound or the supplementary \(O(t_k^2)\) bound. The connection identity and asymptotic were checked against [DLMF 10.27.6](https://dlmf.nist.gov/10.27.E6) and [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3), accessed on 2026-09-23.

This proves strict independence for each fixed finite family. The draft correctly distinguishes the entire continuation of the interior formula from the different physical exterior window. It does not exchange the large-energy limit with a growing-order or large-cutoff limit.

## Capacity and target

The shell weight is positive and bounded on a finite interval away from zero. Finite dimensionality and strict independence therefore give a strictly positive weighted \(L^1\) distance and an attained best approximation in (12). The residual is real analytic on a neighborhood of the closed shell and is not identically zero, so it has finitely many zeros there. Dominated convergence permits differentiation of the objective in every thermal direction; the resulting sign orthogonality proves all moment constraints and the threshold value of (14). Weighted Hölder supplies the matching lower bound in (13). This also establishes the exact additional-amplitude criterion (15).

The angular condition survives because its scalar row vanishes identically. Independence on the three-row region follows by restricting a relation first to the scalar row, then to a row where the angular function is nonzero. The draft preserves the sufficiently-large-\(a\) qualification of the latter assertion.

For (16), \(x=1-4E/a\) gives \(dE/E=-dx/(1-x)\); reversing limits leaves exactly the weight \(H/(1-x)\). The positive Schur complement is the squared norm of the orthogonal residual of \(k_u\). Its pairing with each thermal row vanishes, its pairing with \(k_u\) equals \(\delta_u\), and the claimed threshold and \(L^2\) norm follow. No thermal-module derivative estimate is available for this new row without an additional proof, as the draft states.

Every individual value-one window has value one at energy zero, so the common thermal target is \(\mathcal L_{a,s}(f)=-\langle f,n_a\rangle-sf(0)\). Hence

\[
d-\mathcal L_{a,s}(f_*)
=s[1+f_*(0)]-\langle u_C-f_*,n_a\rangle.
\]

This verifies the new endpoint term and sign in (17), with the actual all-spin source retained. The two lower directions and the decomposition displayed in the draft give exactly the constants in (18). Hahn–Banach represents the finite-dimensional target functional by a bounded relative output, so the dual norm is the attained optimal scalar cost.

## Energy and scope

Every correction in (13) annihilates the physical \(w_{32,C}\) on its support. Therefore the exact inequality in [riesz-threshold.md](../output/riesz-threshold.md), (7), applies directly and proves (19); zero ordinary energy pushforward is unnecessary. The bounded shell correction is an ordinary Hilbert numerator, and the inverse operator norm proves (20). In fact its Hilbert norm equals \(|e|\|H_{a,0}\|_2/\Delta^+_{N,a}\).

The theorem gives finite-parameter compatibility with an attained, finite reserve cost. It does not bound the normalized defect in (17), produce certified values of the inverse row, prove an affordable full energy, or establish a new feasible \(\kappa\).

Two wording clarifications arose during review and have both been incorporated: the interval in (8) has positive length, and the condition in (13) explicitly requires \(q=0\) almost everywhere outside the open shell. Assigning zero endpoint values does not remove those endpoints from the standard closed essential support. These clarifications do not change the construction or any quantitative formula. No outstanding mathematical correction remains.
