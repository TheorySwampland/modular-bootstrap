# Independent review of the growing angular grid

A separate reviewer checked the growing-grid construction in [angular-grid.md](angular-grid.md), focusing on points that do not follow from the fixed-observation theorem: uniform norm bounds in growing dimension, positivity of the actual angular-vacuum source, parity, and exact integer correction.

## Exponent and Fourier convention

The reviewer independently verified

\[
\frac{Y}{v_l^2}-\frac2{v_l}+\frac1v
=Y\left(\frac1{v_l}-\frac1Y\right)^2
+\frac{1-u^2-v^2}{v},
\]

which gives a strictly positive cold-primary exponent because \(U<\sqrt3/2\). The cold-vacuum exponent is exactly \(-2\pi a u^2/[v(u^2+v^2)]\); its physical phase remains in \(Q(Sw)\le4\). The central angular vacuum coordinate is \(Q(i/v)/v\).

Using physical per-sign weights \(D_l z_{l,J}/M\) and the unnormalized inverse Fourier transform gives the direct matrix \(G\otimes\mathrm{Id}\), with no extra factor of \(M\). For the cold part, the transform contributes a factor \(M\), and summing the \(LM\) columns gives the stated \(O(LM e^{-\delta a})\) row norm. These factors are retained in the proof.

## Positivity and real structure

The Gaussian angular-source sum can be made small compared with the positive central source by taking the coefficient in \(M\le c\sqrt a\) sufficiently small. The radial Gaussian row sum is small when the separation coefficient C is sufficiently large. Together with the exponentially small cold terms, this makes a positive real solution stable uniformly in L and M.

The preconditioned cold matrix is real: observation indices j and −j pair into conjugate terms. It commutes with simultaneous reflection of output and input spin indices, and the source is real and even. The unique solution is consequently real and even. Equal opposite-spin inputs can be rounded identically.

## Nonlinear correction

The direct Fourier-preconditioned nonlinear map remains exactly

\[
\sum_lG_{kl}\widehat z_{l,K}e^{-2\pi v_kx_{l,K}}.
\]

An energy displacement depends on the spectral column, not the observation angle, so angular orthogonality remains exact. This is the main reason the nonlinear estimates stay uniform as M grows.

The main Jacobian can alternatively be factored as

\[
-2\pi[(\operatorname{diag}(v_k)G)\otimes I_M]
\operatorname{diag}(\widehat z_{l,J}),
\]

which directly bounds its inverse using the radial Neumann inverse and the positive coefficient lower bound. The weighted diagonal-dominance argument in the note gives the same conclusion. Cold derivative terms add only bounded powers of the cold height and remain exponentially small times LM.

Direct Hessian row sums are bounded by a fixed constant times \(1+\|G-I\|_\infty\). Cold Hessian row sums have the same exponentially small factor as the cold matrix, with bounded extra powers and energy-shift factors. The uniform contraction argument is therefore valid. Its real even-spin subspace is preserved, so the corrected energies remain equal at opposite spins.

The stated conservative rounding residual \(O(LM^2e^{-4\pi a/U})\) is valid. A sharper bound is possible from \(\|A\|_\infty=O(1)\) and \(|\Delta z|\le(M/2)e^{-4\pi a/U}\), but is not needed for the theorem.

## Gap, cap, and scope

Bulk energies exceed \(a/U^2>4a/3\), while allowed spins have size \(O(\sqrt a)\). Purity and a unit exact gap \(\kappa a\), including \(\kappa=1\), survive the exponentially small corrections.

Adding the lower anchor layer \(\ell=1/T\) is valid after including it in the constants. The j=0 equation gives exact crossing at \(i/T\) and \(iT\). The canonical cap is strict because positive bulk mass lies above the gap; equality in its proof would require every primary to lie exactly at the gap.

The review approves a uniform result for the explicitly separated cyclic grid. It supplies neither arbitrary \(O(a)\)-sized observations nor arbitrarily fine observations at fixed a, and it does not establish full modularity or a κ existence bound. The reviewer made no file changes.
