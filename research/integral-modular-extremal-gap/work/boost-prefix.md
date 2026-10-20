# Boosted-prefix ceiling

This note proves an obstruction to closing the positive-prefix construction in
[gap-preserving-smoothing.md](gap-preserving-smoothing.md) merely by extending
its unchanged prefix beyond the eventual positivity threshold. The obstruction
uses the actual positive input and the first modular derivative. It does not
bound the gap of the full spectral class.

## Statement

Write \(a=(c-1)/12\), and let \(\nu_a\) be an admissible positive real primary
measure with shifted gap at least \(\kappa a\), for a fixed \(\kappa>0\).
Integrality and parity are unnecessary. Let \(w_a\) be an even probability
measure supported on \([-T_a,T_a]\), with
\[
 T_a\longrightarrow0,\qquad
 m_2(a)=\int t^2\,dw_a(t).
 \tag{1}
\]
The positive boost \(\mathcal L_{w_a}\nu_a\) is the one defined in
[asymptotic-transfer.md](asymptotic-transfer.md).

Fix \(b>1\). If a positive canonical spectrum at the original charge agrees
exactly with \(\mathcal L_{w_a}\nu_a\) throughout \(E\le ba\), then necessarily
\[
 m_2(a)
 \le C_{\kappa,b}a^{-2}
 \exp\!\left[
 -2\pi(\sqrt b-1)^2a
 +4\pi(e^{T_a}-1)\sqrt b\,a
 \right].
 \tag{2}
\]
Consequently such a completion is impossible if \(m_2(a)=e^{-o(a)}\).
The conclusion concerns an immutable boosted prefix, including its weights;
it permits no reweighting inside that prefix.

In particular the adapted smoothing kernel in
[onset-comparison.md](onset-comparison.md), whose variance is of order
\(T_a^3/a\), cannot yield a globally positive canonical spectrum by preserving
its entire prefix up to its proved \(O(a/T_a^2)\) positivity onset when
\(|\log T_a|=o(a)\). Earlier positive preconditioning is necessary for that route.

## Exact first derivative

Use the reduced partition function
\[
 F(x+iy)=\sqrt y\left(V_a(x,y)+P_\nu(x,y)\right).
\]
At \(x=0,y=1\), modular invariance gives
\[
 \int w(E)\,d\nu(E,J)=W_a,\qquad
 w(E)=(4\pi E-1)e^{-2\pi E},
 \tag{3}
\]
where
\[
 \begin{aligned}
 \psi(E)&=-w(E),\\
 v_a&=\delta_{(-a,0)}
       -\delta_{(1-a,1)}-\delta_{(1-a,-1)}
       +\delta_{(2-a,0)},\\
 W_a&=\langle\psi,v_a\rangle\\
 &=4\pi(a+r_v)e^{2\pi a}(1-e^{-2\pi})^2,\qquad
 r_v=\frac1{4\pi}+\frac{2e^{-2\pi}}{1-e^{-2\pi}}.
 \end{aligned}
 \tag{4}
\]
These expressions include the two null-vector subtractions.

The exact boost acts on both vacuum and primary data and preserves modular
invariance. Therefore
\[
 \int w(E)\,d(\mathcal L_w\nu_a)
   =\int F_a(t)\,dw(t),\qquad
 F_a(t)=\langle\psi,\mathcal L_t v_a\rangle.
 \tag{5}
\]
All these integrals converge absolutely. The input's thermal summability and
the compact boost support suffice.

We next obtain a lower bound for (5) without a fourth-order remainder.

## Uniform convexity of the boosted vacuum

Put
\[
 P(r)=(1+4\pi r)e^{2\pi r},\quad
 d_a=\sqrt{a(a-2)},\quad
 r_\pm(t)=(a-1)\cosh2t\pm d_a\sinh2t.
\]
For \(a\ge4\),
\[
 F_a(t)=\frac12\sum_{\sigma=\pm1}
 \left\{
 P(ae^{2\sigma t})-2P(r_\sigma(t))
 +P((a-2)e^{2\sigma t})
 \right\}.
 \tag{6}
\]
If \(r(t)>0\) satisfies \(r''=4r\) and
\((r')^2=4(r^2-J^2)\), then
\[
 \frac{d^2}{dt^2}P(r(t))
 =e^{2\pi r}
 \left[
 A(r)-(80\pi^2+64\pi^3r)J^2
 \right],
 \quad
 A(r)=48\pi r+112\pi^2r^2+64\pi^3r^3.
 \tag{7}
\]
The second derivative is positive when \(r>|J|\), since its expression
before collecting terms is
\(4rP'(r)+4(r^2-J^2)P''(r)\).

Set \(X_\sigma=ae^{2\sigma t}\). For \(|t|\le1/8\),
\[
 X_\sigma-r_\sigma
 =\cosh2t+\sigma(a-d_a)\sinh2t>\frac12.
 \tag{8}
\]
Indeed \(1<a-d_a\le6/5\) for \(a\ge4\), while
\(\sinh(1/4)<1/3\). Since \(A\) is increasing on the positive real axis,
(7) gives
\[
 \big(P(r_\sigma(t))\big)''
 \le e^{-\pi}\big(P(X_\sigma(t))\big)''.
 \tag{9}
\]
The last term in (6) has positive second derivative. Using
\(1-2e^{-\pi}>1/2\), and then convexity of
\(s\mapsto e^{3s+2\pi a e^s}\), yields
\[
 \begin{aligned}
 F_a''(t)
 &\ge\frac14\sum_{\sigma=\pm1}e^{2\pi X_\sigma}A(X_\sigma)\\
 &\ge32\pi^3a^3e^{2\pi a}.
 \end{aligned}
 \tag{10}
\]
Also \(W_a\le5\pi a e^{2\pi a}\) for \(a\ge4\).
Since \(F_a\) is even, integration of (10) proves the convenient bound
\[
 F_a(t)-W_a\ge3\pi^2a^2W_a\,t^2
 \qquad(a\ge4,\ |t|\le1/8).
 \tag{11}
\]
Thus for every such averaging measure,
\[
 \Delta W_a:=
 \int w\,d(\mathcal L_w\nu_a)-W_a
 \ge3\pi^2a^2m_2(w)W_a.
 \tag{12}
\]
This is an exact positive excess. In particular, an estimate based only on
small total variation of the vacuum restoration does not remove the excess.

## Actual-input thermal tail

Write \(P_\nu(y)=\int e^{-2\pi yE}\,d\nu(E,J)\).
Since the input gap is at least \(\kappa a\), (3) gives, for sufficiently
large \(a\),
\[
 P_\nu(1)\le\frac{W_a}{4\pi\kappa a-1}
 \le C_\kappa e^{2\pi a}.
 \tag{13}
\]
At imaginary modulus the exact vacuum term is
\(V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2>0\).
Modular invariance and positivity therefore imply
\[
 P_\nu(y)
 =y^{-1}\!\left[P_\nu(1/y)+V_a(1/y)\right]-V_a(y)
 \le C_\kappa y^{-1}e^{2\pi a/y},
 \qquad0<y\le1.
 \tag{14}
\]
For the positive boosted measure \(\beta=\mathcal L_w\nu_a\), its support
map satisfies \(E_t\ge e^{-2T}E\), so
\[
 P_\beta(s)\le P_\nu(se^{-2T}).
 \tag{15}
\]
Fix \(B=ba\) and let \(s=e^T/\sqrt b<1\). For sufficiently large \(a\),
\(B\ge[2\pi(1-s)]^{-1}\). Since
\(E\mapsto E e^{-2\pi(1-s)E}\) decreases on \(E\ge B\),
\[
 \begin{aligned}
 R_B&:=\int_{E>B}w(E)\,d\beta\\
 &\le4\pi B e^{-2\pi(1-s)B}P_\beta(s)\\
 &\le C_{\kappa,b}a
 \exp\!\left[-2\pi ba+4\pi e^T\sqrt b\,a\right].
 \end{aligned}
 \tag{16}
\]
For \(T\to0\), the constants are uniform in the input spectrum and in \(a\).
Dividing by \(W_a\ge c\,a e^{2\pi a}\) gives
\[
 \frac{R_B}{W_a}\le C_{\kappa,b}
 \exp\!\left[
 -2\pi(\sqrt b-1)^2a
 +4\pi(e^T-1)\sqrt b\,a
 \right].
 \tag{17}
\]

## Positive completion

Suppose a positive primary measure \(\eta\) has the original canonical vacuum,
is modular, and agrees with \(\beta\) on \(E\le B\). Its positive tail lies
above \(B>1/(4\pi)\), where \(w>0\). Hence (3) and (5) force
\[
 W_a\ge\int_{E\le B}w\,d\eta
 =W_a+\Delta W_a-R_B,
 \qquad\text{so}\qquad
 \Delta W_a\le R_B.
 \tag{18}
\]
Combining (12) and (17) proves (2).

No assumption on the tail's discreteness, integrality, or detailed density was
used. The obstruction already applies to positive continuous completions.
It leaves open changes in the finite band around \(E=a\), exactly where the
first-derivative thermal mass is concentrated. Such changes are permitted by
the finite-band Gram construction in
[canonical-initialization.md](canonical-initialization.md).

This is a new analytic deduction, not an independently reviewed theorem. It
does not change the currently proved bounds on \(\gamma_{\mathbb Z}\).
