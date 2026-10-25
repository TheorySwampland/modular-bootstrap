# Warm contact elimination and retained positive energy

Eliminating an intermediate annulus from the full obstacle operator gives exactly the same obstacle operator at the larger inner cutoff. For the actual source, its new warm forcing is the larger-band minimum initializer. Thus unconstrained clearing simply moves the signed collar. The restricted obstacle differs by retaining a positive continuum, and its precise warm contribution is given below.

The full-clearing inverse cost in the earlier restricted estimate has attained root-energy rate $R_b=4\pi\sqrt{b(1+b)}$. That expensive rate comes from a positive source pairing. An obstacle repair can be cheaper by retaining almost all of that positive inverse energy. These identities do not establish the required sign on the warm annulus or a below-cap full-annulus repair.

The [entry](../ENTRY.md) was read in full. The inputs are the exact restricted inverse and actual energy increment in [source-sensitive contact band](source-sensitive-contact-band.md), the positive soft-window pairing in [positive-cone coercivity](positive-cone-coercivity.md), and the nested initializer in [intrinsic initialization](intrinsic-initialization.md). The energy-only transfer criterion is [energy and annulus floor](energy-floor-integer-transfer.md). These are new deductions from the full operator, without a kernel sign approximation. They await independent review.

## Exact warm Schur operator

Fix $D<B<C$ and write

$$
A=\Omega_B\setminus\Omega_D,\qquad
Y=\Omega_C\setminus\Omega_B,\qquad
X=A\sqcup Y.
\tag{WCE-1}
$$

After clearing $\Omega_D$, decompose the Schur operator and threshold price as

$$
S_{D,C}=\begin{pmatrix}S_A&K\\K^*&S_Y\end{pmatrix},
\qquad \zeta_D=\begin{pmatrix}z_A\\z_Y\end{pmatrix},
\qquad S_A=S_{D,B}.
\tag{WCE-2}
$$

Put $\Gamma=\mathfrak c_D-\mathfrak c_C$, $\delta=\mathfrak c_B-\mathfrak c_C$, and $T=S_{D,C}-\zeta_D\otimes\zeta_D/\Gamma$. The threshold update and the previously proved restricted inverse are

$$
h_A=S_A^{-1}z_A=\zeta_B|_A,
\qquad z_B:=z_Y-K^*h_A=\zeta_B|_Y,
\qquad
T_A^{-1}=S_A^{-1}+\frac{h_A\otimes h_A}{\delta}.
\tag{WCE-3}
$$

Block multiplication gives the two useful exact identities

$$
\boxed{
\begin{aligned}
T_{YA}T_A^{-1}
&=K^*S_A^{-1}-\frac{z_B\otimes h_A}{\delta},\\
T_Y-T_{YA}T_A^{-1}T_{AY}
&=S_{B,C}-\frac{z_B\otimes z_B}{\delta}
=T_{B,C}.
\end{aligned}}
\tag{WCE-4}
$$

Here $S_{B,C}=S_Y-K^*S_A^{-1}K$. Thus warm elimination retains both the actual screened kernel and the exact larger-band threshold projection. It does not improve the obstacle operator by discarding either term.

## Actual forcing after elimination

Let $r_D=r_{D,C}$ be the actual compact minimum initializer with the protected atom still at $D$. With zero floor, its unconstrained correction $-T_A^{-1}(r_D|_A)$ clears $A$ and produces precisely the larger-band compact minimum $r_B=r_{B,C}$. Consequently

$$
\boxed{r_D|_Y-T_{YA}T_A^{-1}(r_D|_A)=r_B|_Y.}
\tag{WCE-5}
$$

The new initializer clears $\Omega_B$ while keeping the prescribed atom at $D$; the atom is not moved to $B$.

For a general chosen floor $f_*$, use $f=r_D-f_*$. The exact warm forcing is

$$
f_B=f_Y-T_{YA}T_A^{-1}f_A.
\tag{WCE-6}
$$

In particular, for $f_*=\varepsilon\rho_a^{(1)}$, it equals
$r_B|_Y-\varepsilon\rho_a^{(1)}|_Y+
\varepsilon T_{YA}T_A^{-1}(\rho_a^{(1)}|_A)$.
This records the floor forcing rather than incorrectly identifying it with the zero-floor larger-band initializer.

Let $w_A\ge0$ minimize the restricted obstacle objective, and let

$$
p_A=f_A+T_Aw_A\ge0,\qquad
\langle w_A,p_A\rangle_A=0.
\tag{WCE-7}
$$

The complete warm residual after this actual correction is

$$
\boxed{
g_Y=f_Y+T_{YA}w_A
=f_B+T_{YA}T_A^{-1}p_A.}
\tag{WCE-8}
$$

For zero floor, this is $r_B|_Y$ plus the exact screened transfer of the retained positive continuum $p_A$. Formula (WCE-4) displays that transfer as its screened kernel contribution minus its intrinsic threshold-price contribution.

The restricted correction solves the full-annulus obstacle problem if and only if $g_Y\ge0$ almost everywhere. Indeed, extending $w_A$ by zero to $Y$ already gives complementarity on $A$, while the missing warm variational inequality is exactly $g_Y\ge0$. The retained profile in (WCE-8), rather than the original warm canonical positivity by itself, is what must compensate the larger-band signed response.

## Attained cost of exact floor replacement

Set $D=\kappa a$, $B=ba$, $C=\beta a$, with $\kappa=.15$ and $\kappa<b<\beta=.36$. Fix $0\le\varepsilon<1$ and put $f_A=(r_D-\varepsilon\rho_a^{(1)})|_A$. Define

$$
E_{\rm clear}(A,\varepsilon)
=\langle f_A,T_A^{-1}f_A\rangle_A,
\qquad
R_b=4\pi\sqrt{b(1+b)}.
\tag{WCE-9}
$$

This is the energy needed to replace the entire response on $A$ by exactly the chosen floor, while preserving the inner data and threshold. The source-sensitive theorem gives its root-energy upper rate $R_b$. The matching lower rate follows from the actual positive soft-window pairing.

Specifically, take the clipped nonnegative annulus test $v_a=-U_{ba}$ on $A$, with its last unit turning interval removed as in the positive-cone note. Its support lies in $A$. That note proves

$$
\langle f_A,v_a\rangle_A
=e^{L(b)a+o(a)}>0,
\qquad
0<\langle v_a,T_Av_a\rangle_A
\le e^{-8\pi ba+o(a)},
\quad
L(b)=R_b-4\pi b.
\tag{WCE-10}
$$

Inverse Cauchy--Schwarz gives
$E_{\rm clear}\ge\langle f_A,v_a\rangle^2/
\langle v_a,T_Av_a\rangle$.
Together with the upper bound, this proves

$$
\boxed{
\lim_{a\to\infty}a^{-1}\log\sqrt{E_{\rm clear}(A,\varepsilon)}
=R_b.}
\tag{WCE-11}
$$

For zero floor, the exact initializer identity also gives
$E_{\rm clear}(A,0)=Q(q_{B,C})-Q(q_{D,C})$.
Since the smaller initializer has strictly smaller root-energy rate, $q_{B,C}$ itself has attained root-energy rate $R_b$, with the atom fixed at $D$.

The sign in (WCE-10) is essential: exact replacement pays to remove a large positive source budget. It does not give a lower bound of rate $R_b$ for a positivity-only repair. The restriction $\varepsilon<1$ is also essential to this attained argument. At $\varepsilon=1$, the leading canonical annulus contribution can cancel; (WCE-11) is not asserted for exact canonical replacement.

## Energy retained by the positive profile

The restricted obstacle has a sharper exact identity than its full-clearing upper bound. Since $w_A=T_A^{-1}(p_A-f_A)$ and $\langle w_A,p_A\rangle=0$,

$$
\boxed{
E_{\rm repair}(A,\varepsilon)
=\langle w_A,T_Aw_A\rangle
=E_{\rm clear}(A,\varepsilon)
-\langle p_A,T_A^{-1}p_A\rangle.}
\tag{WCE-12}
$$

The second term is the inverse energy of the retained nonnegative excess above the floor. If the actual restricted repair has upper root-energy rate $G<R_b$, then (WCE-11)--(WCE-12) force

$$
\frac{\langle p_A,T_A^{-1}p_A\rangle}
{E_{\rm clear}(A,\varepsilon)}
=1-O\!\left(e^{-2(R_b-G)a+o(a)}\right).
\tag{WCE-13}
$$

Thus an affordable repair must retain almost all of this large inverse energy instead of paying the exact-replacement cost. This is a constraint on the actual retained profile, not merely its ordinary positive mass.

There is a related statement for any admitted band-preserving threshold-free correction $\eta$, whether or not it is the restricted minimizer. If $y_A=(P\eta)|_A$, the minimum-energy lift identity implies

$$
\langle y_A,T_A^{-1}y_A\rangle_A\le Q(\eta).
\tag{WCE-14}
$$

Hence, if its root-energy upper rate is $G<R_b$, the actual final excess $p_A=f_A+y_A$ satisfies
$\|p_A\|_{T_A^{-1}}/\|f_A\|_{T_A^{-1}}=1+O(e^{-(R_b-G)a+o(a)})$.
This comparison does not assume that the final excess is positive; positivity is the additional requirement of the desired repair.

The full-annulus task is therefore to retain such a positive profile while making its exact warm transfer in (WCE-8) nonnegative. The identities expose the required source correlation and why simply clearing a larger band recreates a signed collar. They do not supply the sign or the below-cap energy bound needed by the integer-transfer criterion.
