# Finite arithmetic reduction of the source energy

The continued Kloosterman-zeta term in the shaped operator can be confined exactly to a finite positive Schur matrix. The remaining inverse problem contains only the absolutely convergent cosine kernel. This reduction does not assume that deleting the arithmetic term leaves an invertible operator, and it retains the scalar rank correction and the actual threshold anchor.

For a source with zero row masses and zero scalar square-root moment, the arithmetic term disappears from its direct field but generally reappears through the Schur correction to its inverse energy. The [explicit row-coupling calculation](row-coupling.md) proves this obstruction for the actual kernel, even after arbitrarily many finite half-energy moments have been matched. The reduction below is useful for a future controlled computation; it supplies no new asymptotic source-energy bound.

## Finite sector

Use $\mathcal H=L^2(\Omega_B,d\omega)$ and the accepted decomposition

$$
 P=I+C+D+12g\otimes g,
 \qquad g_J(E)=\delta_{J0}\sqrt E.
 \tag{1}
$$

Here $C$ is the cosine-sum kernel, including its subtraction of $1$; $D_{J,K}=2\mathbf1_{JK\ne0}\mathcal Z_{J,K}(1/2)$ is independent of both energy variables. All operators in this note are restricted to $\Omega_B$ unless explicitly stated otherwise.

For $0<|J|<2B$, the reference mass of the shaped row is exactly

$$
 m_J=\int_{|J|}^{\tau_J}d\omega_J
   =\operatorname{arcosh}\!\frac{\tau_J}{|J|}
   =\log\frac{2B}{|J|},
 \qquad \tau_J=B+\frac{J^2}{4B}.
 \tag{2}
$$

Let $\mathcal D$ be spanned by the orthonormal vectors

$$
 u_J=\frac{\mathbf1_{\text{row }J}}{\sqrt{m_J}}
       \quad(0<|J|<2B),
 \qquad u_g=\frac g{\sqrt B}.
 \tag{3}
$$

Its dimension is $n_B=2\lceil2B\rceil-1=O(B)$. Rows at $|J|=2B$ have zero Hilbert interval and are omitted. Write $U:\mathbb R^{n_B}\to\mathcal H$ for the isometry with these columns, $\Pi=I-UU^*$, and $\mathcal N=\mathcal D^\perp$.

The scalar constant function $\mathbf1_{J=0}$ is **not** in $\mathcal H$, because $\int_0^B dE/E=\infty$. It must not be added to (3). The ordinary scalar row-mass condition remains a condition on finite signed measures, separate from the Hilbert orthogonal projection. The scalar vector $g$, by contrast, has squared Hilbert norm $B$.

Set $T=I+C$. Then

$$
 P=T+UFU^*,
 \quad F_{J,K}=2\sqrt{m_Jm_K}\,\mathcal Z_{J,K}(1/2),
 \quad F_{g,g}=12B,\quad F_{J,g}=F_{g,J}=0.
 \tag{4}
$$

Thus the only continued arithmetic constants occur in the finite matrix $F$. No positivity or invertibility of $T$ on all of $\mathcal H$ is asserted.

## Positive Schur formula

Define

$$
 A=\Pi T\Pi\big|_{\mathcal N},\qquad
 K=\Pi TU,\qquad T_D=U^*TU.
 \tag{5}
$$

The accepted coercivity $P\ge\alpha_B I$ implies $A\ge\alpha_B I$, because the finite correction in (4) vanishes on $\mathcal N$. In particular, $A$ is an invertible operator containing no continued zeta constants. Put

$$
 L=A^{-1}K,\qquad V=U-L,
 \qquad S=T_D+F-K^*A^{-1}K.
 \tag{6}
$$

Here $L$ takes values in $\mathcal N$, while $U$ takes values in $\mathcal D$. Direct block multiplication gives

$$
 PV=US,
 \qquad S\ge\alpha_B I_{n_B}>0.
 \tag{7}
$$

The lower bound follows by testing $P$ on $Vy$: its quadratic form is $\langle y,Sy\rangle$, and $\|Vy\|^2=\|y\|^2+\|Ly\|^2\ge\|y\|^2$. The matrices $F$ and $T_D$ individually need not be positive.

For any $r\in\mathcal H$, let

$$
 r_N=\Pi r,\quad r_D=U^*r,\quad
 x=A^{-1}r_N,\quad d=r_D-K^*x.
$$

Then the exact inverse and its quadratic energy are

$$
 \boxed{P^{-1}r=x+VS^{-1}d,}
 \tag{8}
$$

$$
 \boxed{\langle r,P^{-1}r\rangle
       =\langle r_N,A^{-1}r_N\rangle+d^*S^{-1}d.}
 \tag{9}
$$

Equations (5)–(9) isolate all arithmetic dependence into one finite matrix while preserving positivity. They remain valid if the full operator $T$ is singular or indefinite.

If a controlled numerical method supplies $A\ge\alpha_A I$, $S\ge\alpha_S I$, and an upper bound on $\|L\|$, the block congruence also gives the rigorous full coercivity estimate

$$
 P\ge\frac{\min\{\alpha_A,\alpha_S\}}{(1+\|L\|)^2}I.
 \tag{10}
$$

This is a conditional computational certificate, not a claim that $\alpha_A$ or $\alpha_S$ is polynomial in $B$.

## Density source with vanishing moments

Suppose $\nu=u\,d\omega$ is a finite signed measure with $u\in\mathcal H$, every row mass zero, and $\langle g,u\rangle=0$. The leading source constructed in [the transport note](source-energy.md) has these properties. The nonzero row masses and the $g$ moment give $u\in\mathcal N$, and

$$
 r=(R\nu)_\Omega=(P-I)u=Cu.
 \tag{11}
$$

For this source, redefine

$$
 x=A^{-1}u,\qquad d=K^*x=L^*u.
 \tag{12}
$$

The inverse of the density itself is $P^{-1}u=x-VS^{-1}d$, and the repairing inverse field is

$$
 P^{-1}r=u-x+VS^{-1}d.
 \tag{13}
$$

Substitution into (9) yields the useful source-specific form

$$
 \boxed{\langle r,P^{-1}r\rangle
 =\langle(A-I)u,A^{-1}(A-I)u\rangle+d^*S^{-1}d.}
 \tag{14}
$$

The first term may equivalently be written $\langle u,Au\rangle-2\|u\|^2+\langle u,A^{-1}u\rangle$. Its displayed form in (14) makes nonnegativity explicit. Ignoring the finite sector discards the nonnegative second term, so it provides a lower bound rather than the upper bound needed for initialization.

The following finite feature condition removes the Schur correction exactly:

$$
 d=0\quad\Longleftrightarrow\quad
       \langle L_j,u\rangle=0\quad(1\le j\le n_B),
 \tag{15}
$$

where $L_j$ are the columns of $L$. These are only $O(B)$ additional linear source features, defined by the arithmetic-free operator $A$. If matched exactly, they remove the entire Schur correction. Ordinary polynomial moments do not imply (15), and this condition does not control the inverse cost still present in $A$.

## Threshold and complete energy

Let $t$ be the paper's threshold functional. The assumptions on $u$ give $t(u\,d\omega)=0$. All terms of (12)–(13) have finite total variation, so their thresholds are well defined. For example, $Ax=u$ implies $Tx-u\in\mathcal D$, hence $x=u-Cx+Ud$; the finite-measure mapping property of $C$ and the integrability of every column of $U$ prove finite variation. The same argument applies to every column of $L$ and therefore $V$.

Define the finite row vector $\eta=t(V\,d\omega)$. Then

$$
 z_\nu=t(\nu)-t(P^{-1}r\,d\omega)
        =t(x\,d\omega)-\eta S^{-1}d.
 \tag{16}
$$

For the actual normalized zero-band anchor $\theta$, put $q_\theta=Q_W(\theta)$. Its positive-form orthogonality to every band seed gives the complete nonraw energy exactly:

$$
 \boxed{\begin{aligned}
 \mathcal E_B(\nu)^2
  ={}&\langle(A-I)u,A^{-1}(A-I)u\rangle+d^*S^{-1}d\\
    &+q_\theta\left|t(x\,d\omega)-\eta S^{-1}d\right|^2.
 \end{aligned}}
 \tag{17}
$$

If six extra anchors are included for this source, the last square is instead $q_\theta|6-t(x\,d\omega)+\eta S^{-1}d|^2$. The actual anchor remains fixed throughout; no substitute anchor or endpoint limit in its definition is used.

The operator $A$, the coupling columns $L$, and the thresholds in (16) are independent of the continued zeta constants. Their dependence in (17) is through $S$ and through the separately retained actual anchor energy $q_\theta$. Neither term is silently dropped.

## Actual-kernel obstruction

The subspace in (11) is not invariant under the actual operator, even after any finite list of additional half-energy moments is imposed. The [row-coupling note](row-coupling.md) gives an explicit proof: for an active nonzero spin $j$, let $e_j$ be the unnormalized constant function on its shaped row and put $h_j(E)=(Ce_j)_0(E)$. Its Taylor coefficients are nonzero at every positive degree, and in particular

$$
 h_j(E)=-\frac{8\pi^2\sigma_{-2}(|j|)}{\zeta(3)}
          \left(B-\frac{j^2}{4B}\right)E+O(E^2).
 \tag{18}
$$

On $I=[B/4,B/2]$, subtract the $L^2(dE/E)$ projection of $h_j$ onto $\operatorname{span}\{E^{k/2}:0\le k\le N\}$, and extend the resulting scalar function by zero. It is a nonzero finite density $u$ satisfying all these moments and all other row masses, but

$$
 \langle e_j,Pu\rangle=\langle e_j,Cu\rangle=\|u\|^2>0.
 \tag{19}
$$

The same construction with $(Cg)_0$ regenerates the scalar square-root moment. Thus neither the finite arithmetic sector nor the scalar rank sector can be removed from the inverse merely because the input annihilates them. This is an exact obstruction to that simplification; its magnitude alone does not supply a quantitative energy lower bound for the transported MWK source.
