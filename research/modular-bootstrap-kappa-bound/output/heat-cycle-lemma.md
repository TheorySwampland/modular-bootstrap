# Closed contour for the weak-heat saddle pair

Date: 2026-09-22. This is an independently reviewed contour proof. Its subject is the actual closed contour in the weak-heat regime, including growing order. The contour estimates below are explicit; their use in the normalized witness and exterior absolute pairing remains a separate step.

## Scaling

Fix \(0<u\le1/5\), \(0<\beta<1\), \(0\le\eta\le\beta^{3/2}\), and put

\[
x=u^{-2},\quad d=1-u^2,\quad
R=\sqrt{xd/\beta},\quad M=\beta R,
\quad p=R^{-2},\quad v=u/R,\quad q=\eta/M.
\]

With \(z=Rw-u=R(w-v)\), the exact phase becomes

\[
\Psi_{u,\eta}(z;x)
=-u(x+\beta)-\eta\log R+Mf(w),
\qquad
f(w)=w-w^{-1}+\frac p{w-v}-q\log(w-v).
\]

Set

\[
c=\sqrt{1-p},\qquad \alpha=\frac q{2c},
\]

\[
f_0(w)=w-\frac{c^2}{w}-q\log w,
\qquad
H(w)=f(w)-f_0(w)
=\frac{pv}{w(w-v)}-q\log(1-v/w).
\]

The following outward rational bounds hold simultaneously:

\[
\begin{gathered}
p\le1/24<0.042,\quad
v\le1/(5\sqrt{24})<0.041,\quad
q\le1/\sqrt{24}<0.205,\\
0.978<c\le1,\qquad
0\le\alpha\le1/(2\sqrt{23})<0.105.
\end{gathered}
\tag{1}
\]

All terminating decimals below denote exact rational numbers. The coarse box (1) is used for every estimate; no parameter sampling enters the argument.

The base saddles are

\[
w_0^\pm=c\left(\alpha\pm i\sqrt{1-\alpha^2}\right),
\qquad
\Re f_0(w_0^\pm)=-q\log c.
\]

## Closed cycle

For integer order \(\nu\ge0\), the original Bromwich integrand before extracting the logarithm is single-valued and holomorphic away from its only finite isolated singularities at \(z=0,-u\). Closing the contour to the left gives exactly a counterclockwise cycle around both singularities. The closing contribution vanishes: the prefactor is \(O(|z|^{-\nu-2})\), and the exponential is bounded on the large left closing arc apart from a fixed constant depending on the positive Bromwich abscissa.

After scaling, any closed contour homologous to a counterclockwise simple cycle enclosing \(w=0,v\) is therefore an exact cycle. For \(\nu=2\pi a\eta+\delta\), the logarithmic representation has amplitude

\[
\frac{(1+u)R^{-\delta-1}(w-v)^{-\delta-1}}{w}.
\tag{2}
\]

The phase and amplitude are continued together around the cycle; their product is the original single-valued integrand because \(\nu\) is an integer. Near each saddle the principal logarithm may be used. The two local contributions are conjugate because the original integrand has real coefficients.

Consider the base circle deformation

\[
w_b(\theta)=c\exp\left[-\frac12(\cos\theta-\alpha)+i\theta\right],
\qquad 0\le\theta\le2\pi.
\tag{3}
\]

It encloses both poles and has \(|w_b|>0.593\). Write \(\Delta=\cos\theta-\alpha\). Direct substitution gives

\[
\Re f_0(w_b)+q\log c
=-2c\left[\Delta\sinh(\Delta/2)
+\alpha\{\sinh(\Delta/2)-\Delta/2\}\right]
\le-0.99c\Delta^2.
\tag{4}
\]

For the last inequality, use \(|\Delta|\le1.105\), \(\cosh(1.105/2)<1.16\), and

\[
|\sinh t-t|\le |t|^3\cosh|t|/6.
\]

The resulting relative correction is at most \(0.105\cdot1.105\cdot1.16/24<0.01\).

On the entire base contour,

\[
|H(w_b)|
\le\frac{0.042\cdot0.041}{0.593\cdot0.552}
+0.205\frac{0.041}{0.552}<0.021.
\tag{5}
\]

Here \(|\log(1-\zeta)|\le-\log(1-|\zeta|)\le |\zeta|/(1-|\zeta|)\).

## Perturbed saddle

Treat the upper saddle \(w_0=w_0^+\); the lower one is its conjugate. On \(|w-w_0|=0.01\),

\[
f_0'(w)=\frac{(w-w_0)(w-\overline{w_0})}{w^2}.
\]

Since \(|w_0-\overline{w_0}|>1.944\) and \(|w|\le1.01\),

\[
|f_0'(w)|>\frac{0.01\cdot1.934}{1.01^2}>0.0189.
\]

On the same disk \(|w|>0.968\), \(|w-v|>0.927\), and

\[
|H'(w)|
\le\frac{2(0.042)(0.041)}{0.927^3}
+\frac{(0.205)(0.041)}{(0.968)(0.927)}
<0.014.
\tag{6}
\]

Rouché's theorem gives one simple saddle \(w_*\) in this disk. Set \(\delta_*=w_*-w_0\), so \(|\delta_*|<0.01\).

The critical value also has a quantitative lower bound. Put \(t=0.041/0.968\). Then

\[
\begin{aligned}
|H(w_*)|\le{}&
\frac{(0.042)(0.041)}{(0.968)(0.927)}\\
&+0.205\left[t+\frac{t^2}{2(1-t)}\right].
\end{aligned}
\]

Because \(f_0'(w_0)=0\), the change in \(f_0\) is at most

\[
\frac{0.01^2}{2}
\left[\frac2{0.968^3}+\frac{0.205}{0.968^2}\right].
\]

The sum of these two rational bounds is less than \(0.010916<0.011\). Thus

\[
\boxed{\Re f(w_*)>-q\log c-0.011.}
\tag{7}
\]

## Local translation

Let \(\theta_0\in(0,\pi)\) satisfy \(\cos\theta_0=\alpha\), and write \(t=\theta-\theta_0\). The translated local path

\[
w_1(\theta)=w_b(\theta)+\delta_*
\]

passes exactly through \(w_*\) at \(t=0\). We prove

\[
\Re\frac{d^2}{d\theta^2}f(w_1(\theta))<-\frac54
\qquad (|t|\le0.20).
\tag{8}
\]

The following details provide the arithmetic behind this bound. On this interval,

\[
|\Delta|\le0.20,\quad |\cos\theta|\le0.305,
\quad 0.8848<|w_b|<1.1052,
\]

\[
|w_b'|<1.236,\qquad |w_b''|<1.551.
\tag{9}
\]

These follow from \(e^{-0.1}>0.9048\), \(e^{0.1}<1.1052\), and

\[
w_b'=w_b(\tfrac12\sin\theta+i),\qquad
w_b''=w_b\left[(\tfrac12\sin\theta+i)^2+\tfrac12\cos\theta\right].
\]

Every segment from \(w_b\) to \(w_b+\delta_*\) consequently satisfies

\[
|w|>r:=0.8748,\qquad |w-v|>s:=0.8338.
\]

Define the exact rational bounds

\[
\begin{aligned}
A_1&=\frac{2(0.042)(0.041)}{s^3}
+\frac{(0.205)(0.041)}{rs},\\
A_2&=\frac{6(0.042)(0.041)}{s^4}
+\frac{2(0.205)(0.041)}{s^3},\\
B_2&=\frac2{r^3}+\frac{0.205}{r^2},\qquad
B_3=\frac6{r^4}+\frac{2(0.205)}{r^3}.
\end{aligned}
\tag{10}
\]

They bound \(|H'|,|H''|,|f_0''|,|f_0'''|\), respectively. The bounds on differences of reciprocal powers use
\(|(w-v)^{-k}-w^{-k}|\le kv/s^{k+1}\).

Writing \(Q_0(\theta)=f_0(w_b(\theta))\), the difference of second derivatives obeys

\[
\left|\frac{d^2}{d\theta^2}f(w_1)-Q_0''\right|
\le(A_2+0.01B_3)(1.236)^2
+(A_1+0.01B_2)(1.551).
\tag{11}
\]

The right side is less than \(0.320406\).

For the real base curvature, let

\[
P(\Delta)=-2c\left[(\Delta+\alpha)\sinh(\Delta/2)
-\alpha\Delta/2\right].
\]

Then \(\Re Q_0=-q\log c+P(\Delta)\) and

\[
\begin{aligned}
P'(\Delta)&=-2c\left[\sinh(\Delta/2)
+\tfrac12(\Delta+\alpha)\cosh(\Delta/2)-\alpha/2\right],\\
P''(\Delta)&=-2c\left[\cosh(\Delta/2)
+\tfrac14(\Delta+\alpha)\sinh(\Delta/2)\right].
\end{aligned}
\]

Using \(\sinh(0.1)<0.101\), \(\cosh(0.1)<1.006\), we obtain

\[
\begin{aligned}
\Re Q_0''
&=P''(\Delta)\sin^2\theta-P'(\Delta)\cos\theta\\
&\le -2(0.978)\left(1-\frac{0.305\cdot0.101}{4}\right)
(1-0.305^2)\\
&\quad+2\left[0.101+\frac{0.305\cdot1.006}{2}
+\frac{0.105}{2}\right](0.305)\\
&<-1.5731626.
\end{aligned}
\tag{12}
\]

Adding the exact rational expressions in (11) and (12) gives a number less than \(-1.25275<-5/4\), proving (8). Since \(f'(w_*)=0\), integration of (8) gives

\[
\Re f(w_1(\theta))
\le\Re f(w_*)-\frac58t^2
\qquad (|t|\le0.20).
\tag{13}
\]

## Taper and global gap

Keep the translated path for \(|t|\le0.15\). On \(0.15\le|t|\le0.20\), join it back to the base contour using

\[
w_b(\theta)+\chi(t)\delta_*,\qquad 0\le\chi\le1,
\]

where \(\chi=1\) at the inner boundary and \(\chi=0\) at the outer boundary. No derivative bound on \(\chi\) is needed for the phase estimate; a smooth choice produces a smooth contour.

The possible increase in real phase relative to the fully translated curve is at most

\[
0.01\left[
\left(\frac2{0.8848^3}+\frac{0.205}{0.8848^2}\right)(1.236)(0.20)
+A_1+0.01B_2\right]<0.008285.
\tag{14}
\]

To justify this, integrate \(f_0''(w_b)w_b'\) from \(\theta_0\) to \(\theta\), then add the bounds on \(H'\) and the translation of \(f_0'\). The translated drop in this taper interval is at least \((5/8)(0.15)^2=0.0140625\). Therefore the whole taper has a strict phase gap greater than \(0.0057\).

Outside the two angular neighborhoods of radius \(0.20\) around the base saddles,

\[
|\cos\theta-\alpha|
\ge\sqrt{1-\alpha^2}\sin(0.20)-\alpha(1-\cos(0.20))>0.195.
\]

Combining (4), (5), and (7), the gap below the perturbed saddle is greater than

\[
(0.99)(0.978)(0.195)^2-0.021-0.011
=0.0048165655>0.004.
\tag{15}
\]

Apply the conjugate modification at the lower saddle. The homotopy that gradually turns on both translations stays in \(|w|>0.58\), so it crosses neither pole and preserves both winding numbers. The resulting closed contour is therefore homologous to the base cycle; it need not be simple. It passes through the two full saddles, has strictly negative real curvature there, and is separated from their common real phase everywhere else. This proves that both conjugate saddle contributions occur on the exact cycle; their occurrence is not inferred from root locations or from a choice of steepest-descent cycles.

For (2), the local amplitudes never vanish. For growing order, they and their derivatives are uniformly bounded on the contour for \(\delta\in[0,1]\); the adjacent order can be treated with \(\delta\in[1,2]\). Ordinary local Gaussian integration therefore supplies nonzero conjugate leading coefficients with a uniform relative expansion for each individual contribution. Their sum can vanish at individual energies, so a pointwise lower bound for the real transform does not follow without an absolute-energy-window argument.

## Rate consequence

The geometric result gives the unnormalized minus-transform saddle rate

\[
\Re\Psi_{u,\eta}(z_*;u^{-2})
>-u(u^{-2}+\beta)-\eta\log R-0.011M.
\tag{16}
\]

Turning this into an actual exterior absolute-pairing rate additionally requires checking the plus-transform gap, the adjacent-order coefficient after zero normalization, and a fixed-energy-window average of the conjugate oscillation. Those checks are not replaced by the contour lemma.

All elementary exponential, hyperbolic, and trigonometric bounds used above follow from Taylor series with a geometric bound on the remainder. The remaining displayed decimal inequalities compare explicit rational numbers.

The normalization and actual exterior pairing are proved in [heat-tail-lower.md](heat-tail-lower.md). The full argument passed [independent review](../work/heat-tail-independent-review.md); the [exact checker](verify-heat-cycle.py) and [certificate](heat-cycle-certificate.json) retain the finite arithmetic scope.
