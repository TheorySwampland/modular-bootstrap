# An eventual moment reserve for boost transfer

The pointwise edge sign found in [edge transfer](edge-transfer.md) does not prevent the adopted integerization method from operating on sufficiently high cells. At every fixed pair of charges $A>ae^{2T}$, the polar correction has strictly positive moments against every nonnegative polynomial of degree proportional to the cell energy, uniformly in spin and including cells beginning at the spin edge. It also admits the movable integer-mass endpoint required by the recursion. The later [initialization refinement](boost-initialization.md) starts this raw reserve already at every $E\ge\kappa a$ with $A-ae^{2T}=O_\kappa(\log a)$. The remaining transfer problem is controlling the complete finite initialization response within that reserve.

The [entry](../ENTRY.md) was reread in full. The construction below uses the exact modular boost from [asymptotic transfer](asymptotic-transfer.md), the adopted paper's [vacuum remainder estimate](../input/paper/appendices/D-global-estimates.tex), and its [polynomial inequalities](../input/paper/appendices/C-integer-moments.tex). All parameters are fixed before the cell energy tends to infinity; no uniform charge threshold is claimed.

## Signed reference

Fix $a,A\ge100$, a nonnegative even probability density $\sigma$ supported on $[-T,T]$, and

$$
A>ae^{2T}.
\tag{1}
$$

Let $M_a$ and $M_A$ be the full modular vacuum completions in the adopted construction. The explicitly modular difference

$$
\mathcal R=M_A-L_\sigma M_a
\tag{2}
$$

has polar data $v_A-L_\sigma v_a$. Adding it to the exactly boosted real solution therefore restores precisely the single vacuum $v_A$. Write $R_J(E)$ for its continuous nonvacuum density relative to $d\omega_J=dE/\sqrt{E^2-J^2}$, with $d\omega_0=dE/E$. Finite scalar threshold terms will be handled in the finite initialization and do not affect the tail statement.

Set

$$
W_b(z)=\cosh(2\pi\sqrt b\,z)-\cosh(2\pi\sqrt{b-2}\,z),
\qquad
S_j(E)=\sqrt{E+j}+\sqrt{E-j},\qquad j=|J|.
$$

The leading part of (2) is

$$
R_J^{(1)}(E)=2W_A(p)W_A(q)-2K_\sigma(p,q),
\quad p=\sqrt{E+j},\quad q=\sqrt{E-j},
\tag{3}
$$

where $K_\sigma$ is the boost average displayed in the preceding note. It is negative at $q=0$ for a nontrivial boost. The proof below never requires pointwise positivity there.

Define

$$
\beta=\max\{2\pi e^T\sqrt a,\sqrt2\pi\sqrt A\},
\qquad
\beta<\alpha<2\pi\sqrt A.
\tag{4}
$$

The interval for $\alpha$ is nonempty by (1).

**Lemma 1.** For constants $c,C>0$ depending only on the fixed parameters,

$$
R_J(E)\ge
c(E^2-j^2)e^{\alpha S_j(E)}
-C(1+E)e^{\beta S_j(E)}
\tag{5}
$$

for every sufficiently large $E\ge j$. Adding any fixed finite collection of bounded-band complete repairs preserves (5), after changing $C$.

**Proof.** Since $\alpha<2\pi\sqrt A$, the continuous function

$$
\frac{W_A(z)}{z^2e^{\alpha z}}
$$

has a strictly positive limit $4\pi^2$ at zero and tends to infinity as $z\to\infty$. It has a positive infimum. Thus $W_A(z)\ge c_{A,\alpha}z^2e^{\alpha z}$ uniformly for $z\ge0$. Also $W_a(z)\le e^{2\pi\sqrt a|z|}$. Every boosted pair of arguments $u,v$ obeys $|u|+|v|\le e^T(p+q)$, so

$$
0\le K_\sigma(p,q)\le e^{2\pi e^T\sqrt a\,S_j(E)}.
\tag{6}
$$

For the remaining images, the adopted paper gives

$$
|r_{b,J}^{\rm rem}(E)|\le C_b E e^{2\pi\sqrt{bE}},
\qquad E\ge\max\{1,j\}.
\tag{7}
$$

The boost preserves the rapidity reference measure: if $E=j\cosh u$ for $j>0$, then $d\omega_J=du$ and the new row density is the mean of the old density at rapidities $|u-2t|$ and $u+2t$. For $j=0$, use $d\omega_0=d\log E$ and energies $Ee^{\pm2t}$. Every input energy is at most $e^{2T}E$. Consequently

$$
|L_\sigma r_{a,J}^{\rm rem}(E)|
\le C_{a,T}E e^{2\pi e^T\sqrt{aE}}
\tag{8}
$$

once $E\ge e^{2T}$. Together with $S_j(E)\ge\sqrt{2E}$ and $A>ae^{2T}$, (7)–(8) bound the full remainder of (2) by $C(1+E)e^{\sqrt2\pi\sqrt A S_j(E)}$. This is a deliberately conservative bound: retaining the individual denominator actions could improve its exponent, but is unnecessary. Equations (3), (6), and (4) prove (5). Each fixed complete repair has exterior numerator at most $C_B\|\nu\|_{\rm TV}\sqrt E$ by the source's [general exterior estimate](../input/paper/sections/03-local-repair.tex), so finitely many such terms can be absorbed. $\square$

## Cell moment theorem

Take any row $j\le L$ and any cell $[L,V]$ with $V-L\in[1/2,1]$. Let

$$
\xi=\sqrt{E-j},\qquad
X=[\sqrt{L-j},\sqrt{V-j}],\qquad d=|X|,
\qquad S_L=S_j(L).
$$

Then

$$
\frac1{4\sqrt{L+1}}\le d\le1,
\qquad
S_L\le S_j(E)\le S_L+2.
\tag{9}
$$

The second inequality follows from $\sqrt{x+h}-\sqrt x\le\sqrt h$ separately for the two square roots. It remains uniform when $L=j$.

In the ordinary $\xi$ coordinate, $d\omega_J=2\,d\xi/\sqrt{\xi^2+2j}$. Hence (5) implies

$$
\frac{d\mathcal R_J^\xi}{d\xi}
\ge c\sqrt L\,\xi^2e^{\alpha S_L}
-C\sqrt L\,e^{\beta S_L}.
\tag{10}
$$

The constants absorb the bounded factor $e^{2\beta}$ from (9). The same estimate holds after the fixed finite repairs in Lemma 1, and adding any positive measure only improves its moment consequences.

**Theorem 2.** Fix $K>0$. There exists a finite $L_0=L_0(a,A,T,\sigma,K)$ such that for every $L\ge L_0$, every integer spin $|J|\le L$, every endpoint $V\in[L+1/2,L+1]$, and every polynomial $P\ge0$ on $X$ with degree $k\le K(a+L)$,

$$
\int_XP\,d\mathcal R_J^\xi
\ge
\frac{c e^{\alpha S_L}}{(L+1)(k+1)^{10}}
\operatorname{Var}_X P.
\tag{11}
$$

The coefficient on the right eventually exceeds one, uniformly over these cells. Every nonzero $P\ge0$ has strictly positive integral, including constant polynomials. The same conclusions hold for $\mathcal R+L_\sigma\mu$ for every positive real input spectrum $\mu$, and after any fixed finite set of bounded-band complete repairs; in the latter case the threshold may additionally depend on those repairs.

**Proof.** The source polynomial estimates give

$$
\int_X\xi^2P\,d\xi
\ge\frac{c d^2}{(k+1)^6}\int_XP\,d\xi,
\qquad
\operatorname{Var}_X P
\le\frac{C(k+1)^4}{d}\int_XP\,d\xi.
\tag{12}
$$

Insert the first inequality and (9) into (10):

$$
\int_XP\,d\mathcal R_J^\xi
\ge\frac1{\sqrt{L+1}}
\left[
\frac{c e^{\alpha S_L}}{(k+1)^6}
-C(L+1)e^{\beta S_L}
\right]\int_XP\,d\xi.
\tag{13}
$$

The first term dominates twice the second whenever

$$
(\alpha-\beta)\sqrt{2L}
\ge6\log(k+1)+\log(L+1)+C_0.
\tag{14}
$$

Since $k\le K(a+L)$ and all charge parameters are fixed, (14) holds for every sufficiently large $L$. The second inequality in (12), with the lower bound on $d$, then proves (11). The coefficient in (11) tends to infinity because its numerator grows at least like $e^{\alpha\sqrt{2L}}$ and its denominator is polynomial. Equation (13) also gives strict positivity for every nonzero nonnegative polynomial. $\square$

## Movable endpoint and subsequent error

On the movable interval $E\in[L+1/2,L+1]$, one has $\xi^2\ge1/2$. Equation (10) therefore makes the continuous density strictly positive there for all sufficiently large $L$, uniformly in spin. Its total weight on that interval tends to infinity: its $\xi$-length is at least $c/\sqrt{L+1}$, cancelling the displayed $\sqrt L$ prefactor. If the original spectrum has positive shifted gap and $\sigma$ has a bounded density, its boost is absolutely continuous, so adding it preserves continuity of the endpoint mass. Once the mass at $L+1/2$ is positive, the endpoint can therefore be moved to achieve a positive integer total cell mass. Theorem 2 then supplies the source's variation reserve for the integer moment-matching step. Negative density immediately next to $E=j$ is consistent with all of these conclusions.

The same argument tolerates a later signed error with reference numerator bounded by

$$
H(E)=C(1+E)^m e^{\zeta\sqrt E},
\qquad \zeta<\sqrt2\alpha.
\tag{15}
$$

Indeed, its ordinary $\xi$ density is polynomial times $e^{(\zeta/\sqrt2)S_L}$, and the strict exponent gap again absorbs every polynomial loss in (12). The adopted complete short-cell repair estimate has an exterior factor $\sqrt E e^{C_2\sqrt E}$ with a fixed analytic constant $C_2$. For sufficiently large charges one can choose $\zeta$ between $C_2$ and $\sqrt2\alpha$ and then choose the moment-degree coefficient large enough to make the repair amplitudes summable. This identifies a compatible tail-error envelope; it does not establish the missing finite prefix.

## What remains

The theorem as proved here is an eventual tail result at fixed parameters. The subsequent [logarithmic-margin theorem](boost-initialization.md) supplies the stronger uniform statement: for $A-ae^{2T}=D_\kappa\log a$, the raw polar reserve works on every cell above $\kappa a$. It retains the increasing exponential weight inside the polynomial estimate, avoiding the $e^{O(\sqrt a)}$ loss from freezing it on a cell. That refinement still requires the complete finite initialization response to satisfy a specified normalized budget. An arbitrary finite repair need not satisfy that budget and can push the useful threshold farther out.

Thus the negative pointwise edge coefficient is an obstruction only to an intermediate demand for a positive continuous spectrum everywhere. It is not an obstruction to eventual moment integerization. A successful asymptotic transfer proof still has to connect the high real gap to this tail through a controlled finite initialization, without spending a linear fraction of the charge advantage.
