# Moving-temperature Laguerre truncation

An order-\(N\) genuine jet witness has a discarded self-dual tail bounded, up to polynomial factors, at the canonical Cardy exponential scale
\[
\exp[-2N+4\sqrt{\pi aN}]
\]
throughout a linear-order regime \(N\ge C a\). The proof first extends positive odd-Laguerre truncation to \(N^{-1/2}\le t\le N^{-1/3}\), then joins it to the existing fixed-temperature proof. The moving-temperature argument uses a positive Hermite-square block and retains a polynomial loss on the cutoff interval. The final uniform statement and linear-order consequence are (MTL-31)--(MTL-33). This is a necessary bound on finite witnesses, not an all-order completion or a new gap slope.

The [entry](../ENTRY.md) was read in full. The exact vacuum budget and root-product argument are those of [positive thermal truncation](positive-laguerre-truncation.md). The new ingredient is a positive Hermite-square block in the Laguerre turning region. The only external asymptotic input is the uniform Airy expansion specified below; no numerical evidence is used in the proof.

## Statement

Fix \(u_0>1\). For odd \(N\), put
\[
z=\frac{1-t}{1+t},\qquad
P_{N,z}(u)=-\sum_{\substack{1\le n\le N\\n\ {\rm odd}}}z^nL_n(u).
\tag{MTL-1}
\]
There are \(c>0\) and \(N_0\), depending only on \(u_0\), such that for every odd \(N\ge N_0\) and
\[
N^{-1/2}\le t\le N^{-1/3},
\tag{MTL-2}
\]
one has
\[
\begin{aligned}
e^{-u/2}P_{N,z}(u)
&\ge c\,N^{-7/12}(\log N)^{-1/2}e^{-tu/2},
&&u_0\le u\le4N,\\
P_{N,z}(u)&\ge0,
&&u\ge u_0,\\
P_{N,z}(4N)&\ge c\,e^{2(1-t)N}.
\end{aligned}
\tag{MTL-3}
\]
The power \(7/12\) is a convenient proof loss, not an optimized exponent.

## Uniform Airy input

Use the uniform Laguerre expansion [DLMF 18.15.22](https://dlmf.nist.gov/18.15.E22), attributed there to [Frenzen–Wong (1988)](https://epubs.siam.org/doi/10.1137/0519087). Its parameter is \(\nu=4n+2\alpha+2\). On a fixed compact interval of \(s=u/\nu\) containing \(1\), its prefactor is bounded and nonzero; the leading term is \(\nu^{-1/3}\operatorname{Ai}(\nu^{2/3}\zeta(s))\), with a uniform smaller derivative term and remainder. Since \(\operatorname{Ai}\) is bounded on the real line, the case \(\alpha=1\) yields
\[
e^{-u/2}|L_n^{(1)}(u)|\le Cn^{-1/3},
\qquad 3\le u/n\le5.
\tag{MTL-4}
\]

Define
\[
\phi_m(x)=\frac{e^{-x^2/2}H_m(x)}
{\pi^{1/4}\sqrt{2^m m!}}.
\]
The exact [even](https://dlmf.nist.gov/18.7.E19) and [odd](https://dlmf.nist.gov/18.7.E20) Hermite–Laguerre identities are
\[
H_{2r}(x)=(-1)^r2^{2r}r!L_r^{(-1/2)}(x^2),\qquad
H_{2r+1}(x)=(-1)^r2^{2r+1}r!xL_r^{(1/2)}(x^2).
\tag{MTL-5}
\]
In both parities \(\nu=2m+1\). Expanding \(\zeta(s)=2^{-2/3}(s-1)+O((s-1)^2)\) and applying Stirling's formula gives, uniformly for \(\lambda\) in any fixed positive compact interval,
\[
\lambda=\frac{x^2-(2m+1)}{2m^{1/3}},
\qquad
\phi_m(x)=2^{1/4}m^{-1/12}
\left[\operatorname{Ai}(\lambda)+O(m^{-2/3})\right].
\tag{MTL-6}
\]
Thus, for fixed \(0<A<B\),
\[
x^2-(2m+1)\in[A m^{1/3},B m^{1/3}]
\quad\Longrightarrow\quad
\phi_m(x)^2\ge c_{A,B}m^{-1/6}.
\tag{MTL-7}
\]
Only this positive-argument lower bound is used; no sign assertion for an integrated oscillatory Airy approximation is required.

## Positive alternating sum

Set
\[
A_n(u)=\sum_{k=0}^n(-1)^kL_k(u).
\]
The exact identity
\[
A_n(u)=
\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{2^{-n}(2j)!}{j!^2(n-2j)!}
H_{n-2j}\!\left(\sqrt{u/2}\right)^2
\ge0
\tag{MTL-8}
\]
follows directly from Mehler's formula. Indeed, summing its right side against \(r^n\) factors into \((1-r^2)^{-1/2}\) times the diagonal Hermite generating function, giving
\[
\sum_{n\ge0}A_n(u)r^n
=\frac1{1-r^2}\exp\!\left(\frac{ur}{1+r}\right),
\]
which also follows from the Laguerre generating function. In normalized form, (MTL-8) is
\[
e^{-u/2}A_n(u)=
\sqrt\pi\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{\binom{2j}{j}}{4^j}
\phi_{n-2j}\!\left(\sqrt{u/2}\right)^2.
\tag{MTL-9}
\]

Suppose \(u=4N-d\), where \(0\le d\le C_1\sqrt N\log N\). Retain only the integers
\[
\frac d8+N^{1/3}\le j\le\frac d8+2N^{1/3}.
\tag{MTL-10}
\]
For sufficiently large \(N\), this is an allowed block of at least \(cN^{1/3}\) terms. With \(m=N-2j\) and \(x=\sqrt{u/2}\),
\[
m=N-O(\sqrt N\log N),\qquad
x^2-(2m+1)=4j-d/2-1.
\]
Consequently the last expression lies between two fixed positive multiples of \(m^{1/3}\), uniformly through the block. Equation (MTL-7), together with \(\binom{2j}{j}4^{-j}\ge c(j+1)^{-1/2}\), yields
\[
e^{-u/2}A_N(u)
\ge c\frac{N^{1/6}}{\sqrt{d+N^{1/3}}}
\ge cN^{-1/12}(\log N)^{-1/2}.
\tag{MTL-11}
\]
At \(d=0\), the stronger bound \(e^{-2N}A_N(4N)\ge c\) follows from the first expression. The constants are uniform in \(d\) in the stated strip.

Write
\[
S_N^\pm(u)=\sum_{n=0}^N(\pm z)^nL_n(u).
\]
Abel summation and (MTL-8) give
\[
S_N^-(u)=(1-z)\sum_{n=0}^{N-1}z^n A_n(u)+z^N A_N(u)
\ge z^N A_N(u).
\tag{MTL-12}
\]
Since \(N\) is odd, \(2P_{N,z}=S_N^--S_N^+\).

## Ordinary-sum remainder

The nonalternating sum has
\[
e^{-u/2}S_\infty^+(u)=\frac1{1-z}e^{-u/(2t)}.
\tag{MTL-13}
\]
Using \(L_n=L_n^{(1)}-L_{n-1}^{(1)}\), its exact remainder is
\[
S_\infty^+-S_N^+
=(1-z)\sum_{n=N+1}^\infty z^nL_n^{(1)}
-z^{N+1}L_N^{(1)}.
\tag{MTL-14}
\]

Let
\[
D=\frac2t\log\frac{16}{t},
\qquad
L=\left\lceil\frac{3\log N}{t}\right\rceil.
\tag{MTL-15}
\]
Under (MTL-2), both \(D\) and \(L\) are \(O(\sqrt N\log N)=o(N)\). If \(4N-D\le u\le4N\) and \(N\le n\le N+L\), then \(u/n\in[3,5]\) for all sufficiently large \(N\). Equation (MTL-4) therefore applies uniformly and bounds this part of (MTL-14), after multiplication by \(e^{-u/2}\), by \(Cz^NN^{-1/3}\).

For the remaining indices, use \(L_n^{(1)}=\sum_{k=0}^nL_k\) and the elementary bound \(|e^{-u/2}L_k(u)|\le1\). The far part is at most
\[
(1-z)\sum_{n>N+L}z^n(n+1)
=z^{N+L+1}\left(N+L+2+\frac{z}{1-z}\right)
\le Cz^NN^{-5}.
\tag{MTL-16}
\]
Here \(z\le e^{-2t}\), so \(z^L\le N^{-6}\), while \(N+L+(1-z)^{-1}=O(N)\). The full sum (MTL-13) is exponentially smaller still: \(u\ge3N\), \(t\le N^{-1/3}\), and \(z^N\ge e^{-3tN}\) for large \(N\). Hence
\[
|e^{-u/2}S_N^+(u)|\le Cz^NN^{-1/3},
\qquad 4N-D\le u\le4N.
\tag{MTL-17}
\]

Combining (MTL-11), (MTL-12), and (MTL-17) proves
\[
e^{-u/2}P_{N,z}(u)
\ge c z^N N^{-1/12}(\log N)^{-1/2}
\quad(4N-D\le u\le4N),
\tag{MTL-18}
\]
and, at the endpoint,
\[
e^{-2N}P_{N,z}(4N)\ge c z^N.
\tag{MTL-19}
\]
The ordinary-sum error is smaller than the retained positive block by a factor \(O(N^{-1/4}\sqrt{\log N})\).

## Completion of the sign proof

The infinite odd sum satisfies
\[
H_z(u)=\frac{1+t}{4}
\left[e^{-tu/2}-t^{-1}e^{-u/(2t)}\right].
\]
Since \(t\le N^{-1/3}\), uniformly for \(u\ge u_0\) and all sufficiently large \(N\),
\[
H_z(u)\ge\frac18e^{-tu/2}.
\tag{MTL-20}
\]
The elementary geometric remainder gives
\[
|e^{-u/2}P_{N,z}(u)-H_z(u)|
\le\frac{z^{N+2}}{1-z^2}
\le\frac{z^N}{t}.
\tag{MTL-21}
\]
For \(u\le4N-D\), its ratio to the right side of (MTL-20) is at most
\[
\frac8t\exp\!\left[-N(-\log z-2t)-\frac t2(4N-u)\right]
\le\frac12
\]
by (MTL-15). This proves a constant-fraction lower bound away from the turning strip.

In the strip, put \(\delta_t=-\log z-2t=2(\operatorname{arctanh}t-t)\). For large \(N\), \(\delta_t\le t^3\) and \(N\delta_t\le1\). Thus
\[
\frac{z^N}{e^{-tu/2}}
=\exp[-N\delta_t-t(4N-u)/2]
\ge \frac{e^{-1}t}{16}
\ge\frac{e^{-1}}{16}N^{-1/2}.
\tag{MTL-22}
\]
Together with (MTL-18), this proves the first line of (MTL-3). Equation (MTL-19) and \(z^N=e^{-2tN-N\delta_t}\) prove its endpoint statement.

Finally, for \(u\ge4N\), every odd polynomial \(-L_n(u)\), \(n\le N\), is nonnegative because all its roots lie below \(4n\). This proves the global sign in (MTL-3).

## Finite-jet consequence

Suppose the positive primary measure has gap \(u\ge u_0\) and satisfies the genuine thermal odd jets through order \(N\), with the complete vacuum at \(a\ge2\). The unchanged exact budget is
\[
\int e^{-u/2}P_{N,z}(u)\,d\mu
=B_{a,N}(z)\le B_a(z)
=\frac{1+t}{4}\left[t^{-1}V_a(1/t)-V_a(t)\right]
\le\frac{1+t}{4t}e^{2\pi a/t}.
\tag{MTL-23}
\]
The global sign permits discarding the tail, so
\[
\int_{u\le4N}e^{-tu/2}\,d\mu
\le C N^{7/12}\sqrt{\log N}\,B_a(z)
\le C N B_a(z).
\tag{MTL-24}
\]
The latter is a convenient weaker form.

At \(u\ge4N\), \(P_{N,z}\) is increasing. Its endpoint bound gives
\[
\int_{u>4N}e^{-u/2}\,d\mu
\le C B_a(z)e^{-2(1-t)N}.
\tag{MTL-25}
\]
For any fixed \(\eta<1/4\), the moment argument of the companion theorem remains uniform for \(0\le k\le\eta N\):
\[
\int_{u>4N}u^k e^{-u/2}\,d\mu
\le C_\eta B_a(z)(4N)^k e^{-2(1-t)N}.
\tag{MTL-26}
\]
Indeed, remove the odd terms of degree at most \(k\). At \(4N\) their total magnitude is at most \((k+1)e^{4\sqrt{Nk}}\), exponentially smaller than the endpoint value because \(4\sqrt\eta<2\) and \(t\to0\). Each remaining root product divided by \(u^k\) increases on the tail. All constants and order thresholds here are independent of \(a\).

Choose
\[
t=\sqrt{\frac{\pi a}{N}},
\qquad
N\ge(\pi a)^3,\qquad a\ge2.
\tag{MTL-27}
\]
Then (MTL-2) holds. Substitution into (MTL-23) and (MTL-26) yields
\[
\boxed{
\int_{u>4N}u^k e^{-u/2}\,d\mu
\le C_\eta\sqrt{\frac Na}\,(4N)^k
\exp[-2N+4\sqrt{\pi aN}],
\qquad 0\le k\le\eta N.
}
\tag{MTL-28}
\]
This improves the fixed-temperature tail exponent when the charge is fixed and the jet order grows. It does not bound the untruncated hotter transform, supply an admissible tail realizing that budget, or remove the positivity and donor requirements of a nonlinear completion.

## Uniform bridge to linear order

There is also a uniform version covering the interval between the moving and fixed temperature regimes. Fix \(t_*<1\) and
\[
0<\eta<\frac{(1-t_*)^2}{4}.
\tag{MTL-29}
\]
For all sufficiently large odd \(N\), uniformly for
\[
N^{-1/2}\le t\le t_*,
\tag{MTL-30}
\]
the polynomial is globally nonnegative on \(u\ge u_0\), and
\[
\begin{aligned}
e^{-u/2}P_{N,z}(u)&\ge cN^{-2}e^{-tu/2},
&&u_0\le u\le4N,\\
P_{N,z}(4N)&\ge cN^{-1}e^{2(1-t)N}.
\end{aligned}
\tag{MTL-31}
\]
The constants depend only on \(u_0,t_*\).

To prove this, split according to \(\delta_t=-\log z-2t\). If \(N\delta_t\ge\log N\), the original positive-truncation proof applies. Its threshold is
\[
N\delta_t\ge\log\frac{2z^2}{c_t(1-z^2)}.
\]
Here \(c_t\) from (PLT-3) has a positive lower bound on \(0<t\le t_*\), including its limit \(1/4\) at zero, and \(1-z^2\ge c t\). Thus the threshold is at most \(\tfrac12\log N+O_{u_0,t_*}(1)\) under (MTL-30). This regime gives stronger estimates than (MTL-31).

If \(N\delta_t\le\log N\), the inequality \(\delta_t\ge2t^3/3\) forces
\[
t\le\left(\frac{3\log N}{2N}\right)^{1/3}=o(1).
\]
All arguments through (MTL-21) remain uniform in this slightly enlarged moving range: \(D,L=O(\sqrt N\log N)\), the same Hermite block applies, the associated-Laguerre remainder is unchanged, and the infinite kernel has the same fixed lower bound. The only change to (MTL-22) is
\[
\frac{z^N}{e^{-tu/2}}
\ge N^{-1}\frac{t}{16}
\ge\frac1{16}N^{-3/2}
\quad(4N-D\le u\le4N).
\]
Equation (MTL-18) then gives a relative lower bound \(cN^{-19/12}(\log N)^{-1/2}\), which is at least \(cN^{-2}\) after increasing the order threshold. At the endpoint, (MTL-19) loses only \(e^{-N\delta_t}\ge N^{-1}\). This proves (MTL-31).

The same exact budget and root-product argument now yield
\[
\begin{aligned}
\int_{u\le4N}e^{-tu/2}\,d\mu&\le C N^2 B_a(z),\\
\int_{u>4N}u^k e^{-u/2}\,d\mu
&\le C_\eta N B_a(z)(4N)^k e^{-2(1-t)N},
&&0\le k\le\eta N.
\end{aligned}
\tag{MTL-32}
\]
For the moment bound, the strict margin in (MTL-29) absorbs both the removed low-degree terms and the endpoint factor \(N^{-1}\), uniformly in \(t\le t_*\).

In particular, \(t=\sqrt{\pi a/N}\) satisfies (MTL-30) whenever \(a\ge2\) and \(N\ge\pi a/t_*^2\). Therefore
\[
\boxed{
\int_{u>4N}u^k e^{-u/2}\,d\mu
\le C_\eta N\sqrt{\frac Na}\,(4N)^k
\exp[-2N+4\sqrt{\pi aN}],
\quad
0\le k\le\eta N,\quad
N\ge\frac{\pi a}{t_*^2}.
}
\tag{MTL-33}
\]
This has the same Cardy exponential rate throughout a linear-order regime; the additional factor \(N\) pays for the transition between the two positivity proofs. For \(N=C a\), the exponent is \(a[-2C+4\sqrt{\pi C}]\), negative when \(C>4\pi\). This observation does not assert feasibility at those orders or produce a positive completion tail.
