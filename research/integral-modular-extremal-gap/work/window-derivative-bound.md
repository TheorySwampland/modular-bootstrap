# Uniform derivative bound at a window zero

The normalized positive-zero product obeys

$$
\boxed{
|\Pi_B'(E_n(B))|
\le C(1+B)^N(1+p_{n,a})^N e^{-4\pi B},
\qquad B=\beta a,\quad n\ge1,
}
\tag{1}
$$

for fixed constants \(C,N\), uniformly over all sufficiently large \(B\) and the entire infinite zero sequence. Here \(p_{n,a}\) is the target coordinate in [the real-zero theorem](real-zero.md). The proof uses only the established uniform zero count and the normalization \(\Pi_B(0)=1\). It does not require separation between neighboring zeros or a lower bound on the finite exceptional-zero polynomial.

The [entry](../ENTRY.md) was read in full. This estimate supplies the derivative upper bound needed when converting an actual scalar sample coefficient into a lower bound on its magnitude. It does not itself estimate the signed sample response or the full inverse norm.

## Normalized product

Use the positive-zero product from [scalar branch interpolation](scalar-branch-interpolation.md),

$$
\Pi_B(E)=\prod_{n\ge1}\left(1-\frac{E}{E_n(B)}\right),
\qquad
E_n(B)>B,\qquad \Pi_B(0)=1.
\tag{2}
$$

The uniform count in the real-zero theorem gives

$$
E_n(B)=B+\frac{n^2}{16B}
 +O\!\left(\frac{n+1}{B}\right).
\tag{3}
$$

Set

$$
A=4B,\qquad
u_n=4\sqrt{B}\sqrt{E_n(B)-B}.
\tag{4}
$$

Equation (3) implies \(u_n=n+O(1)\), uniformly in \(n\) and large \(B\). Consequently, for an absolute constant \(D\),

$$
N_B(s):=\#\{n:u_n\le s\},
\qquad
|N_B(s)-s|\le D
\quad(s\ge0).
\tag{5}
$$

For any complex \(z\), the exact normalized product is

$$
\Pi_B\!\left(B+\frac{z^2}{16B}\right)
=\prod_{n\ge1}\frac{u_n^2-z^2}{u_n^2+A^2}.
\tag{6}
$$

Its convergence follows from \(u_n=n+O(1)\). The denominator in (6) retains the normalization at \(E=0\), corresponding to \(z=iA\).

## Product estimate above the real axis

For \(A\ge1\), \(u\ge0\), and \(z=u+i\), put

$$
f_{A,u}(s)
=\log|s^2-z^2|-\log(s^2+A^2),
\qquad s\ge0.
\tag{7}
$$

Two elementary estimates are

$$
\int_0^\infty f_{A,u}(s)\,ds=\pi(1-A),
\tag{8}
$$

and

$$
\int_0^\infty |f_{A,u}'(s)|\,ds
\le C\log(2+A+u).
\tag{9}
$$

For (8), write

$$
f_{A,u}(s)
=\frac12\log((s-u)^2+1)
 +\frac12\log((s+u)^2+1)
 -\log(s^2+A^2).
\tag{10}
$$

The integral is independent of \(u\): its \(u\)-derivative integrates to

$$
\lim_{T\to\infty}
\frac12\log\frac{(T+u)^2+1}{(T-u)^2+1}=0.
$$

At \(u=0\), differentiation in \(A\) gives \(-\pi\), and the value at \(A=1\) is zero. These differentiations are justified by the integrable tails of the combined expressions, uniformly on compact parameter intervals. This proves (8).

For (9), let \(R=A+u+1\). On \(0\le s\le2R\), use

$$
f_{A,u}'(s)
=\frac{s-u}{(s-u)^2+1}
 +\frac{s+u}{(s+u)^2+1}
 -\frac{2s}{s^2+A^2}.
\tag{11}
$$

The integral of the absolute value of each term is \(O(\log(2+R))\). On \(s\ge2R\), preserve the cancellation:

$$
f_{A,u}'(s)
=\operatorname{Re}
\frac{2s(z^2+A^2)}
     {(s^2-z^2)(s^2+A^2)}.
\tag{12}
$$

Here \(|z|\le R\), so the absolute value is at most \(CR^2s^{-3}\), whose integral over this tail is bounded by an absolute constant. This proves (9).

Taking the logarithm of (6) and using Stieltjes integration gives

$$
\log\left|
\Pi_B\!\left(B+\frac{(u+i)^2}{16B}\right)
\right|
=\int_0^\infty f_{A,u}(s)\,dN_B(s).
\tag{13}
$$

Write \(D_B(s)=N_B(s)-s\). Integration by parts yields

$$
\int_0^\infty f_{A,u}(s)\,dN_B(s)
=\pi(1-A)-\int_0^\infty D_B(s)f_{A,u}'(s)\,ds.
\tag{14}
$$

There is no boundary term: \(D_B(0)=0\), since all \(u_n>0\), while \(D_B\) is bounded and \(f_{A,u}(s)=O_{A,u}(s^{-2})\) at infinity. Equations (5) and (9) now prove the uniform two-sided estimate

$$
\boxed{
\left|
\log\left|
\Pi_B\!\left(B+\frac{(u+i)^2}{16B}\right)
\right|
-\pi(1-A)
\right|
\le C\log(2+A+u).
}
\tag{15}
$$

In particular,

$$
\left|
\Pi_B\!\left(B+\frac{(u+i)^2}{16B}\right)
\right|
\le C(2+A+u)^N e^{-\pi A}
\tag{16}
$$

with fixed \(C,N\). The constants depend only on the discrepancy bound in (5).

## Derivative at the zero

Fix \(n\) and set \(u=u_n\). For every real \(s\ge0\),

$$
|s^2-(u+i)^2|^2-|s^2-u^2|^2
=2s^2+2u^2+1>0.
\tag{17}
$$

Thus shifting \(u\) to \(u+i\) increases the modulus of every factor of (6) other than the factor that vanishes at \(u_n\). Applying this to finite products and passing to their normally convergent limits gives

$$
\begin{aligned}
|\Pi_B'(E_n)|
&\le
\frac{1}
 {\left|B+(u_n+i)^2/(16B)-E_n\right|}
\left|
\Pi_B\!\left(B+\frac{(u_n+i)^2}{16B}\right)
\right|\\
&=
\frac{16B}{\sqrt{1+4u_n^2}}
\left|
\Pi_B\!\left(B+\frac{(u_n+i)^2}{16B}\right)
\right|.
\end{aligned}
\tag{18}
$$

Combining (16), (18), and \(A=4B\) proves the more explicit uniform estimate

$$
\boxed{
|\Pi_B'(E_n)|
\le
\frac{CB(2+4B+u_n)^N}{\sqrt{1+4u_n^2}}
e^{-4\pi B},
\qquad n\ge1.
}
\tag{19}
$$

For the current parameters

$$
\beta=.36,\qquad c=.255,\qquad d=.025,\qquad
p_{n,a}=\frac{E_n/a-c}{d},
$$

one has

$$
u_n=4B\sqrt{\frac{c+dp_{n,a}}{\beta}-1},
\qquad p_{n,a}>4.2.
\tag{20}
$$

Therefore \(u_n\le CB\sqrt{1+p_{n,a}}\), and enlarging the fixed polynomial exponent in (19) gives (1). The estimate is simultaneous in the band and zero index; no fixed-\(B\) asymptotic is used.
