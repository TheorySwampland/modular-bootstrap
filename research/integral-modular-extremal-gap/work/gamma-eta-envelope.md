# Global envelope for the Gamma-averaged eta carrier

Date: 2026-10-20. Status: a closed global angular estimate, with explicit quadratic damping near zero frequency and linear damping at large frequency. It covers the Gamma average supported above \(c(1/12+1/100000)\). The exact positive-average identity and its resulting functional sign theorem are treated separately in [Gamma-average obstruction](gamma-average-obstruction.md).

The [entry](../ENTRY.md) was read in full for this batch. This note uses the unchanged signed source with \(\epsilon=1/100\), but states the envelope as an elementary estimate in three real parameters. No parameter scan or old certificate replay is used.

## Envelope

Let
\[
\frac34<q<\frac{31}{40},\qquad
\alpha>2,\qquad
0\le h\le\frac1{2500},
\]
\[
L(\beta)=\log\prod_{n\ge1}(1-e^{-n\beta}),
\qquad \operatorname{Re}\beta>0,
\]
where the analytic logarithm is real on the positive axis. Set
\[
\phi_\theta(\rho)
=q\log\frac{\rho}{2\pi}
-\frac{\rho\cos\theta}{12}
-\frac{h\cos\theta}{\rho}
+2\operatorname{Re}L(\rho e^{i\theta}),
\]
\[
k=\sup_{\rho>0}\phi_0(\rho).
\tag{1}
\]
For \(t>0\), put
\[
\theta=\arctan\frac t\alpha,\qquad
D_\alpha(t)=\frac t2\arctan\frac t\alpha
+\frac{\alpha}{2}\log\cos\!\left(\arctan\frac t\alpha\right),
\]
\[
\eta_0=\frac{49}{100}\alpha-q>\frac{41}{200}.
\tag{2}
\]
Then
\[
\boxed{
\sup_{\rho>0}\phi_\theta(\rho)-k
-\frac{t\theta}{2}
+\frac{49}{50}D_\alpha(t)
\le
\begin{cases}
-\theta^2/50,&0<\theta\le1/10,\\[2mm]
\displaystyle
\frac1{1000}-\eta_0\log\sec\theta-\frac{t\theta}{100},
&1/10\le\theta<\pi/2.
\end{cases}
}
\tag{3}
\]
In particular the second line is at most
\[
-\frac9{40000},
\tag{4}
\]
and, when \(t\ge\alpha\), it is at most
\[
-\frac{t}{200}.
\tag{5}
\]
The same conclusions hold at negative frequency by conjugation.

The source estimate
\[
\operatorname{Re}[m(-z_v+it)-m(-z_v)]
\le\frac{49}{50}D_{z_v+1}(t)
\tag{6}
\]
can therefore be combined with (3) on the entire frequency line. Unlike the unaveraged reflected carrier, this averaged carrier has a strict global angular majorant centered at its real saddle.

## Eta height

The needed modular estimate is
\[
\boxed{
\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2<\frac35
\qquad(\operatorname{Im}\tau>0).
}
\tag{7}
\]
The eta transformation makes the left side invariant under \(SL_2(\mathbb Z)\); see the [DLMF eta transformation formula](https://dlmf.nist.gov/23.18.E5). Reduce \(\tau\) to the standard fundamental domain, with \(y=\operatorname{Im}\tau\ge\sqrt3/2\). Write \(r=e^{-2\pi y}<1/200\). The Euler product gives
\[
\sqrt y\,|\eta(\tau)|^2
\le \sqrt y\,e^{-\pi y/6}
\exp\!\left(\frac{2r}{1-r}\right)
<
\sqrt{\frac3{\pi e}}\,e^{2/199}.
\]
Here \(\sqrt y\,e^{-\pi y/6}\) has its unrestricted maximum at \(y=3/\pi\). Squaring the last bound, and using
\[
\pi>\frac{157}{50},\qquad e>\frac{271}{100},\qquad
e^{4/199}<\frac{199}{195},
\]
gives the exact rational comparison
\[
\frac{3(199/195)}{(157/50)(271/100)}
<\frac9{25}.
\tag{8}
\]
This proves (7). The elementary estimate \(r<1/200\) follows, for example, from \(e^{\pi\sqrt3}>200\).

With \(\beta=x+iy\), \(x>0\), the defining eta product yields
\[
2\operatorname{Re}L(\beta)-\frac{x}{12}
=2\log\left|\eta\!\left(\frac{i\beta}{2\pi}\right)\right|.
\]
Thus (7) is equivalent to the useful bound
\[
\boxed{
2\operatorname{Re}L(\beta)-\frac{x}{12}
<
\log\frac35-\frac12\log\frac{x}{2\pi}.
}
\tag{9}
\]

## Real comparison

Define
\[
g_q(x)=q\log\frac{x}{2\pi}-\frac{x}{12},
\qquad
M_q=\max_{x>0}g_q(x)
=q\log\frac{6q}{\pi}-q.
\tag{10}
\]
The maximum occurs at \(x=12q>9\). Evaluating the real phase there gives
\[
k\ge M_q+2L(12q)-\frac{h}{12q}.
\]
For real \(x>0\),
\[
-2L(x)
\le\frac{2e^{-x}}{(1-e^{-x})^2}.
\]
Since \(e^9>8100\),
\[
-2L(12q)<\frac1{4000},
\qquad
\frac{h}{12q}<\frac1{22500}.
\]
Consequently
\[
\boxed{k>M_q-\frac3{10000}.}
\tag{11}
\]

For the angular estimates, set
\[
x=\rho\cos\theta,\qquad
\beta=\rho e^{i\theta}=x(1+i\tan\theta).
\tag{12}
\]
The source and rotation terms simplify exactly:
\[
-\frac{t\theta}{2}+\frac{49}{50}D_\alpha(t)
=-\frac{t\theta}{100}-\frac{49}{100}\alpha\log\sec\theta.
\tag{13}
\]
Thus every bound of the form
\(\phi_\theta(\rho)-k\le C+q\log\sec\theta\)
immediately gives the combined bound
\[
C-\eta_0\log\sec\theta-\frac{t\theta}{100}.
\tag{14}
\]

## Small real part

Suppose \(0<x<2\). Dropping the nonpositive term \(-h\cos^2\theta/x\), equation (9) gives
\[
\begin{aligned}
\phi_\theta(\rho)
&<
\left(q-\frac12\right)\log\frac{x}{2\pi}
+q\log\sec\theta+\log\frac35\\
&<
\left(q-\frac12\right)\log\frac1\pi
+q\log\sec\theta+\log\frac35.
\end{aligned}
\tag{15}
\]
By (11), the constant after subtracting \(k\) is at most
\[
C_{\mathrm{hot}}
=\frac12\log\pi+\log\frac35
+q-q\log(6q)+\frac3{10000}.
\]
Its derivative with respect to \(q\) is \(-\log(6q)<0\), so its maximum is at \(q=3/4\). The coarse inequalities \(\sqrt\pi<9/5\) and \(e<3\) imply
\[
\begin{aligned}
C_{\mathrm{hot}}
&<
\log\frac{27}{25}
+\frac34\log\frac23+\frac3{10000}\\
&<
\frac12\log\frac{1458}{1875}+\frac3{10000}\\
&\le-\frac{139}{1250}+\frac3{10000}
<-\frac1{10}.
\end{aligned}
\tag{16}
\]
This region is therefore uniformly below the desired bound at every angle.

## Intermediate real part

For every complex \(\beta\) with real part \(x>0\),
\[
2\operatorname{Re}L(\beta)
\le2\sum_{n\ge1}\log(1+e^{-nx})
\le E(x):=\frac{2}{e^x-1}.
\tag{17}
\]
This slightly sharper product estimate is convenient here.

For \(2\le x\le8\), both monotonicities needed below are elementary: \(g_q\) increases on this interval because \(12q>9\), while \(E\) decreases. On \(j\le x\le j+1\), \(j=2,\ldots,7\), it follows that
\[
g_q(x)+E(x)-M_q
\le
\frac34\log\frac{j+1}{9}
+\frac34-\frac{j+1}{12}
+\frac{2}{e^j-1}
<-\frac1{400}.
\tag{18}
\]
The replacement \(q\mapsto3/4\) increases the right side, since
\[
\frac{\partial}{\partial q}
\{g_q(j+1)-M_q\}
=\log\frac{j+1}{12q}<0.
\]

Here is a rational certificate for all six strict inequalities in (18). Put
\[
z_j=\frac{j-8}{j+10},\qquad
T_{16}(j)=\sum_{\ell=0}^{16}\frac{j^\ell}{\ell!}.
\]
The odd logarithm series and the positive exponential series give
\[
\log\frac{j+1}{9}
<
2\left(z_j+\frac{z_j^3}{3}+\frac{z_j^5}{5}\right),
\qquad
e^j>T_{16}(j).
\]
Substitution in (18) produces a rational upper bound. The following larger rational numbers are still valid upper bounds for that substitution:

| \(j\) | Rational upper bound |
| --- | --- |
| \(2\) | \(-1/125\) |
| \(3\) | \(-2/25\) |
| \(4\) | \(-3/50\) |
| \(5\) | \(-1/25\) |
| \(6\) | \(-2/125\) |
| \(7\) | \(-3/1000\) |

Every entry is strictly less than \(-1/400\). These are six fixed arithmetic inequalities, not a sampled parameter search.

Dropping again the nonpositive \(h\) term, (11), (17), and (18) yield
\[
\phi_\theta(\rho)-k
<
-\frac{11}{5000}+q\log\sec\theta
\qquad(2\le x\le8).
\tag{19}
\]

## Large angle

If \(x\ge8\), then \(e^8>2900\) gives
\[
E(x)\le E(8)<\frac7{10000}.
\]
Together with \(g_q(x)\le M_q\) and (11), this implies
\[
\phi_\theta(\rho)-k
<
\frac1{1000}+q\log\sec\theta.
\tag{20}
\]
The constants in (16) and (19) are smaller, so (20) is a valid global upper bound for all \(x>0\).

Combining with (13) proves the second line of (3). Since
\[
\log\sec\theta\ge\frac{\theta^2}{2},
\qquad
t\theta=\alpha\theta\tan\theta>2\theta^2,
\]
for \(\theta\ge1/10\) its right side is at most
\[
\frac1{1000}
-\left(\frac{41}{400}+\frac1{50}\right)\theta^2
\le-\frac9{40000}.
\tag{21}
\]
If \(t\ge\alpha\), then \(\theta\ge\pi/4\), and the same right side is at most
\[
\frac1{1000}-\frac{\pi t}{400}
<-\frac{t}{200}.
\tag{22}
\]
This establishes (4) and (5).

## Small angle

For \(0<\theta\le1/10\), the fixed negative bounds (16) and (19) already suffice whenever \(x<6\). For \(x\ge6\), compare the complex eta product directly with its real value at \(x\). Its absolutely convergent logarithm series gives
\[
\begin{aligned}
2\operatorname{Re}L(x+iy)-2L(x)
&=2\sum_{n\ge1}\sigma_{-1}(n)e^{-nx}(1-\cos(ny))\\
&\le y^2T(x),\qquad
T(x)=\sum_{n\ge1}n\sigma_1(n)e^{-nx}.
\end{aligned}
\tag{23}
\]
Using \(\sigma_1(n)\le n^2\) and \(r=e^{-x}\),
\[
T(x)\le
\frac{r(1+4r+r^2)}{(1-r)^4}.
\]
For \(x\ge6\), \(x^2e^{-x}\le36e^{-6}<9/100\), while \(r<1/400\) and
\[
\frac{1+4r+r^2}{(1-r)^4}<\frac{11}{10}.
\]
Therefore
\[
\boxed{x^2T(x)<\frac1{10}.}
\tag{24}
\]

The real phase at \(x\) is at most \(k\), and the \(h\) term changes by
\[
-\frac{h\cos^2\theta}{x}+\frac hx
=\frac h x\sin^2\theta
\le\frac1{15000}\theta^2.
\]
Equations (23)–(24), with \(y=x\tan\theta\), now give
\[
\phi_\theta(\rho)-k
<
q\log\sec\theta
+\frac1{10}\tan^2\theta+\frac1{15000}\theta^2.
\tag{25}
\]
Since \(\cos\theta\ge199/200\),
\[
\tan^2\theta\le\left(\frac{200}{199}\right)^2\theta^2.
\]
Combining (25) with (13), the total excess in (3) is at most
\[
\left\{
\frac1{10}\left(\frac{200}{199}\right)^2
+\frac1{15000}
-\frac{41}{400}
-\frac1{50}
\right\}\theta^2
<-\frac{\theta^2}{50}.
\tag{26}
\]
The last comparison is exact rational arithmetic. The bounds for \(x<6\) are stronger than this because \(\theta^2/50\le1/5000\). Thus (26) proves the first line of (3) globally.

## Application to shifted support

For the fixed source, let \(z_v,\beta_v\) be its vacuum saddle, and put
\[
q_0=\frac{1-z_v}{2}+\frac{\beta_v}{12},\qquad
\alpha=z_v+1,\qquad
q_h=q_0-\frac h{\beta_v}.
\tag{27}
\]
The elementary bracket \(9.1<\beta_v<9.3\), together with
\(1.00373<z_v<1.00374\), gives
\[
\frac34<q_h<\frac{31}{40}
\qquad(0\le h\le1/2500).
\]
For example, the beta bracket follows by comparing
\(\mathcal A(9.1)-1\) and \(\mathcal A(9.3)-1\) with the stated \(z_v-1\) interval using the positive nome series.

The exact modular change of variables in the Gamma average supported above
\[
g_hc,\qquad g_h=\frac1{12}+\frac{h}{4\pi^2},
\tag{28}
\]
gives precisely the phase (1) with \(q=q_h\). Its real saddle stays at \(\beta_v\):
\[
q_h-\frac{\beta_v}{12}+\frac h{\beta_v}
+2\beta_vL'(\beta_v)=0.
\]
The second derivative with respect to \(\log\beta\) is
\[
-\frac{\beta}{12}-\frac h\beta
+2\beta\{L'(\beta)+\beta L''(\beta)\}<0,
\]
so this saddle is the unique real maximum.

In particular
\[
h_*=\frac{4\pi^2}{100000}<\frac1{2500},
\qquad
g_{h_*}=\frac1{12}+\frac1{100000}
\tag{29}
\]
lies within the uniform envelope. This supplies an explicit support margin above \(1/12\), rather than only an average beginning exactly at \(c/12\).

For each fixed frequency, rotation to \(\arg\beta=\theta\) is legitimate: the eta product is analytic and nonzero in the right half-plane, and its modular form gives exponential decay at the small-radius endpoint; the term \(-\beta/12\) gives exponential decay at the large-radius endpoint. The rotation contributes \(-t\theta/2\), exactly as used in (3). The estimates therefore bound the actual rotated carrier's exponential rate. The remaining charge-dependent prefactor estimates and the inverse-transform asymptotic belong to the companion average-sign proof; they are not inferred solely from this phase inequality.

The finite arithmetic checks used only the explicit rational expressions in (8), (18), and (26), together with positive Taylor lower bounds for \(e^6,e^8,e^9\).
