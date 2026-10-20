# Critical propagation of the actual response

The full response on every source row satisfies the sharp complex propagation bound with coefficient \(4\pi\), rather than an arbitrary coefficient larger than \(4\pi\). The proof uses the existing polynomial exterior estimate, the exact cosine kernel, and the maximum modulus principle. The continued arithmetic term remains in the response throughout. On the scalar row, a differential operator removes the rank term before propagation, and an exact integral reconstructs the full response on its square-root branch.

For a small eigenvector, this supplies explicit derivative bounds and exponential smallness within a thin layer next to the shaped boundary. It does not imply approximation by the current rational transport family. An explicit class of entire functions satisfies the same critical growth and exterior smallness while failing that approximation. A separate example explains why the scalar rank coordinate cannot be discarded.

The [entry](../ENTRY.md) was read in full. This note uses the accepted full kernel, the exterior estimate in [response interpolation](response-interpolation.md), the source geometry and denominator in [window block transport](window-block-transport.md), and the spectral reduction in [the complete boundary frame](full-boundary-frame.md). The deductions below are new and await independent review. The analytic counterexamples are not asserted to be actual kernel responses or eigenvectors.

## Actual response and exterior input

Keep

\[
\beta=\frac9{25},\qquad \kappa=\frac3{20},\qquad
B=\beta a,\qquad
P_B=I+R_{\Omega_B},\qquad
\mathcal E_B(f)=\langle f,P_Bf\rangle.
\tag{1}
\]

We consider the source rows

\[
0<|J|\le\kappa a<B,\qquad
\tau=\tau_J(B)=B+\frac{J^2}{4B}.
\tag{2}
\]

Write

\[
R=Q+12g\otimes g,\qquad
g_J(E)=\mathbf1_{J=0}\sqrt E,\qquad
\psi_{J,f}(E)=(Qf)_J(E).
\tag{3}
\]

On a row in (2), \((Rf)_J=\psi_{J,f}\) is entire in \(E\). In particular, the scalar rank term is absent on that output row, even when \(f\) has a scalar component.

The existing exterior estimate gives fixed constants \(C,d\), with \(d\) an integer, such that

\[
|(Rf)_J(E)|\le C(1+B+E)^d\sqrt{\mathcal E_B(f)}
\qquad(E\ge\tau).
\tag{4}
\]

These constants are uniform over (2). To obtain (4) from the boundary estimate, extend \(f\) by zero into the shaped domain with cutoff

\[
b_E=\frac{E+\sqrt{E^2-J^2}}2\ge B.
\]

The quadratic energy is unchanged, and \((E,J)\) is on that domain's boundary. The action there is zero, and \(b_E\le E\), so the remaining loss is polynomial. A fixed choice of the parameter \(q>4\pi\) in that existing estimate is sufficient. No limit in \(q\) is used below.

## Exact critical type after a change of variable

Put

\[
\sigma=4\pi\sqrt B,\qquad
H(z)=(Rf)_J(\tau+z^2).
\tag{5}
\]

This is an entire function of \(z\). For every real \(A\ge0\) and complex \(z\),

\[
|\operatorname{Im}\sqrt{A+z^2}|
\le|\operatorname{Im}z|.
\tag{6}
\]

Indeed, if \(z=x+iy\), the square of the left side is

\[
\frac{\sqrt{(x^2-y^2+A)^2+4x^2y^2}-(x^2-y^2+A)}2.
\]

The comparison with \(y^2\), after squaring the nonnegative right side, reduces to \(4Ay^2\ge0\).

In the \(m\)-th cosine term of the actual kernel, the two arguments are

\[
u=\frac{2\pi}{m}\sqrt{(E'+J')(\tau+z^2+J)},\qquad
v=\frac{2\pi}{m}\sqrt{(E'-J')(\tau+z^2-J)}.
\tag{7}
\]

Since \(\tau\pm J\ge0\), (6) and the shaped input constraint give

\[
|\operatorname{Im}u|+|\operatorname{Im}v|
\le\frac{2\pi}{m}
\bigl(\sqrt{E'+J'}+\sqrt{E'-J'}\bigr)|\operatorname{Im}z|
\le\frac{\sigma}{m}|\operatorname{Im}z|.
\tag{8}
\]

Use

\[
|\cos u\cos v-1|
\le\frac{|u|^2+|v|^2}{2}
e^{|\operatorname{Im}u|+|\operatorname{Im}v|}.
\tag{9}
\]

This follows by writing the product minus one as \((\cos u-1)\cos v+(\cos v-1)\) and using the integral formula for \(\cos u-1\). Moreover,

\[
|u|^2+|v|^2
\le \frac{C E'}{m^2}(B+|z|^2)
\]

on the rows under consideration. The Kloosterman estimate \(|S(J,J';m)|/m\le1\), the convergent sum \(\sum m^{-2}\), and \(\int_{\Omega_B}E'|f|\,d\omega<\infty\) therefore imply

\[
|H(z)|
\le C_{B,J}\|f\|(1+|z|)^2e^{\sigma|\operatorname{Im}z|}.
\tag{10}
\]

The energy-independent continued arithmetic matrix contributes a constant to \(H\). Its input pairing involves only nonzero rows, where the band reference measure is finite. It is included in \(C_{B,J}\) in (10), not removed or estimated by a surrogate kernel. No useful dependence of this rough constant on \(B\) is required.

## Maximum modulus estimate

Let

\[
b=\sqrt{B+1},
\]

and fix an integer \(M>\max(2,2d)\). Since \(\tau<2B\), (4) gives

\[
|H(x)|\le C(b^2+x^2)^d\sqrt{\mathcal E_B(f)}
\qquad(x\in\mathbb R),
\tag{11}
\]

after changing the uniform constant.

In the upper half-plane define

\[
F_+(z)=\frac{e^{i\sigma z}H(z)}{(z+ib)^M}.
\tag{12}
\]

Its boundary values satisfy

\[
|F_+(x)|\le
C b^{2d-M}\sqrt{\mathcal E_B(f)}.
\tag{13}
\]

Equation (10) shows that \(F_+\) tends to zero uniformly on large upper semicircles: the exponential factors cancel, and the remaining power is \(2-M<0\). Applying the maximum modulus principle on these semicircles and letting their radii tend to infinity proves

\[
|H(z)|\le
C b^{2d-M}|z+ib|^M
e^{\sigma\operatorname{Im}z}\sqrt{\mathcal E_B(f)}
\qquad(\operatorname{Im}z\ge0).
\tag{14}
\]

The lower half-plane uses \(e^{-i\sigma z}/(z-ib)^M\). Thus no rough constant from (10) remains in the result.

For arbitrary complex \(E\), take \(z^2=E-\tau\). The action is

\[
|\operatorname{Im}z|
=\operatorname{Re}\sqrt{\tau-E},
\tag{15}
\]

where the square root on the right has nonnegative real part. Consequently,

\[
\boxed{
|(Rf)_J(E)|
\le
C(B+1)^d
\left(1+\sqrt{\frac{|E-\tau|}{B+1}}\right)^M
e^{4\pi\sqrt B\,\operatorname{Re}\sqrt{\tau-E}}
\sqrt{\mathcal E_B(f)}.
}
\tag{16}
\]

The prefactor is bounded by a fixed polynomial in \(B+|E|+1\). The coefficient in the exponent is exactly \(4\pi\). The result includes all continued arithmetic and all input spin rows.

## Derivative estimate for a small eigenvector

Suppose

\[
P_Bf=\lambda f,\qquad \|f\|=1,\qquad
0<\lambda\le e^{-a}.
\tag{17}
\]

On each row in (2), the eigenvector has the entire representative

\[
\widetilde f_J(E)=-\frac{(Rf)_J(E)}{1-\lambda}.
\tag{18}
\]

Fix a real \(E_0\le\tau\), put \(\delta=\tau-E_0\), and let \(r>0\). For \(|E-E_0|\le r\),

\[
\operatorname{Re}\sqrt{\tau-E}\le\sqrt{\delta+r}.
\]

Cauchy's estimate and (16) give, for every integer \(k\ge0\),

\[
\boxed{
|\widetilde f_J^{(k)}(E_0)|
\le
\frac{C\sqrt\lambda}{1-\lambda}(B+1)^d
\left(1+\sqrt{\frac{\delta+r}{B+1}}\right)^M
\frac{k!}{r^k}
e^{4\pi\sqrt{B(\delta+r)}}.
}
\tag{19}
\]

For \(k=0\), (16) gives the stronger version with \(r=0\). For \(k\ge1\), an explicit useful radius is

\[
r_k=\frac{2k}{\sigma^2}
\left(k+\sqrt{k^2+\sigma^2\delta}\right),
\qquad \sigma=4\pi\sqrt B.
\tag{20}
\]

It minimizes the principal exponential factor \(r^{-k}e^{\sigma\sqrt{\delta+r}}\); the displayed polynomial factor is still retained in (19). If \(\delta\) is comparable to \(B\) and \(k=o(B)\), this radius is

\[
r_k=\frac{2k\sqrt\delta}{\sigma}
\left(1+O(k/B)\right).
\tag{21}
\]

Thus one obtains quantitative jets, rather than only a dimension bound. Their leading energy dependence remains the propagation action in (16).

For example, on the physical strip \(0\le\tau-E\le\eta B\), (16)--(18) imply

\[
|f_J(E)|
\le\operatorname{poly}(a)
\exp\!\left[\left(-\frac12+4\pi\beta\sqrt\eta\right)a\right].
\tag{22}
\]

This is exponentially small whenever

\[
\eta<\frac1{64\pi^2\beta^2}.
\tag{23}
\]

It is a boundary-layer statement. The retained clearing interval and the target interval of the current transport are much farther inside the band; (22) does not give a new small source pairing there.

## Scalar extension

On the scalar row the full response is

\[
(Rf)_0(E)=\psi_{0,f}(E)+12M(f)\sqrt E,\qquad
M(f)=\int_0^B\sqrt E\,f_0(E)\frac{dE}{E},
\qquad \psi_{0,f}(0)=0.
\tag{24}
\]

Write \(F(E)=(Rf)_0(E)\). After \(E=B+z^2\), the square-root term has branch points at \(z=\pm i\sqrt B\), so the full function is not directly eligible for the entire argument. Instead, define

\[
\mathcal A(E)=2EF'(E)-F(E)
=2E\psi_{0,f}'(E)-\psi_{0,f}(E).
\tag{24a}
\]

This is entire and satisfies \(\mathcal A(0)=0\). The scalar rank term cancels exactly.

First, the full exterior derivative has a polynomial bound:

\[
|F'(E)|\le \operatorname{poly}(B,E)
\sqrt{\mathcal E_B(f)}
\qquad(E\ge B).
\tag{25}
\]

Here is a direct approximation proof. Fix \(E\ge B\) and the unit interval \([E,E+1]\), whose center is \(c=E+1/2\). On the complex disk \(|w-c|\le\sqrt B\), the scalar branch is holomorphic for large \(B\). The kernel bound and the accepted coercivity estimate give

\[
|F(w)|\le
\operatorname{poly}(B,E)e^{C_1B}\sqrt{\mathcal E_B(f)}.
\tag{25a}
\]

The constant \(C_1\) is independent of \(E\). Indeed, the imaginary square roots on this disk have size \(O(B^{1/4})\), giving cosine growth \(e^{O(B^{3/4})}\); the remaining exponential loss comes from \(\|f\|\le e^{CB}\sqrt{\mathcal E_B(f)}\). The rank term is included in (25a).

Taylor approximation at \(c\), of degree

\[
N=\left\lceil C_2 B/\log(B+2)\right\rceil
\]

with a sufficiently large fixed \(C_2\), makes both the function error and its first derivative on \([E,E+1]\) at most \(\operatorname{poly}(B,E)e^{-B}\sqrt{\mathcal E_B(f)}\). This follows by differentiating the convergent Taylor tail; its geometric ratio is at most \(1/(2\sqrt B)\). The exterior bound (4), now on the scalar row, bounds the polynomial itself on that interval. Markov's inequality on an interval of length one costs \(2N^2\), proving (25), including the endpoint \(E=B\). The unknown coercivity constant affects only this polynomial degree, not a final exponential rate.

Consequently,

\[
|\mathcal A(E)|\le
\operatorname{poly}(B,E)\sqrt{\mathcal E_B(f)}
\qquad(E\ge B).
\tag{25b}
\]

The entire function \(\mathcal A(B+z^2)\) has the same critical type \(\sigma=4\pi\sqrt B\) and a fixed polynomial growth factor. For example, if \(H_0(z)=\psi_{0,f}(B+z^2)\), then

\[
\mathcal A(B+z^2)
=\frac{B+z^2}{z}H_0'(z)-H_0(z).
\]

The apparent singularity is removable because \(H_0\) is even. Cauchy's estimate on unit \(z\)-circles bounds \(H_0'\) by a fixed polynomial times \(e^{\sigma|\operatorname{Im}z|}\), with a rough \(B\)-dependent constant. Thus the proof of (12)--(16), choosing a sufficiently large fixed denominator power, gives

\[
|\mathcal A(E)|
\le\operatorname{poly}(B,|E|)
e^{4\pi\sqrt B\,\operatorname{Re}\sqrt{B-E}}
\sqrt{\mathcal E_B(f)}.
\tag{25c}
\]

The derivative has the same action. Use Cauchy's estimate on a circle of radius \(r=(B+1)^{-1}\), and the elementary inequality

\[
\operatorname{Re}\sqrt{u+h}
\le\operatorname{Re}\sqrt u+\sqrt{|h|}.
\]

Its extra exponential factor is at most \(e^{4\pi}\), so

\[
|\mathcal A'(E)|
\le\operatorname{poly}(B,|E|)
e^{4\pi\sqrt B\,\operatorname{Re}\sqrt{B-E}}
\sqrt{\mathcal E_B(f)}.
\tag{25d}
\]

Now solve the differential equation (24a) on the branch of \(\sqrt E\) positive on the positive real axis:

\[
F(E)=\sqrt{E/B}\,F(B)
+\frac{\sqrt E}{2}\int_B^E\mathcal A(w)w^{-3/2}\,dw.
\tag{25e}
\]

Integration by parts produces an integrable endpoint expression:

\[
F(E)=
\sqrt{E/B}\,[F(B)+\mathcal A(B)]
-\mathcal A(E)
+\sqrt E\int_B^E\mathcal A'(w)w^{-1/2}\,dw.
\tag{25f}
\]

For \(E\) off the negative real axis, integrate along \(w=B+t(E-B)\). Along this segment,

\[
\operatorname{Re}\sqrt{B-w}
=\sqrt t\,\operatorname{Re}\sqrt{B-E}
\le\operatorname{Re}\sqrt{B-E},
\]

and

\[
\int_B^E\frac{|dw|}{\sqrt{|w|}}
\le4\sqrt{|E-B|}.
\tag{25g}
\]

For the latter bound, project the origin onto the line containing the segment; then \(|w|\ge |E-B||t-t_0|\) for some real \(t_0\), and integrate \(|t-t_0|^{-1/2}\). The bound is uniform as the segment approaches either bank of the negative cut.

Equations (25c)--(25g) prove the full scalar estimate

\[
\boxed{
|(Rf)_0(E)|
\le\operatorname{poly}(B,|E|)
e^{4\pi\sqrt B\,\operatorname{Re}\sqrt{B-E}}
\sqrt{\mathcal E_B(f)}.
}
\tag{25h}
\]

It holds on the consistent scalar square-root branch, with limiting values on either bank of the cut and at zero. This is the scalar version of the exact coefficient in (16); the rank term has been reconstructed, not dropped.

For a scalar eigenvector component, the same Cauchy bound as (19), with \(\tau=B\) and a possibly larger fixed polynomial prefactor, holds on every disk avoiding the scalar cut. In particular, at a positive \(E_0\) one may take any \(0<r<E_0\). Near zero the square-root coordinate is kept explicitly rather than claiming an entire scalar eigenvector.

Dividing (25e) by \(\sqrt E\) and taking \(E\downarrow0\) also gives

\[
12M(f)=\frac{F(B)}{\sqrt B}
+\frac12\int_B^0\mathcal A(w)w^{-3/2}\,dw,
\qquad
|M(f)|\le
\operatorname{poly}(B)e^{4\pi B}\sqrt{\mathcal E_B(f)}.
\tag{25i}
\]

The integral converges because \(\mathcal A(0)=0\); use (25d) to bound \(\mathcal A(w)/w\). This is an energy estimate with the action at the origin, not a claim that \(M(f)\) is polynomially bounded by \(\sqrt{\mathcal E_B(f)}\).

For an eigenvector, the independent exact scalar moment identity is

\[
(1-\lambda+12B)M(f)
=-\int_0^B\sqrt E\,\psi_{0,f}(E)\frac{dE}{E}.
\tag{26}
\]

Here \(\|g\|^2=B\). Equation (26) retains the rank coupling but is not a smallness estimate for its right side.

## An approximation obstruction within the analytic class

The analytic properties used above do not force a response into the rational family reproduced by the current transport. This can be seen without replacing the actual arithmetic operator: the following is explicitly a counterexample in the larger analytic class, not a claimed response of that operator.

Let

\[
I_B=[B/360,B/16],\qquad
m=\lfloor4B\rfloor,\qquad
d_B=\lfloor13B/20\rfloor,
\tag{27}
\]

and define

\[
W_B(E)=
\left[\frac{\sin(\pi\sqrt{E/B})}{\pi\sqrt{E/B}}\right]^m.
\tag{28}
\]

For any polynomial \(P\) of degree at most \(d_B\) with \(P(0)=0\), the function

\[
F(E)=W_B(E)P(E/B)
\tag{29}
\]

is entire in \(E\), vanishes at zero, and has type at most \(m\pi/\sqrt B\le4\pi\sqrt B\) in \(\sqrt E\). At fixed \(B\), its global growth is bounded by a constant times \((1+|E|)e^{4\pi\sqrt B|\operatorname{Im}\sqrt E|}\); on the positive axis it decays polynomially at infinity.

Write \(u=E/B\) and \(\ell=1/16-1/360=43/720\). On \(I_B\),

\[
W_B(E)\ge(2\sqrt2/\pi)^m.
\tag{30}
\]

For \(u\ge1\), the elementary Chebyshev exterior bound gives

\[
|P(u)|\le
\left(\frac{4u}{\ell}\right)^{d_B}
\|P\|_{[1/360,1/16]}.
\tag{31}
\]

Meanwhile \(|W_B(Bu)|\le\pi^{-m}u^{-m/2}\). Since \(d_B<m/2\) for large \(B\), these estimates imply

\[
\boxed{
\sup_{E\ge B}|F(E)|
\le 2^{3/2}e^{-c_*B}\|F\|_{I_B},
\qquad
c_*=6\log2-\frac{13}{20}\log(2880/43)
=1.4260585360\ldots .
}
\tag{32}
\]

At \(B=0.36a\), the exponent is \(0.5133810729\ldots a\). In particular, the exterior bound is at most \(e^{-a/2}\|F\|_{I_B}\) for all sufficiently large \(a\). The interval begins exactly at the retained-source cutoff \(10^{-3}a\).

The obstruction is stronger than a count of the dimension of (29). On \([1/360,1/16]\), minimize

\[
\|uW_B(Bu)S(u)\|_\infty
\]

over monic polynomials \(S\) of degree \(d_B-1\), and normalize the minimizer to have norm one. The weight is strictly positive on this interval. The elementary weighted equioscillation argument gives \(d_B\) consecutive alternating extrema of magnitude one: if there were fewer, a polynomial of degree at most \(d_B-2\), with zeros between the sign groups, would lower the norm while preserving the leading coefficient.

Let \(F_B\) be the resulting function. For any fixed real function \(A(E)\) of constant nonzero sign on \(I_B\),

\[
\boxed{
\inf_{\deg p\le d_B-2}
\|F_B-Ap\|_{I_B}\ge1.
}
\tag{33}
\]

Indeed, an error strictly below one would force \(Ap\), and hence \(p\), to alternate signs at those \(d_B\) points, requiring at least \(d_B-1\) distinct zeros.

First take \(A=v_B/D_a\), the raw reproduced family. It has constant nonzero sign on this compact retained interval at large \(a\). The same argument applies to the actual scalar reproduced family \(A=q_{\beta,0}/D_a\): the established \(q_{\beta,0}-v_B\) exterior-tail estimate and the positive, nonvanishing interior asymptotic of \(v_B\) on \(I_B\) imply \(q_{\beta,0}/v_B=1+o(1)\) uniformly there. Thus the actual factor also has constant nonzero sign. Its numerator degree is

\[
n=\lfloor .227a\rfloor
+2\lfloor .0001a\rfloor+O(1),
\tag{34}
\]

whereas

\[
d_B=.234a+O(1).
\tag{35}
\]

Thus (33) applies to the whole reproduced rational family for all sufficiently large \(a\), including its fixed degree corrections. Even critical type, origin vanishing, polynomial physical growth, and exterior amplitude at most \(e^{-a/2}\) do not imply uniform approximation by that family.

This does not prove a large pairing with the actual signed MWK source. Nor does it show that \(F_B\) solves the kernel eigenvalue equation. It identifies the missing input precisely: one must use additional correlations imposed by the actual operator and source, beyond the analytic growth and exterior-smallness conditions alone.

## A scalar cancellation example

There is also an explicit analytic reason not to infer a small scalar coefficient from a small full exterior response.

Set \(R=\sqrt B\), \(N=\lfloor2B\rfloor\ge2\), and

\[
k(t)=\left[\frac{\sin(\pi t/R)}{\pi t/R}\right]^{2N},
\qquad
A=\int_{\mathbb R}k(t)\,dt,\qquad K(t)=k(t)/A.
\tag{36}
\]

Define an even entire function by

\[
g(t)=g(0)+2\int_0^t(t-s)K(s)\,ds,\qquad
g(0)=\int_{\mathbb R}|s|K(s)\,ds.
\tag{37}
\]

The integrals defining the entire extension are path independent. On the real line, \(g\) is the convolution of \(|t|\) with \(K\); hence, for \(t\ge0\),

\[
g(t)-t=2\int_t^\infty(s-t)K(s)\,ds.
\tag{38}
\]

The function

\[
\psi(E)=-g(\sqrt E)+g(0)k(\sqrt E)
\tag{39}
\]

is entire in \(E\), satisfies \(\psi(0)=0\), and has type at most \(2N\pi/R\le4\pi\sqrt B\) in \(\sqrt E\). It has growth \(O(\sqrt E)\) on the positive axis.

For completeness, the elementary estimates

\[
A\ge\frac{4R}{3\pi\sqrt N},\qquad
g(0)\le\frac{R^2}{A}
\left(1+\frac{\pi^{-2N}}{N-1}\right)
\tag{40}
\]

follow by integrating respectively over \(|t|\le R/(\pi\sqrt N)\), and over \(|t|\le R\) and its complement. In the first integral use \(\sin x/x\ge1-x^2/6\) and \((1-1/(6N))^{2N}\ge2/3\).

For \(t\ge R\), (38) gives

\[
0\le g(t)-t\le
\frac{2R^2}{A}
\frac{\pi^{-2N}}{(2N-2)(2N-1)}.
\tag{41}
\]

Combining (39)--(41) yields

\[
\boxed{
\sup_{E\ge B}|\psi(E)+\sqrt E|
\le\frac{3\pi R\sqrt N}{2}\pi^{-2N}
=\operatorname{poly}(B)e^{-4(\log\pi)B+O(1)}.
}
\tag{42}
\]

Thus a scalar coefficient equal to one can coexist with an exponentially small exterior sum, even when the entire part vanishes at zero and has the required critical type and physical growth. This example also is not asserted to satisfy the actual kernel or its moment identity (26). It explains why the scalar coordinate retained in the interpolation formula cannot be eliminated using those analytic properties alone.
