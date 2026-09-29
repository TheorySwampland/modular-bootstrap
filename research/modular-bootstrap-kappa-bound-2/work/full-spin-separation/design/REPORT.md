# Endpoint design at a finite energy cutoff

This bounded experiment produces three distinct outcomes: the broad endpoint grid gives both a floating point false positive and genuine finite sample positives; a two-node formula is analytically positive on the entire physical band through \(E=100A\), but has a negative scalar tail just beyond that band; and an Arb certificate excludes every signed combination on the seven near-one nodes at \(A=100\). None is a global separator or a new bound on κ.

The parameter is \(A=(c-1)/24\), so the requested gap is \(g=2(0.4019)A=0.8038A\). All physical samples have integer \(J\), \(E\geq\max(g,|J|)\). Since the kernel is exactly even in \(J\), only nonnegative spins are stored.

## Exact kernel

The formula and complete vacuum are the endpoint functional in [the signed-measure report](../../signed-angular-repair/signed-measure/REPORT.md). For \(r>0\), set

\[
L=\frac\pi{1+r^2},\quad t=\frac{\pi r}{1+r^2},\quad c_r=\cos(L/2),\quad w=\frac12+c_r^2,
\]

\[
q=\pi(r+r^{-1}),\quad m=\frac{\pi r(1+r^2)}{r^2+1/4},\quad d=\pi r,
\]

\[
R_0=\frac{1+r^2}{r},\quad R_b=\frac{1+r^2}{\sqrt{r^2+1/4}},\quad R_L=\sqrt{1+r^2},\quad
\beta=\frac{\pi(1+r^2)}{2(r^2+1/4)}.
\]

Then

\[
I_k(E,J)=wR_0e^{-kqE}-2c_rR_be^{-kmE}\cos(k\beta J)
 +\frac{R_L}{2}e^{-kdE}\cos(k\pi J),
\]

\[
A_r(E,J)=\bigl(\cos(LJ/2)-c_r\bigr)^2\mathbf1_{J\text{ odd}}e^{-tE}
 -I_4(E,J)+\frac{(-1)^J}{2}I_1(E,J).
\]

For

\[
F_A(z,\theta)=e^{8Az}(1-2e^{-4z}\cos4\theta+e^{-8z})
 -\frac12e^{2Az}(1+2e^{-z}\cos\theta+e^{-2z}),
\]

the complete vacuum is

\[
K_r(A)=wR_0F_A(q,0)-2c_rR_bF_A(m,\beta)+\frac{R_L}{2}F_A(d,\pi).
\]

The previous analytic result gives \(K_r(A)>R_0e^{8Aq}/4>0\) for \(A\geq1\), \(0<r\leq1\). We write \(b_r=a_rK_r\), so the complete vacuum of a signed combination is exactly \(\sum_r b_r\), and its primary action is \(\sum_r b_rA_r/K_r\).

The implementation factors \(e^{8Aq}\) out of the vacuum and the slowest nonzero primary exponential out of \(A_r\). All phases are reduced rational multiples of π before evaluating a cosine. For rational \(L/\pi=N/D\) in lowest terms, the direct term vanishes exactly when \(N(J-1)\) or \(N(J+1)\) is divisible by \(4D\). This equality is checked in integer arithmetic. Otherwise a rounded trigonometric zero can incorrectly dominate the much smaller crossed term. The endpoint phases \(\cos(k\pi J)\) also use exact integer parity.

## Numerical experiment

[design.py](design.py) uses 100 decimal digits before converting each primary row, divided by its largest absolute basis entry, to double precision for HiGHS. It solves both the minimum coefficient norm feasibility LP and a maximum minimum row margin LP, with vacuum \(\sum b_r=-1\) and coefficient bounds 10 and 1000. Every returned primary candidate is reevaluated with the original arbitrary precision kernels. The maximum margin coefficients are rescaled by their negative vacuum before reevaluation, keeping that vacuum equal to −1.

The broad grid is \(r=(0.1,0.15,0.2,0.3,0.4,0.6,0.8,1)\). Near the gap, nine energies through \(g+16\) include every physical spin. Thirteen further energies through \(100A\) include low spins, several fractions of the physical spin range, and direct-term zeros and their neighbors. The saved output is [A=100](verification-a100.json) and [A=1000](verification-a1000.json).

At \(A=100\), all 2,059 rows have positive entries in the original basis. The logarithmic spread within a row ranges from 10,711 to 20,260. Each of the first three columns becomes identically zero in double precision. The minimum norm LP therefore returns \(b_{0.2}=-1\), but all 2,059 primary rows are strictly negative on reevaluation. Its least favorable normalized row is approximately \(-1.60\times10^{-346}\). This LP output is rejected.

The maximum margin LP can instead supply genuine finite sample positives with order-one coefficients; the saved output includes their reevaluated margins and their negative values outside the band. A positive result on this sample is therefore possible independently of the floating point failure. It has no global implication.

## Exact finite band construction

Fix \(r_c=1/10\), \(r_w=3/20\), and write the corresponding parameters with subscripts \(c,w\). For every real \(A\geq100\), define

\[
\epsilon(A)=640\frac{K_{r_w}(A)}{K_{r_c}(A)}
 \exp\!\left((d_w-t_c)100A\right)
=640\frac{K_{r_w}(A)}{K_{r_c}(A)}e^{515\pi A/101}.
\]

Use

\[
b_c=-\frac1{1-\epsilon},\qquad b_w=\frac\epsilon{1-\epsilon},\qquad
\mathcal F_A(E,J)=\frac{-A_{r_c}(E,J)/K_{r_c}+\epsilon A_{r_w}(E,J)/K_{r_w}}{1-\epsilon}.
\]

Its complete vacuum is exactly −1. Both coefficients must be kept in this symbolic form: at \(A=100\), \(\log\epsilon=-6643.94529342379\), so resolving the difference between \(b_c\) and −1 would require thousands of digits, although evaluating the primary action by factoring its two exponentials only needs ordinary arbitrary precision.

For the cold node and every \(E\geq0\), integer \(J\), termwise absolute values give

\[
A_{r_c}(E,J)\leq\left(4+\tfrac32w_cR_{0c}+3c_cR_{bc}+\tfrac34R_{Lc}\right)e^{-t_cE}
<40e^{-t_cE}.
\]

Here all crossed decay rates exceed \(t_c\), \(w_c\leq3/2\), \(R_{0c}=10.1\), \(R_{bc}<2.1\), and \(R_{Lc}<1.01\). For the warm node, the physical direct term is nonnegative, and the crossed endpoint contributes \(R_{Lw}e^{-d_wE}/4\). Subtracting absolute values of every other crossed term yields

\[
A_{r_w}(E,J)\geq e^{-d_wE}\left(\frac{R_{Lw}}4-24e^{-E}\right)
>\frac18e^{-d_wE}\qquad(E\geq80).
\]

Indeed, every relative decay rate is greater than 1: these are \(3d_w,q_w-d_w,4q_w-d_w,m_w-d_w,4m_w-d_w\). Their coefficient sum is less than 24, using \(R_{0w}<7,R_{bw}<2,R_{Lw}<2,w_w<3/2,c_w<1\). These inequalities follow already from \(\pi>3\).

Also \(|F_A(z,\theta)|\leq6e^{8Az}\) for \(A\geq1,z>0\), so

\[
0<\frac{K_{r_w}}{K_{r_c}}<40e^{8A(q_w-q_c)},\qquad
0<\epsilon<25600\exp\!\left(-\frac{32069\pi}{1515}A\right)<\frac12
\quad(A\geq100).
\]

Consequently, for every integer \(J\) and every \(g\leq E\leq100A\),

\[
\epsilon\frac{A_{r_w}}{K_{r_w}}
\geq\frac{80}{K_{r_c}}e^{(d_w-t_c)100A-d_wE}
\geq\frac{80}{K_{r_c}}e^{-t_cE},
\]

and therefore

\[
\boxed{\mathcal F_A(E,J)>\frac{40e^{-t_cE}}{K_{r_c}(1-\epsilon)}>0.}
\]

This includes every physical spin in the entire continuous energy band, rather than only the numerical sample. The coefficient norm is \((1+\epsilon)/(1-\epsilon)\), exponentially close to one.

The construction fails globally. For \(J=0\),

\[
A_r(E,0)=\frac{R_L}{4}e^{-dE}(1+O_r(e^{-\delta_rE})),\qquad E\longrightarrow\infty,
\]

so \(d_c<d_w\) forces \(\mathcal F_A(E,0)<0\) eventually. More precisely, the zero in this asymptotic region obeys

\[
E_{\rm zero}(A)=\frac{10300}{101}A
 +\frac{\log(640R_{Lw}/R_{Lc})}{d_w-d_c}+O(e^{-\eta A}),
\]

for some fixed \(\eta>0\). This follows by inserting the scalar asymptotic into the exact equation

\[
640e^{(d_w-t_c)100A}\frac{A_{r_w}(E,0)}{A_{r_c}(E,0)}=1.
\]

The numerical roots are \(E/A=102.39193938977\) at \(A=100\), and \(102.02137215680\) at \(A=1000\). The leading ratio tends to \(10300/101=101.980198\ldots\), just beyond the imposed cutoff. Thus allowing very small signed coefficients repairs the finite band without repairing the scalar tail.

The saved record additionally evaluates odd \(J=3\) near \(E=8\pi^2(A+1/4)/t_r^2\), and at the nearest phase-zero energy \(E=A+5/8+n\), for \(r=0.1,0.15\). These points are negative for the pair at both charges. They are diagnostic inputs for a separate proposed thermal repair, not an assertion that the endpoint saddle by itself controls that repair.

## Certificate for the near-one grid

The second grid is \(r=(0.97,0.975,0.98,0.985,0.99,0.995,1)\) at \(A=100\). Both bounded feasibility LPs are infeasible on 1,336 physical points; the maximum minimum margin is approximately −0.9117795692. The arbitrary precision dual residual already excludes the stated coefficient boxes, as recorded in [the numerical output](verification-near-one-a100.json).

A separate rigorous check gives a stronger finite-grid conclusion. [certify-near-one.py](certify-near-one.py) evaluates the exact kernels with Arb at 512 bits on the seven physical points

\[
(E,J)=(1200,901),(2000,19),(2000,1997),(3500,5),(3500,3149),(5000,1251),(7500,7493).
\]

Define the exact matrix

\[
M_{si}=\frac{A_{r_i}(E_s,J_s)/K_{r_i}}{A_{0.97}(E_s,J_s)/K_{0.97}}.
\]

Every denominator is certified strictly positive. Arb's interval linear solver encloses the unique solution to \(M^{\mathsf T}\lambda=\mathbf1\), and certifies all seven components of \(\lambda\) strictly positive. Their sizes range from approximately \(6.91\times10^{-7}\) to \(0.848\), with enclosure radii below \(10^{-145}\). See [the saved certificate](certificate-near-one.json).

If a signed vector \(b\) had nonnegative primary action on those seven points, then \(Mb\geq0\), hence

\[
\sum_i b_i=\lambda^{\mathsf T}Mb\geq0.
\]

It cannot have negative complete vacuum. This excludes all real coefficients on these seven nodes, without a norm bound. It concerns a finite endpoint grid at one charge and says nothing about other temperatures, increasing node counts, or the existence of a positive representing measure for the full continuum of endpoint functionals.

## Reproduction and scope

Run the scripts with `uv run`. The design script accepts `--charge 1000` and `--near-one`; its standard output is the corresponding JSON record. The certificate script prints the interval record. All persisted JSON files are actual script output.

The analytic finite band construction holds for every real \(A\geq100\), includes all integer spins, and has an explicitly negative tail. The interval obstruction applies only to the stated seven near-one nodes at \(A=100\). The computational experiment supplies neither a global positive primary functional nor a bound below the established upper benchmark \(\kappa=0.402044\).

The independent [review](review.md) passes the continuous finite-band proof, its exact constants, the scalar crossover, and the finite-dictionary Arb certificate; the reviewer also replayed that certificate successfully.
