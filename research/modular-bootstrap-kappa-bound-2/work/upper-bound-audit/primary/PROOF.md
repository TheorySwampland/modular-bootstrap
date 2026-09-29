# Primary contour certificate

The joint primary inequality in [round 20, section 3](../source/round-20.md) is independently established for its entire stated domain and independent strength box. The calculation uses exact integer Fourier coefficients and Arb interval arithmetic with analytic bounds for every omitted coefficient. It is a new cover, rather than a reproduction of the inaccessible Pro attachment.

For the six shape parameters and weights in round 20, define

$$
W_l(q)=E_4(q)^6-2J_lE_4(q)^3D(q)+(J_l^2+B_l^2)D(q)^2,
\qquad D(q)=q\prod_{n\ge1}(1-q^n)^{24}.
$$

Writing $v=\cos\theta$, the established bound is

$$
\sum_{l=1}^6u_l\frac{(1+r)^2}{r(1-v)}
\log\frac{|W_l(r^2e^{2i\theta})|}{W_l(r^2)}<\frac{19}{10},
\qquad 0<r\le\frac1{128},\quad -1\le v\le1,
\quad \frac{999}{1000}n_l\le u_l\le\frac{1001}{1000}n_l.
$$

At $v=1$ the expression means its continuous limiting value. At a zero of a complex $W_l$, use the extended value $\log 0=-\infty$; equivalently, formulate the inequality after exponentiating. All strengths are strictly positive, and the real denominators are positive because $B_l>0$ and $D(r^2)>0$.

## Result

The actual completed run of [certificate.py](certificate.py) accepted **122,562 rectangles**, visited 245,123 tree nodes, and left zero pending rectangles. Its largest upper bound is enclosed by

$$
1.8999975946651951683763027203388145924\ \pm\ 3.32\,10^{-38}<1.9.
$$

The analytic prefix $0<r\le1/10000$ has upper bound

$$
0.011599785288623820633802097290754318237\ \pm\ 3.05\,10^{-40}<0.011600.
$$

The cover uses 128-bit Arb arithmetic and finishes in approximately 10 seconds on the executing machine. The [result record](certificate.json) includes the accepted count, the maximum rectangle, and a SHA256 digest of the uncompressed rectangle stream. The [compressed stream](certificate.rectangle.jsonl.gz) records exact rational endpoints and a rigorous upper endpoint for every accepted cell.

The separate [geometry verifier](verify_cover.py) reconstructs the binary subdivision code of each saved rectangle using rational arithmetic, checks that the codes are prefix-free and that their Kraft sum is exactly one, and checks every recorded Arb upper endpoint against $19/10$. Thus these rectangles form a complete partition of $[1/10000,1/128]\times[0,1]$, with disjoint interiors. Its [executed record](cover-verification.json) matches the stream checksum

```text
cffa1ebbc6760936c851002ad5b3fad2b3654649b789684a6677f599209570d1
```

An independent child review also checked the mathematical estimates and parsed the complete stream using a separate rational DFS reconstruction. No gap in this primary inequality was found. This certificate alone proves neither the vacuum contour inequality nor the final spectral gap theorem.

## Finite polynomial

Let $P_l(q)=\sum_{i=0}^{24}w_{li}q^i$ be the exact Taylor polynomial. The script generates the coefficients from $E_4=1+240\sum_{n\ge1}\sigma_3(n)q^n$ and the discriminant product, using integer truncated convolution only. For $q=r^2$ and $v=\cos\theta$,

$$
\frac{|P_l(qe^{2i\theta})|^2-P_l(q)^2}{1-v}
=-4(1+v)\sum_{d=1}^{24}q^d
\left(\sum_{j=0}^{24-d}w_{lj}w_{l,j+d}q^{2j}\right)U_{d-1}(v)^2.
$$

This follows from $1-\cos(2d\theta)=2(1-v^2)U_{d-1}(v)^2$. The script evaluates the right side on each common $(r,v)$ rectangle, so its endpoint $v=1$ is included without dividing by $1-v$. Each $U_{d-1}$ is computed by the exact three-term recurrence and then squared as an Arb ball.

## Infinite tail

Set $R=1/1000$. On $|q|=R$,

$$
|E_4(q)|\le E_R=1+\frac{480R(1+4R+R^2)}{(1-R)^4},
\qquad |D(q)|\le R\exp\frac{24R}{1-R}<4R=D_R.
$$

The first inequality follows from $\sigma_3(n)\le2n^3$; for example $\sum_{d\ge1}d^{-3}<2$. The second follows from $\log|1-q^n|\le|q|^n$. The strict exponential estimate is itself checked by Arb in the script. Consequently

$$
|w_{li}|\le M_lR^{-i},\qquad
M_l=E_R^6+2J_lE_R^3D_R+(J_l^2+B_l^2)D_R^2.
$$

For $z=r^2/R<1$, the tail moments $\sum_{i>24}|w_{li}|r^{2i}i^k$, for $k=0,1,2$, are bounded respectively by

$$
T_0=\frac{M_lz^{25}}{1-z},\qquad
T_1=\frac{25M_lz^{25}}{(1-z)^2},\qquad
T_2=\frac{25^2M_lz^{25}(1+z)}{(1-z)^3}.
$$

Let $P_k=\sum_{i=0}^{24}|w_{li}|r^{2i}i^k$, with $i^0=1$ also at $i=0$. The difference between the full and truncated divided differences is at most

$$
\mathcal E_l=8(P_0T_2+P_2T_0+2P_1T_1+T_0T_2).
$$

Indeed $|U_{d-1}(v)|\le d$ and $1+v\le2$ on $[-1,1]$. Pairs with one truncated and one tail index give the first three terms after bounding $(i-j)^2\le(i+j)^2$; pairs with both indices in the tail are bounded by $T_0T_2$. All these majorants are increasing in $r$, so evaluating them at a rectangle's rational upper endpoint is valid.

## Logarithm bound

The full divided difference, divided by $W_l(r^2)^2$, is enclosed in a ball $b_l$. The denominator is enclosed using $P_l(r^2)\pm T_0$ and checked positive before accepting a cell. Put $y=1-v$. Exactly, away from a complex zero,

$$
G_l(r,v)=\frac{(1+r)^2}{2r}\,f(b_l^{\rm actual},y),
\qquad f(b,y)=\frac{\log(1+by)}{y},\quad f(b,0)=b.
$$

On $y\ge0$ and $1+by>0$, the function increases in $b$ and decreases in $y$:

$$
\partial_bf=\frac1{1+by}>0,\qquad
\partial_yf=\frac{by/(1+by)-\log(1+by)}{y^2}\le0.
$$

The latter inequality holds for every $by>-1$, including negative values. Therefore a rigorous upper bound is $f(b_l^{\rm upper},y^{\rm lower})$, where $y^{\rm lower}=\max(0,\inf(1-v))$. If this lower endpoint is zero, use $b_l^{\rm upper}$ directly. Only the evaluated upper argument must be strictly positive. At an actual zero of $W_l$, the true logarithm tends to $-\infty$, and the same upper bound follows by a limit.

The script multiplies these six bounds by positive interval enclosures of $(1+r)^2/(2r)$ and the six independent strength intervals, and adds them on the same cell. Thus cancellations between shapes are retained, without imposing a shared strength perturbation. Arb `log1p` supplies the outward-rounded logarithm evaluation.

## Boundary

For $0<r\le h=1/10000$, write

$$
p_l=\sum_{i=1}^{24}|w_{li}|h^{2i}+T_0(h)<1.
$$

Then $W_l(r^2)\ge1-p_l$. Use $\log(1+x)\le x$ and the absolute divided-difference bound. Dividing by $r$ before setting $r=h$ gives

$$
G_l(r,v)\le\frac{(1+h)^2}{2(1-p_l)^2}
\left[
8\sum_{d=1}^{24}d^2h^{2d-1}\sum_{j=0}^{24-d}|w_{lj}w_{l,j+d}|h^{4j}
+\frac{\mathcal E_l(h)}h
\right].
$$

Every term used to bound the divided difference divided by $r$ is increasing on this prefix: all powers of $r$ are nonnegative, and the tail divided by $r$ starts with a strictly positive power. This proves the displayed prefix bound for all $r>0$, without an interval division at zero.

It suffices to cover $0\le v\le1$ elsewhere. The numerator $\log(|W_l(r^2e^{2i\theta})|/W_l(r^2))$ is even in $v$, because the coefficients are real and $v\mapsto-v$ conjugates the argument. For the joint sum $S$,

$$
S(r,-v)=\frac{1-v}{1+v}S(r,v),\qquad 0\le v<1.
$$

The factor is in $[0,1]$. A positive upper bound for $S(r,v)$ therefore remains an upper bound for $S(r,-v)$, even if the sum is negative. At $v=-1$ the exact numerator vanishes, so $S=0$.

## Reproduction

From the repository root:

```sh
uv run --with python-flint python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/certificate.py --cover
uv run --with python-flint python research/modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/verify_cover.py
```

The first command generates an uncompressed stream; the verifier prefers it when present and otherwise reads the archived gzip stream. The successful complete run used Python 3.14 and python-flint. A preliminary two-sided logarithm implementation was manually stopped after over 113,000 processed nodes; its valid partial cells were not counted as a full proof. The monotonicity estimate above makes the completed run substantially smaller and faster, and handles complex zeros without requiring an artificial positive lower bound for the actual modulus.
