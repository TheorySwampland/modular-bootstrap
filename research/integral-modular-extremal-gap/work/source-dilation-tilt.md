# Signed source dilation at the vacuum saddle

Date: 2026-10-20. Status: a rigorous obstruction to treating the source's signed dilation law as a positive tilted probability. This is not a sign theorem for its dressed Virasoro functional. The distinction matters because the actual positive-law sign theorem in [Positive dilation obstruction](positive-dilation-obstruction.md) cannot be applied to this source by checking only the local saddle curvature.

The [entry](../ENTRY.md) was read in full. The dressed functional and its absolute interchange are established in [Mellin transfer and the complete Virasoro vacuum](mellin-transfer-obstruction.md). Here the small parameter tends to zero only to establish properties of a fixed admissible dilation law; the charge asymptotic, if subsequently studied, takes \(c\to\infty\) with that law fixed.

## Source

Use the signed shell in Chapter 1, §4, equations (34)–(36) of [Ten Proofs](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), with its convenient choices
\[
a_0=\epsilon^2,\qquad A=\log(1/\epsilon),\qquad
B=\epsilon^{-3},\qquad
u_0=1+\epsilon/4,\qquad U=1+\epsilon/2,
\]
\[
Q=e^{-3\epsilon B/8},\qquad b(u)=1-2\epsilon(1+u),
\]
\[
w_s(u)=-\frac{b(u)e^{-2u}}{2u^2\cosh u}\,
\mathbf1_{[a_0,A]}(u),\qquad
w_B(u)=\frac Q{\cosh u}\,\mathbf1_{[B,B+1]}(u),
\qquad w=w_s+w_B.
\tag{1}
\]
For sufficiently small \(\epsilon>0\), \(b\) is positive on its interval. Define
\[
m(z)=\int_0^\infty w(u)(\cosh(uz)-1)\,du,
\qquad
\int_{\mathbb R}e^{zs}\,d\nu_c(s)=e^{cm(z)}.
\tag{2}
\]
The compact signed compound Poisson construction in the companion note makes \(\nu_c\) a finite signed measure, with every exponential absolute moment. In particular, (2) is an exact transform identity for all complex \(z\).

Write
\[
S(\beta)=\sum_{n\ge1}\frac n{e^{n\beta}-1},
\qquad
\mathcal A(\beta)=1+4\beta S(\beta),
\qquad
\beta(z)=2\pi e^{2m'(z)}.
\tag{3}
\]
The dressed vacuum's real critical equation is
\[
z=\mathcal A(\beta(z)).
\tag{4}
\]
The eta identity gives \(\mathcal A(2\pi)=\pi/3\), while \(\mathcal A\) is strictly decreasing and tends to \(1\) at infinity.

## Saddle location

For all sufficiently small \(\epsilon\), equation (4) has a unique root \(z_v\) in \((u_0,U)\). At that root,
\[
\beta_v:=\beta(z_v)
=\log(1/\epsilon)+\log\log(1/\epsilon)+O(1),
\tag{5}
\]
\[
m''(z_v)>0.
\tag{6}
\]
Thus the saddle is in the transition interval of the source's shell construction. It is not in the remote region \(z\ge U\).

To prove this, split \(m=m_s+m_B\). Uniformly for \(z\in[u_0,U]\), dominated convergence and the elementary negative-shell integral give
\[
m_s'(z)=-\frac12\log\frac\pi2+o(1),
\qquad
|m_s''(z)|\le C.
\tag{7}
\]
For the first limit, the limiting integrand is
\(-e^{-2u}\tanh u/(2u)\); the cutoff and taper errors vanish. The uniform second bound follows directly from the integrable majorant for
\(e^{-2u}\cosh(zu)/(2\cosh u)\).

The remote shell satisfies
\[
m_B'(u_0)=O\!\left(B e^{-\epsilon B/8}\right)=o(1),
\qquad
m_B'(U)\ge c B e^{\epsilon B/8}\longrightarrow\infty.
\tag{8}
\]
Consequently, \(\beta(u_0)\to4\), so
\[
\mathcal A(\beta(u_0))-u_0
\longrightarrow \mathcal A(4)-1>0.
\]
At the other endpoint, \(\mathcal A(\beta(U))-U<0\) for small \(\epsilon\), because \(\beta(U)\) grows faster than every power of \(1/\epsilon\). A root exists by continuity.

At any root in this interval,
\[
\epsilon/4\le\mathcal A(\beta)-1\le\epsilon/2.
\]
Since
\[
\mathcal A(\beta)-1
=4\beta e^{-\beta}(1+O(e^{-\beta}))
\qquad(\beta\to\infty),
\]
this proves (5). Put
\[
R(z)=m_B'(z)=\int_B^{B+1}u w_B(u)\sinh(zu)\,du.
\]
At every such root, (5) and (7) imply
\[
R(z)=m'(z)-m_s'(z)
=\frac12\log\log(1/\epsilon)+O(1).
\tag{9}
\]
Also,
\[
m_B''(z)
=\int_B^{B+1}u^2w_B(u)\cosh(zu)\,du
\ge B R(z).
\]
Thus \(m''(z)>0\) at every root. The derivative of the left-to-right crossing function
\(\mathcal A(\beta(z))-z\) is strictly negative there. A continuous differentiable function cannot have two distinct zeros while crossing strictly from positive to negative at every zero. This proves uniqueness in \((u_0,U)\), as well as (6). No assertion about other real roots outside this interval is needed below.

## Resonant frequency

Despite (6), the exponential tilt at \(z_v\),
\[
d\nu_c^{z_v}(s)=e^{z_vs-cm(z_v)}\,d\nu_c(s),
\tag{10}
\]
is not a nonnegative probability measure, for any \(c>0\).

Its total mass is one. Its characteristic function has modulus
\[
\left|\int e^{its}\,d\nu_c^{z_v}(s)\right|
=\exp\!\left[-c\,D_{z_v}(t)\right],
\]
\[
D_z(t)=m(z)-\operatorname{Re}m(z+it)
=\int_0^\infty
w(u)\cosh(zu)(1-\cos(tu))\,du.
\tag{11}
\]
Take the frequency
\[
t_B=\frac{2\pi}{B}.
\tag{12}
\]
There is an absolute \(\kappa>0\) such that, for every sufficiently small \(\epsilon\),
\[
D_{z_v}(t_B)\le-\frac{\kappa}{B^2}<0.
\tag{13}
\]

For the negative contribution, restrict the integral to \([1/2,1]\), which lies inside \([a_0,A]\). On that fixed interval, the taper is at least \(1/2\), and
\[
|w_s(u)|\cosh(z_vu)\ge c_1u^{-2}.
\]
For sufficiently large \(B\),
\[
1-\cos(t_Bu)\ge c_2t_B^2u^2.
\]
Hence the whole negative shell contributes at most \(-c_3/B^2\).

On the remote interval, \(t_Bu=2\pi+t_B(u-B)\), so
\[
0\le1-\cos(t_Bu)\le\frac{2\pi^2}{B^2}.
\]
Moreover, since \(z_v>1\) and \(u\ge B\),
\[
\int_B^{B+1}w_B(u)\cosh(z_vu)\,du
\le\frac2B R(z_v).
\]
Using (9), the positive shell therefore contributes at most
\[
\frac{C\,[1+\log\log(1/\epsilon)]}{B^3}
=o(B^{-2}).
\tag{14}
\]
Combining the two estimates proves (13).

It follows that
\[
\boxed{
\left|\int e^{it_Bs}\,d\nu_c^{z_v}(s)\right|
\ge e^{c\kappa/B^2}>1.
}
\tag{15}
\]
Every probability characteristic function has modulus at most one. Thus the tilted measure in (10) is genuinely signed. The same conclusion holds at the reflected point \(-z_v\), since \(m\) is even.

## Consequence

The local curvature \(m''(z_v)>0\) does not justify a positive tilted central limit argument. The source's negative shell wins at a frequency where its distant positive shell is almost exactly resonant. In fact the offending modulus grows exponentially with the charge once \(\epsilon\) is fixed.

This does not prove that the dressed vacuum is negative, or that the signed source cannot produce a useful upper functional. The actual integral also includes the eta carrier; that carrier can provide damping absent from the dilation transform alone. A sign proof for this source must control the combined carrier and signed transform, including frequencies such as (12). The positive-law theorem and the present signed-law diagnostic therefore have different scopes.

No numerical scan, new gap bound, or unproved transfer of the source's original saddle theorem is used here.
