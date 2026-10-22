# Separated thermal control

Two separated groups of actual occupied integer nodes give an affordable exact correction of the first and third radial crossing coordinates near the energy of a fresh rounding source. The first coordinate is preserved exactly when its required correction is zero. The construction uses a monotone one-dimensional equation after an exact change of control coordinates, with explicit mass, movement, and curvature bounds.

Unlike the coincident-pair mechanism in [thermal-pair-obstruction.md](thermal-pair-obstruction.md), the separated groups have a nonzero linear response after the first coordinate is protected. Unlike a remote-tail correction, their energies stay within a fixed distance of the source. The occupied masses needed for the resulting bound follow from [boundary-capacity.md, Theorem 1](boundary-capacity.md), under its stated canonical-input hypotheses.

This is a two-coordinate operation. Additional higher old jets are not preserved by the construction.

## Physical coordinate

Write $\beta=2\pi$, $x=2\beta E=4\pi E$, and use the physical radial tests

$$
\psi(E)=(1-x)e^{-x/2},\qquad
\Phi(E)=e^{-x/2}L_3(x),
$$

$$
L_3(x)=1-3x+\frac32x^2-\frac16x^3.
\tag{1}
$$

For $x>3$, let

$$
p(E)=\psi'(E)=\beta(x-3)e^{-x/2}>0,
\qquad
r(E)=\frac{\Phi'(E)}{\psi'(E)}.
$$

Direct calculation gives

$$
r(E)=\frac{x^2}{6}-2x+3+\frac2{x-3},
$$

$$
r'(E)=\frac{2\beta}{3}
\left[x-6-\frac6{(x-3)^2}\right]>0
\quad(x\ge7),
\tag{2}
$$

and

$$
r''(E)=\frac{4\beta^2}{3}
\left[1+\frac{12}{(x-3)^3}\right]>0.
$$

The logarithmic derivative

$$
\ell(E)=\frac{\psi''(E)}{\psi'(E)}
=-\beta+\frac{2\beta}{x-3}
\tag{3}
$$

satisfies $|\ell(E)|\le\beta$ and $p'(E)\le0$ for $x\ge5$.

## Actual separated group

Choose one fixed integer spin $J_0$. The two groups consist of actual current nodes, with their existing positive integer multiplicities, in

$$
I_-=[R-W,R+W],\qquad
I_+=[R+\Delta-W,R+\Delta+W].
\tag{4}
$$

Their masses are the actual integers

$$
M_\pm=\sum_{i\in I_\pm}d_i>0.
$$

Choose a permitted movement radius $h>0$ such that

$$
\Delta>2W+2h,
\tag{5}
$$

and every expanded window remains above the original gap, above $|J_0|$, and in $2\beta E\ge7$. Translate all nodes in the lower group by $u$ and all nodes in the upper group by $v$, with $|u|,|v|\le h$. The groups need not contain coincident nodes or have any prescribed microscopic spacing.

Define their exact increments

$$
F_\pm(t)=\sum_{i\in I_\pm}d_i
[\psi(E_i+t)-\psi(E_i)],
$$

$$
G_\pm(t)=\sum_{i\in I_\pm}d_i
[\Phi(E_i+t)-\Phi(E_i)].
\tag{6}
$$

Set

$$
A_\pm=F_\pm'(0),\qquad
m_\pm=\inf_{|t|\le h}F_\pm'(t)>0,
$$

$$
\bar r_\pm(t)=\frac{G_\pm'(t)}{F_\pm'(t)}
=\frac{\sum_{i\in I_\pm}d_ip(E_i+t)r(E_i+t)}
{\sum_{i\in I_\pm}d_ip(E_i+t)}.
\tag{7}
$$

These quantities are computed from the actual group. The high-energy monotonicity of $p$ also gives

$$
m_\pm=F_\pm'(h)\ge e^{-\beta h}A_\pm
\ge M_\pm p_*\,e^{-\beta h},
$$

and, more directly,

$$
m_\pm\ge M_\pm p_*,\qquad
p_*:=p(R+\Delta+W+h).
\tag{8}
$$

Only the final direct bound is used below; it is uniform for both groups.

The separated ratio gap

$$
d_*:=r(R+\Delta-W-h)-r(R+W+h)>0
\tag{9}
$$

satisfies

$$
\bar r_+(v)-\bar r_-(u)\ge d_*
\qquad(|u|,|v|\le h).
\tag{10}
$$

In particular, the actual derivative matrix is

$$
\begin{pmatrix}
A_-&A_+\\
A_-\bar r_-(0)&A_+\bar r_+(0)
\end{pmatrix},
\tag{11}
$$

with determinant $A_-A_+[\bar r_+(0)-\bar r_-(0)]\ge A_-A_+d_*>0$. This lower bound uses occupied group mass and separated energy ranges, not a pointwise density assumption.

## Exact nonlinear criterion

Let $(c_1,c_3)$ be the required increases in the current primary sums of $(\psi,\Phi)$. These are the negatives of their full current residuals, including all known offsets. A nonzero known first-coordinate residual is not discarded.

Assume

$$
|c_1|\le\frac h4m_-.
\tag{12}
$$

Because $F_-$ is strictly increasing, there is a unique $u_0=F_-^{-1}(c_1)$ with $|u_0|\le h/4$. Define the exact protected third-coordinate innovation

$$
\zeta=c_3-G_-(u_0).
\tag{13}
$$

If

$$
\boxed{
|\zeta|\le\frac h4d_*\min(m_-,m_+),
}
\tag{14}
$$

then there are unique group shifts along the following control path which solve both equations exactly:

$$
F_-(u)+F_+(v)=c_1,\qquad
G_-(u)+G_+(v)=c_3.
\tag{15}
$$

To prove this, use the first-coordinate increments themselves as controls:

$$
u(t)=F_-^{-1}(c_1-t),\qquad
v(t)=F_+^{-1}(t).
$$

For $|t|\le h\min(m_-,m_+)/4$, these inverses exist, with $|u(t)|\le h/2$ and $|v(t)|\le h/4$. The first equation in (15) holds identically. The third-coordinate response

$$
K(t)=G_-(u(t))+G_+(v(t))
$$

satisfies

$$
K'(t)=\bar r_+(v(t))-\bar r_-(u(t))\ge d_*.
\tag{16}
$$

Since $K(0)=G_-(u_0)$, condition (14) puts $c_3$ between the two endpoint values of $K$. The intermediate value theorem and strict monotonicity give the asserted solution. Its transfer obeys $|t|\le|\zeta|/d_*$, yielding the explicit movement bounds

$$
\boxed{
|u|\le\frac{|c_1|+|\zeta|/d_*}{m_-},\qquad
|v|\le\frac{|\zeta|}{d_*m_+}.
}
\tag{17}
$$

This is an exact finite-movement construction, rather than an existence claim based on an unspecified inverse-function constant.

When $c_1=0$, the entire operation preserves the first thermal sum on the selected spin row. It consequently also preserves every convergent moment of the form $\psi(E)c(J)$, because all moving nodes have the same spin.

## Curvature and linear innovation

On each enlarged group window, define

$$
L_\pm=
\sup r'(E)
+\frac14\operatorname{osc}(r)\operatorname{osc}(\ell).
\tag{18}
$$

Differentiating the weighted average in (7) gives the exact identity

$$
\bar r_\pm'(t)
=\mathbb E_{p,t}[r']
+\operatorname{Cov}_{p,t}(r,\ell).
$$

The range bound for covariance proves $|\bar r_\pm'|\le L_\pm$. Hence

$$
\left|\zeta-
\bigl[c_3-\bar r_-(0)c_1\bigr]\right|
\le\frac{L_-}{2m_-}|c_1|^2.
\tag{19}
$$

This provides a checkable sufficient version of (14) in terms of the actual linear innovation and a quadratic remainder. Along the exact first-preserving path,

$$
|K''(t)|\le\frac{L_-}{m_-}+\frac{L_+}{m_+}.
\tag{20}
$$

For fixed $W,\Delta,h$ and large $R$, equations (2)--(3) imply $L_\pm=O(R)$; the covariance contribution is $O(R^{-1})$. These are explicit curvature bounds on the selected groups.

## Movement and thermal budget

Counting repeated unit labels with multiplicity, the physical squared movement is exactly $M_-u^2+M_+v^2$. Equation (17) gives

$$
\boxed{
\|\Delta E\|_2^2
\le
\frac{M_-}{m_-^2}(|c_1|+|\zeta|/d_*)^2
+\frac{M_+}{m_+^2}(|\zeta|/d_*)^2.
}
\tag{21}
$$

For fixed geometric parameters, let $\delta=\Delta-2W-2h>0$. Then

$$
p_*\asymp R e^{-\beta R},\qquad
d_*\ge r'(R-W-h)\delta\asymp R\delta.
\tag{22}
$$

Consequently the scaled actual source budget

$$
\mathcal B_R=e^{\beta R}
\left(\frac{|c_1|}{R}+\frac{|\zeta|}{R^2\delta}\right)
$$

controls the movements by

$$
\|\Delta E\|_\infty\le\frac{C\mathcal B_R}{\min(M_-,M_+)},
\qquad
\|\Delta E\|_2\le
C\mathcal B_R\sqrt{M_-^{-1}+M_+^{-1}}.
\tag{23}
$$

The constants depend on the fixed geometry. For every thermal rate $s>0$, the same finite operation has

$$
\left|\sum_{\rm donors}d_i
\bigl(e^{-s(E_i+\Delta E_i)}-e^{-sE_i}\bigr)\right|
\le Cs e^{sh}e^{-s(R-W)}\mathcal B_R.
\tag{24}
$$

This follows from the mean-value theorem and $M_-|u|+M_+|v|\le C\mathcal B_R$. Integer multiplicities, integer spin, the original gap, and the physical cone are preserved by the chosen movement margins. Only finitely many labels move, so local finiteness and all-temperature convergence persist.

Equation (21) concerns physical $\ell^2$ movement. Any additional normalization in a permanent node chart must use that chart's actual available scales.

## Occupied mass of the actual input

The following input is imported from [boundary-capacity.md, Theorem 1](boundary-capacity.md), without replacing actual nodes by a density model. Fix $a\ge4$ and an admissible positive real canonical spectrum with common shifted gap $g>1/(4\pi)$. At each sufficiently large center $z$ in any fixed integer row $J_0$,

$$
\nu_{J_0}([z-6,z+6])
\ge\frac{c}{\sqrt{z^2-J_0^2}}
\exp\left[2\pi\sqrt a
\bigl(\sqrt{z+J_0}+\sqrt{z-J_0}\bigr)\right].
\tag{25}
$$

The same lower bound, with a smaller constant, holds for an actual unit-cell integer quantization with row CDF discrepancy at most one. If previous unit-label movements have absolute size at most $\eta\le1$, the selected mass survives in the enlarged window of radius $6+\eta$.

Thus take $W=6$ before such previous movements, or $W=6+\eta$ afterward. A separation $\Delta>12+2h$ suffices in the former case; the latter requires the corresponding enlargement $\Delta>12+2\eta+2h$. The selected groups are disjoint actual labels. For fixed $J_0$ and fixed charge, their masses obey

$$
\boxed{
M_\pm\ge c_{a,g,J_0,\Delta}R^{-1}
e^{4\pi\sqrt{aR}}
}
\tag{26}
$$

for all sufficiently large $R$. The proof uses the occupied-window theorem at centers $R$ and $R+\Delta$, and then retains those labels through the previous bounded movements. It does not require coincident atoms, a microscopic mesh, or a new assumption about the occupied mass.

## Fresh thermal-mean source

For fresh complete unit cells with hulls in a fixed-width band $[R-S,R+S]$, use the thermal means from [thermal-mean-rounding.md](thermal-mean-rounding.md). Their first-coordinate source is exactly zero. Their actual third-coordinate target is

$$
c_1=0,\qquad
c_3=b_3=\sum_i\int P_i(E)w(E)\,dE\ge0,
\tag{27}
$$

where $P_i\ge0$ is the actual cell Peano kernel and

$$
w(E)=\left(\partial_E^2-\frac{\psi''}{\psi'}\partial_E\right)\Phi(E)
=\frac{(2\beta)^2e^{-x/2}}{6(x-3)}
\bigl(x^3-12x^2+45x-60\bigr).
\tag{28}
$$

For large $R$ this is positive and $w(E)=O(R^2e^{-\beta R})$ throughout the source band. Define the actual Peano mass

$$
V_R=\sum_i\int P_i(E)\,dE.
$$

Then $b_3\le CR^2e^{-\beta R}V_R$, so $\mathcal B_R\le CV_R/\delta$. The existing actual-cell estimate also gives, for bounded cell widths,

$$
V_R\le\frac12\sum_i e^{2\beta\operatorname{diam}(I_i)}
\operatorname{Var}_{\mu_i}(E).
\tag{29}
$$

Alternatively, the uniform bound on the summed Peano kernel on each row proves $V_R=O(R)$ for any selected complete cells in a fixed-width band, even when every allowed spin row is included. No positive variance lower bound is needed.

Combining (14), (22), and the actual mass theorem (26) shows that the exact nonlinear criterion holds for all sufficiently large $R$ whenever $V_R=e^{o(\sqrt R)}$. In particular it holds for the fresh fixed-width source just described. The resulting movements satisfy

$$
\boxed{
\|\Delta E\|_\infty
\le\operatorname{poly}_{a,g}(R)V_R e^{-4\pi\sqrt{aR}},
\qquad
\|\Delta E\|_2
\le\operatorname{poly}_{a,g}(R)V_R e^{-2\pi\sqrt{aR}}.
}
\tag{30}
$$

Known nonzero offsets are handled by (12)--(20), not by replacing them with the fresh-source estimate. More generally, (30) holds with the scaled full-source budget $\mathcal B_R$ in place of $V_R$ when that budget is sub-Cardy and the displayed finite conditions hold.

## Scope

This gives a constructive, affordable correction of two actual old thermal coordinates using separated occupied groups near the source energy. It avoids the quadratic degeneracy of coincident pair splitting and includes an exact nonlinear criterion for a nonzero known first-coordinate source.

The fixed-charge occupied-mass statement and the large-$R$ affordability conclusion have the hypotheses specified above; no uniform large-charge onset is asserted. Additional higher old jets generally change under these translations. The result therefore does not close an all-order cascade or establish a simultaneous repair of an arbitrary growing old block. It supplies an explicit two-coordinate step that such a construction may use while tracking its remaining source.
