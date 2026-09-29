# Conjecture C — Pro research round 21

**Recorded:** 12 September 2026 (Asia/Shanghai).  
**Source:** [Updated public Pro conversation](https://chatgpt.com/share/6aa1eb75-f620-83ee-b59f-9b853359e9b6), assistant message b00b5536-7200-4bdd-970d-5702a0349efc, after user message cd8e0a6f-6a15-4f8c-ab2c-bdf41bf96c1e and the [round 21 prompt](round-21-prompt.md). Title: “A uniform 0.116837c bound; Conjecture C remains unresolved.”  
**Status:** Pro reports a stronger uniform coefficient **0.116837**, and a new necessary relative-root condition for positive-center, positive-strength quadratic mixtures using the horizontal vacuum-contour method near BTZ. **The complete gap theorem remains outside our independent audit. Conjecture C is unresolved.**

**Subsequent development:** [Round 22](round-22.md) closes the relative-root-pinching and negative-center escapes for the specified globally dominant horizontal-saddle method when t<=1/4. It uses an entire-loop maximum principle rather than the half-turn comparison. The reported 0.116837 coefficient is unchanged.

The full public reply was read with formulas preserved. Its research-file labels exposed no downloadable attachment links; only HMR and DLMF citations were hyperlinks. No Pro attachment was retrieved or executed. Our separately reconstructed [checks](round-21-checks.py) completed with exit code 0 and saved [their actual output](round-21-checks.json). They include uniform product estimates for the new structural argument, beyond numerical examples, but do not reconstruct the inherited joint complex contour covers or the full kernel/swapping proof.

## 1. New bound and how it was obtained

The reported statement is

$$
\exists C_*<\infty\quad\forall\text{ real }c\ge C_*\quad\forall Z\in\mathcal T_c:
\qquad \Delta_1(Z)<\frac{116837}{10^6}c=0.116837c.
\tag{1}
$$

Keep c_L=c_R=c, and Delta_1 over all spins. The argument is claimed for the larger positive thermal-measure class with the unique complete Virasoro vacuum. No discreteness, integer spin, integer nonvacuum multiplicity, or extra full angular modular crossing enters this new gap exclusion.

The coefficient improves by 0.000043 from round 20's reported 0.11688. The published comparison remains the particular HMR Virasoro coefficient 0.117600781342389937... in [section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3), not a claim about the best result in all subsequent literature. No sufficient numerical C_* is evaluated; c>=10^24 only controls rounding.

The successful construction uses the same six shapes as round 20. Explorations of larger libraries did not yield a newly certified contour. Instead, Pro quantifies the remaining margin in the existing joint certificate and proves that a common increase of strengths up to 7 percent is allowed.

## 2. Exact scaling of the inherited joint certificate

The base data remain

| l | J_l | B_l | n_l |
|---|---|---|---|
| 1 | 21000 | 6000 | 11692/10^9 |
| 2 | 21000 | 16000 | 231413/10^9 |
| 3 | 23000 | 2500 | 121173/10^9 |
| 4 | 23000 | 6000 | 46115/10^9 |
| 5 | 23000 | 10000 | 197463/10^9 |
| 6 | 25000 | 2500 | 57864/10^9 |

Their sum is N_0=16643/25000000. These are kernel strengths and shape parameters, not degeneracies and spins.

The inherited independent box is 0.999n_l<=u_l<=1.001n_l. Its joint normalized log-modulus bounds are sum_l u_l G_l<=1.9 on 0<r<=1/128 and sum_l u_l G_l<=1 on 0.1355<=r<=0.137, in both cases for the complete angular interval. Pro reports rerunning the full interval covers and analytic tails. Our reconstruction does not rerun these covers.

Set nu_l=L u_l with 1<=L<=107/100. Linearity of the shape cost and retention of the full odd-theta exponent 2c+48sum m_l give

$$
2+48L\sum_lu_l-1.9L
\ge\frac{180810597}{156250000000}
=0.0011571878208>1/1000.
\tag{2}
$$

We independently verify this exact rational margin. Thus the primary damping weakens to exp[-c r(1+r)^(-2)(1-cos theta)/1000]. On the vacuum domain, 2+48sum nu_l-L>=0.93 and r/(1+r)^2>0.1 imply damping exp[-c(1-cos theta)/12]. The complete vacuum's (1-q)^2 factor remains compatible with these bounds.

The new family scalings are L_1=5349/5000, L_2=10699/10000, L_3=107/100, and the common mixing parameter is gamma=113703/10^7. As before,

$$
m_{il}=\lceil cL_i n_l\rceil,\quad M_i=\sum_lm_{il},\quad
b_i(z)=s^{-2M_i}\prod_l[(j(z)-J_l)^2+B_l^2]^{m_{il}},
$$

where s=z(1-z), j(z)=256(1-s)^3/s^2, and t(z)=K(1-z)/K(z). Both HMR kernels are multiplied by b_i(256s)^(-kappa), with auxiliary d_(ik)=c/8+3M_i+3kappa/2. Physical c stays unchanged. There are three families, each with the two complementary channels kappa=0,1.

Our checks divide the independent rounding boxes [L_i n_l,L_i n_l+10^-24] by the fixed L_i and verify containment in the original u box. This also covers the top scaling L_3=1.07 without requiring rounded nu_l/n_l<=1.07.

## 3. Recomputed real estimates, geometry, and cycle

The mixed real-piece expression P obeys the exact scaling identity P_(Lu)=1+L(P_u-1). The inherited P_u>0.3141 therefore yields

$$P_{Lu}>0.266087>1/4.$$

This implication is independently checked; the inherited full-domain 0.3141 bound is not reconstructed here.

The complete-vacuum real estimate is recomputed on 0<z<=0.894. With F_nu=sum_l nu_l[log((j-J_l)^2+B_l^2)-2log s] and

$$
\Psi_{\mu,\nu}=-\tfrac1{12}\log(256s)-2\pi(\mu-1/12)t(z)+F_\nu,
$$

the bound is now Psi_(0,nu)+(1/4+6sum nu_l)log z<0.061. Our independent 300-cell argument reproduces the maximum upper enclosure

$$[0.0601498367165871216710,\ 0.0601498367165871216711].$$

The earlier 0.06 estimate is not claimed for this larger strength domain.

At z_b=21334703/200000000, Pro reports

| Family | Vacuum stationary point | Upper bound for M_i(z_b) | Lower vacuum phase |
|---|---|---|---|
| 1 | 0.893320193023036571149... | 0.116836999816975101712 | 0.08206383138023760630 |
| 2 | 0.893320633537233294873... | 0.116836891238787188435 | 0.08206535250837382747 |
| 3 | 0.893321073998519580668... | 0.116836782660599275159 | 0.08206687363556077775 |

We independently enclose the selected stationary roots over the full rounding boxes, verify M_i(z_b)<0.116837, both mixing sign margins above 1/5000000, phases above 0.082, and the primary/vacuum nome domains.

The three-family cycle uses w_1=601425843/50000000000000, w_2=601425843/10^14, w_3=0. Our reconstructed gains have a sum in

$$[5.537248254374709,\ 5.537248258836293]\times10^{-7},$$

and all weighted margins exceed 1.8e-7. The 3->1 donor uses a fixed rational high-energy probe. The report combines these with fixed endpoint-layer contours and the complementary high-energy formula to claim positive action for every real Delta>=0.116837c.

The changed normalization arithmetic is independently checked:

$$25\log10\,(1.07\cdot1.001N_0)-0.082
=-0.0409545371797492156230\ldots<-1/25.$$

The reported normalized finite-contour variation therefore remains O(sqrt(c)exp(-c/25)). The exact complete vacuum F_0-2F_1+F_2 is used for normalization. The full fixed-compact uniform Barnes-kernel argument and spectral swapping proof retain their prior audit qualifications; this round does not establish them by numerical sampling.

## 4. New structural theorem: a relative root must approach the vacuum j value

This result concerns arbitrary finite quadratic mixtures with **positive strengths, nonnegative centers and positive widths**:

$$
F(z)=\sum_l\nu_l[\log((j(z)-J_l)^2+B_l^2)-2\log s],
\qquad\nu_l>0,\quad J_l\ge0,\quad B_l>0.
$$

Let v>1/2 be a real vacuum stationary point with t=t(v)<=1/20. Put j_0=j(v), N=sum_l nu_l, and

$$
\delta=\min_l\frac{\sqrt{(J_l-j_0)^2+B_l^2}}{j_0},\qquad
C_\delta=2\delta\log(1+2/\delta),
$$

$$b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}>\frac1{25}.$$

The roots are J_l +/- iB_l in the j-plane. Delta here is a **relative distance**, not an absolute root separation, physical spin, or spectral gap.

At the explicit point tau_*=t^2/2+it on the same horizontal contour, the report proves

$$
\Re\Psi_0(\tau_*)-\Psi_0(it)
\ge[\tfrac25 C_\delta-7t](N+b_v).
\tag{3}
$$

Consequently, for x=0 to remain a global maximum of the leading vacuum modulus, a necessary condition is

$$
\boxed{2\delta\log(1+2/\delta)\le\frac{35}{2}t.}
\tag{4}
$$

Unlike the previous bounded-center restriction, the constants do not depend on how many shapes are present or on a bound for their centers, widths or strengths. The price is its specified near-BTZ domain and the nonnegative-center hypothesis.

### Proof and independent review

**Stationarity.** With A_s=(2+s)/(1-s) and a_l=j_0(J_l-j_0)/[(J_l-j_0)^2+B_l^2], exact differentiation gives

$$A_s\sum_l\nu_l a_l=N+b_v.$$

We independently verify this identity symbolically. On t<=1/20, small-nome estimates imply v>=19/20. Using K(v)=K(1-v)/t>=pi/(2t), our conservative rational bounds are b_v>=179/4320>1/25 and A_s<=273/127<5/2.

**Scalar inequality.** For u,b>=0 and (u-1)^2+b^2>=delta^2,

$$
\log\frac{(1+u)^2+b^2}{(1-u)^2+b^2}
\ge C_\delta\frac{u-1}{(u-1)^2+b^2}.
\tag{5}
$$

Our independent review confirms the proof. For u<=1, the left side is nonnegative and the right side nonpositive. For u>1, set x=u-1 and D=x^2+b^2. The ratio to x/D is (D/x)log(1+4(x+1)/D), increasing with D. The derivative sign follows from log(1+y)>y/(1+y). At D=max(x^2,delta^2), the x>=delta branch is 2x log(1+2/x), increasing with x. The x<=delta branch is (delta^2/x)log(1+4(x+1)/delta^2), decreasing with x: its logarithm exceeds 4x/(delta^2+4x+4). Both attain their minimum at x=delta.

**Half-turn comparison.** Exactly,

$$
-1/\tau_*=-\frac1{2(1+t^2/4)}+\frac{i}{t(1+t^2/4)}.
$$

Thus the dominant large-j term is approximately reversed in sign relative to j_0. The required uniform estimates are

$$
\left|\log\frac{|s(\tau_*)|}{s(v)}\right|\le t,
\qquad |j(\tau_*)/j_0+1|\le2t.
\tag{6}
$$

We independently reconstruct these estimates using [Jacobi's theta products, DLMF 20.5.2–20.5.4](https://dlmf.nist.gov/20.5), the standard E_4 series and discriminant product, and explicit bounds for their entire sums. For x=|w|<=1/1000, the product for s/(16w) gives

$$
|\log(s/(16w))|/x
\le\frac{8x}{(1-x^2)^2}+\frac{24}{(1-x)(1-x^2)}<32.
$$

With q=x^2 and e=240q(1+4q+q^2)/(1-q)^5<1, the j product gives

$$|\log(w^2j)|/q\le3(e/q)/(1-e)+24/(1-q)^2<2000.$$

The independent rational upper coefficients at the endpoint are approximately 24.03205 and 744.17938. These control the whole infinite products, not finite truncations.

Let w_0=exp(-pi/t) and w_*=exp(pi i(-1/tau_*)). The ratio |w_*|/t is increasing on this t interval and is below 1e-20 even at t=1/20. Its derivative sign follows from pi>t(1+t^2/4)^2. The product estimates then bound the first error in (6) by (pi/4+64e-20)t<t. For the second, the logarithm of -j(tau_*)/j_0 has modulus at most a t, with a=pi/2+2e-38; a exp(a/20)<1.700<2. This proves (6) uniformly throughout 0<t<=1/20.

At exactly j=-j_0, the log change in each quadratic factor is the left side of (5), with u=J_l/j_0 and b=B_l/j_0. Because J_l>=0, each distance from -j_0 to J_l +/- iB_l is at least j_0. Moving by the error in (6) costs at most -2log(1-2t)<5t per shape. The two powers of s add at most 2Nt, and the physical phase adds t/12. Combining these with the stationary identity and A_s<5/2 yields (3). The final comparison uses 7b_v>1/12.

This gives an independently reviewed analytic proof of the scoped structural inequality, with independently checked uniform constants. It is distinct from the incomplete audit of the reported gap theorem.

### Consequences and boundaries

If delta>=1/2 and t<=1/20, our conservative lower bound for (3) is

$$[0.0117510065989456059936,\ 0.0117510065989456059937]>29/2500.$$

The leading vacuum modulus therefore cannot have its global maximum at the real saddle in that regime.

For t->0, condition (4) forces

$$\delta=O(t/\log(1/t)).$$

With reflected excess epsilon=t^2/12, this is delta=O(sqrt(epsilon)/log(1/epsilon)). Together with round 20's J_max>exp(2pi/t), this requires both rapidly growing centers and a root approaching j_0 **in relative distance**. The same shape need not realize both necessary conditions. Neither condition is sufficient for a valid gap functional.

The theorem applies to t<=1/20, hence reflected excess at most 1/4800, much nearer BTZ than the currently reported coefficient. It does not show that the present 0.116837 construction is already at this obstruction. Absolute root distances and widths need not tend to zero.

It is a necessary condition for this leading horizontal-contour maximum, not proof of a negative exact signed action, a spectral counterexample, or a lower bound on the thermal optimum. Negative centers, signed strengths, other kernels, other contours and arguments using signed cancellations are outside its scope. Parameters may be fixed for each epsilon before c is taken large; no unproved moving-contour asymptotic is used.

Our separate 220- and 300-digit example uses t=1/20, J=1.5j_0, B=0.5j_0 and a positive strength chosen to solve stationarity. It has delta=1/sqrt(2), actual phase gain about 0.09737235085, and the theorem's lower bound about 0.03394663786. These numerical examples are not substituted for the uniform proof above.

## 5. Other attempts, verification provenance and assessment

Pro tested a 98-shape positive-center library with centers from 18000 to 220000 at v=0.895, 0.898, 0.9 and 0.905. Completed training problems had negative margins; denser scans found positive off-axis gains. Later targets did not finish. These are numerical failures of that library and search, not impossibility theorems.

A library allowing zero and negative centers was also tested. At v=0.893 a completed refinement passed a dense-grid diagnostic but gave no improved coefficient or interval certificate. At v=0.895 an initially favorable training margin failed the independent scan; the next refinement was interrupted. Negative centers are a real change of hypothesis relative to the structural theorem, not an established successful escape.

The bound refinement uses existing analytic room rather than a newly certified larger library. The half-turn theorem is the more substantial new structural development: it explains why simply enlarging centers in proportion to j_0 while keeping all normalized roots separated will fail near BTZ in this method. It identifies a more constrained possible route, without proving that route impossible.

Pro reports eight successful internal runner scopes: `--round19 identities`, `primary`, `vacuum0`, `vacuum1`, `vacuum2`, `vacuum3`, `ray`, and `halfturn`, with success markers and process exit code 0. An initial timeout and incomplete discovery runs are kept separately. No full historical rerun is claimed. Internal Pro numbering differs from repository round numbers.

Our actual local checks all pass. The saved output sets `full_0_116837_gap_theorem_independently_verified` to false: the inherited joint complex covers, mixed real 0.3141 inequality, uniform kernel lemma and full all-dimension/swapping proof were not independently reconstructed. The structural theorem received the separate analytic review detailed above. No result in this round supplies a new low-energy exclusion from discreteness, integer degeneracies or additional physical angular modular consistency.
