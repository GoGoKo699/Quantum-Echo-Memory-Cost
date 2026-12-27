# Why a projected echo is optimal down to one exception

[Sequential theorem and circuits](sequential-frontier.md) · [Model](model.md) · [Checks](../verification/README.md)

For two hidden calls, can a receiver improve on measuring a subspace and sending its surviving component through the second gate? The answer is yes only for a qubit with classical storage, among all $`1\le r\le d`$. The key is that the same amplitudes control both the desired return and the terms subtracted in the average over gates. A nearly maximal return forces a large subtraction in precisely the direction that the final measurement must accept.

## What one classical flag can contribute

Use the [refined instrument and fourth moment](sequential-frontier.md#converse-arbitrary-causal-instruments). On each nonzero flag take the array of amplitudes $`w_{ij,b}`$ in an idler basis $`\beta`$, divide by its Frobenius norm and call the result $`W_{ij,b\beta}`$. The matrix with row $`ij`$ and column $`b\beta`$ has rank at most $`r`$ because preparation factors through the retained register. We use only this constraint and unit Frobenius norm. Define

```math
\begin{aligned}
E_{j\beta}&=\sum_i W_{ij,i\beta},\\
A&=\mathrm{Tr}_{ib}|W\rangle\langle W|,\\
F(X)&=X-\tfrac{I}{d}\otimes\mathrm{Tr}_j X.
\end{aligned}
```

Regard $`E`$ as a vector or a matrix according to context. The original squared norms sum to $`d`$ by Kraus completeness. Per unit squared norm the difference of the two output states is

```math
\frac{F(|E\rangle\langle E|-A/d)}{d^2-1}.
```

Indeed the term restored by applying $`F`$ to $`-A/d`$ is the independent output $`I\otimes\mathrm{Tr}_j A/d^2`$. Define $`u=E/\sqrt r`$ and

```math
a=1-1/d,\quad b=1-1/d^2,\quad
c=r/d,\quad e=1/(dr).
```

For any final effect $`0\le P\le I`$ write $`B=F(P)`$. As $`F`$ is self-adjoint for the trace pairing, the quantity to bound is

```math
g=\langle u|B|u\rangle-e\,\mathrm{Tr}(BA).
```

A uniform bound on $`g`$ multiplies by $`dr/(d^2-1)`$ when summing over flags. Hence the [projection protocol](sequential-frontier.md#achieving-the-leading-coefficient) is optimal if

```math
g\le T,\qquad T=a(1-e).
```

At $`d=2,r=1`$ the [Bell flag](sequential-frontier.md#a-finite-dimensional-counterexample) instead requires and achieves $`g=3/8`$. We prove the bounds below. Maximizing over $`P`$ gives the sum of positive eigenvalues of $`F(|u\rangle\langle u|-eA)`$, called its positive trace.

## Quantum storage in dimension at least three

Assume $`d\ge3`$ and $`2\le r\le d`$. The sum of the singular values of $`u`$ is at most one. In fact a matrix contraction testing $`E`$ lifts to the same contraction tensored with the identity testing $`W`$. Trace-norm duality followed by the rank bound gives $`\|E\|_1\le\|W\|_1\le\sqrt r`$.

Choose Schmidt bases with largest coefficient $`y`$. Write $`u=y|00\rangle+f`$, where both indices in $`f`$ are nonzero. Then

```math
\|f\|\le1-y,\qquad
s=\|u\|^2\le\min\{y,y^2+(1-y)^2\}.
```

The submatrix $`W_{i0,b0}`$ has rank at most $`r`$ and trace $`\sqrt r\,y`$. Its squared Frobenius norm is at least $`y^2`$ by Cauchy–Schwarz on its singular values. Thus $`A_{00,00}\ge y^2`$. Projecting the $`ib`$ indices onto the normalized identity vector gives another useful bound,

```math
R=A-c|u\rangle\langle u|\succeq0,\qquad
\mathrm{Tr}R=1-cs .
```

Every eigenvalue of $`B`$ is in $`[-b,b]`$. To see this, average $`P`$ over the $`d^2`$ cyclic shifts and phase shifts on the first system. The phase average removes off-diagonal blocks and the shifts equalize diagonal ones. The identity term in that average cancels $`P/d^2`$ from $`B`$.

### Small and intermediate leading coefficients

Using $`ec=1/d^2`$ gives

```math
\begin{aligned}
g&=b\langle u|B|u\rangle-e\,\mathrm{Tr}(BR)\\
 &\le b[bs+e(1-cs)] .
\end{aligned}
```

For $`y\le7/10`$ we have $`s\le29/50`$. The right side increases in $`s`$.

For $`7/10\le y\le6/7`$, keep only the subtraction on $`|00\rangle`$ in $`F(|u\rangle\langle u|)`$. This increases the operator because the idler marginal is diagonal in Schmidt basis. The resulting operator has at most one positive eigenvalue. On the span of $`|00\rangle`$ and the normalized remainder, its matrix satisfies, with $`v=\|f\|`$,

```math
\begin{pmatrix}ay^2&yv\\yv&v^2\end{pmatrix}
\preceq (ay^2+v^2/a)I .
```

The difference has nonnegative diagonal and determinant $`v^4(1/a-1)/a`$. The same bound holds for zero remainder. Hence

```math
g\le b[ay^2+(1-y)^2/a+e(1-cy^2)] .
```

This quadratic is convex. The following bounds use the two endpoints. For dimensions three and four use $`e\le1/(2d)`$ and $`c\ge2/d`$. For larger dimensions use $`b\le1`$, $`e\le1/10`$ and drop the term containing $`c`$. For that last row subtract $`a(1-1/10)`$ from the resulting bound before setting $`a=4/5`$, since the difference decreases in $`a`$.

| Dimension | Small | Left endpoint | Right endpoint | Compare with |
|---|---:|---:|---:|---:|
| 3 | 1112/2025 | 1033/2025 | 712/1323 | 5/9 |
| 4 | 759/1280 | 2793/5120 | 3865/6272 | 21/32 |
| At least 5, worst comparison | 17/25 | 1209/2000 | 699/980 | 18/25 |

### When the return is nearly maximal

Take $`y\ge6/7`$. Put

```math
\begin{aligned}
p&=1-P_{00,00},&
q&=d^{-1}\sum_{j\ne0}P_{j0,j0},\\
h&=B_{00,00}=a-ap-q,&
L&=\sqrt{y^{-2}-c}.
\end{aligned}
```

The two columns that control interference have the following bounds, with the diagonal entry omitted.

* The column of $`B`$ at $`00`$ has norm at most $`\sqrt p+\sqrt{aq}`$. The original column of $`P`$ off the diagonal has norm at most $`\sqrt p`$ by $`P^2\preceq P`$. In the partial trace subtraction the term with $`j=0`$ simply scales some of those entries by $`a`$. The others cost at most $`\sum_{j\ne0}\sqrt{P_{j0,j0}}/d\le\sqrt{aq}`$. In the direction $`f`$ the subtraction vanishes, giving $`|\langle f|B|00\rangle|\le(1-y)\sqrt p`$.
* For $`R`$, the diagonal entry $`x=R_{00,00}`$ is at least $`(1-c)y^2`$. The remaining trace is at most $`1-y^2`$. Positivity bounds the off-diagonal column norm by $`\sqrt{x(1-y^2)}\le yL\sqrt{1-y^2}`$, since $`x\le1-cy^2`$.

Bound the complementary block of $`-B`$ by $`bI`$. In $`-hx+b(\mathrm{Tr}R-x)`$ we can substitute the lower bound on $`x`$ because $`h+b\ge0`$. Combining the two columns and using $`b-e(1-c)=1-e`$ yields

```math
\begin{aligned}
g\le{}&h(1-e)y^2+b(1-y)^2+eb(1-y^2)\\
&+2yb(1-y)\sqrt p\\
&+2yeL\sqrt{1-y^2}(\sqrt p+\sqrt{aq}).
\end{aligned}
```

Use $`2uv-kv^2\le u^2/k`$ separately in $`\sqrt p`$ and $`\sqrt q`$, with penalties $`k=Ty^2`$ and $`k=(1-e)y^2`$ supplied by $`h`$. Set $`z=(1-y)/(1+y)`$. We obtain $`g\le Ty^2+(1-y^2)C`$, where

```math
C=bz+eb+\frac{(b\sqrt z+eL)^2}{T}
 +\frac{ae^2L^2}{1-e}.
```

Here $`z\le1/13`$ and $`\sqrt z\le5/18`$. For $`d=3`$, use $`L\le5/6`$, $`e\le1/6`$, $`T\ge5/9`$, $`b=8/9`$ and $`a\le1`$ to get $`C\lt 51/100`$. For $`d\ge4`$, use $`L\le7/6`$, $`e\le1/8`$, $`T\ge21/32`$ and $`a,b\le1`$ to get $`C\lt 51/100`$. Both bounds are below $`T`$.

Thus equality requires $`y=1`$. This forces $`A_{00,00}=1`$, so the only nonzero part of $`W`$ is $`W_{i0,b0}`$. Equality in the trace and rank inequalities makes this a rank-$`r`$ orthogonal projector divided by $`\sqrt r`$, up to phase. This describes the amplitude of almost every optimal refined branch in this regime. Different instruments can realize it.

## When only a classical flag survives

Take $`r=1`$. Each normalized amplitude factors as $`W_{ij,b\beta}=X_{ij}Y_{b\beta}`$ with both factors of unit Frobenius norm. Use Schmidt bases to diagonalize $`X`$ with entries $`\sqrt{p_i}`$, acting on $`b`$ by the conjugate basis change to preserve the contraction. We can upper-bound every branch by one with $`Y`$ diagonal as well.

Indeed, flipping independent signs on the rows of $`Y`$ conjugates the output difference by the same signs on $`j`$, because $`A`$ is diagonal on that index. Put a uniform superposition of these sign choices into an extra fresh second-call idler. Measuring this register and undoing the corresponding signs recovers the original score. Keeping it coherent can only improve the optimum. The enlarged rows of $`Y`$ are orthogonal by sign averaging, so a local isometry on the idler puts them along basis vectors with lengths $`\sqrt{q_i}`$. Only the classical flag crossed the cut.

Now $`p,q`$ are probability vectors. With $`\epsilon=1/d`$ the matrix whose positive trace we need becomes

```math
\begin{aligned}
M&=|v\rangle\langle v|-\sum_{ij} D_{ij}|ij\rangle\langle ij|,\\
v&=\sum_i\sqrt{p_i q_i}|ii\rangle,\\
D_{ij}&=\epsilon q_j(p_i+p_j-\epsilon).
\end{aligned}
```

For $`d=2`$ the off-pair entries contribute no positive eigenvalues. The block on $`|00\rangle,|11\rangle`$ has diagonal $`q_0/4,q_1/4`$ and off-diagonal $`\sqrt{p_0p_1q_0q_1}`$. Its trace is $`1/4`$. The eigenvalue gap squared is at most $`(q_0-q_1)^2/16+q_0q_1\le1/4`$, so the positive trace is at most $`3/8`$. Equality holds for uniform $`p,q`$.

### A diagonal allowance in dimension at least three

Let $`[u]_+=\max\{u,0\}`$. Set

```math
\begin{aligned}
\delta_i&=\epsilon\sum_j[\epsilon-p_i-p_j]_+,\\
t_i&=a^2-\delta_i,\\
C_{ii}&=(1-2\epsilon)p_i+\epsilon^2,\\
C_{ij}&=\sqrt{p_i p_j}\quad(i\ne j).
\end{aligned}
```

The block on the equal-index vectors is $`\mathrm{diag}(\sqrt q)C\,\mathrm{diag}(\sqrt q)`$. Subtracting all positive diagonal contributions of $`-D`$ costs at most $`\sum_i q_i\delta_i`$ in positive trace. The remaining matrix has at most one positive eigenvalue, bounded by the largest eigenvalue of the original equal-index block. To bound that eigenvalue by $`\sum_i q_i t_i`$ it suffices to show

```math
z^\top C z\le\left(\sum_i \sqrt{t_i}z_i\right)^2
\quad(z_i\ge0).
```

Indeed take $`z_i=\sqrt{q_i}|w_i|`$ for any unit vector $`w`$, then use Cauchy–Schwarz. Adding the diagonal allowance recovers $`a^2=T`$.

It suffices to find $`k`$ with

```math
\begin{aligned}
t_i-C_{ii}&\ge k(1-p_i),\\
\sqrt{t_i t_j}&\ge(1-k)\sqrt{p_i p_j}\quad(i\ne j).
\end{aligned}
```

The difference of the two quadratic forms then dominates $`k\sum_{i\lt j}(\sqrt{p_j}z_i-\sqrt{p_i}z_j)^2`$.

**Dimension four and above.** Take $`k=1/4`$. At least one $`p_j\ge\epsilon`$, so $`t_i\ge a^2-(d-1)\epsilon^2=a(1-2\epsilon)\ge3/8`$. This proves the second inequality since $`\sqrt{p_i p_j}\le1/2`$. If $`p_i\ge\epsilon`$, the first slack is exactly $`(1-2\epsilon)(1-p_i)`$. Otherwise subtract $`C_{ii}`$ from the lower bound $`a(1-2\epsilon)`$. After also subtracting $`(1-p_i)/4`$, this expression decreases in $`p_i`$ down to at least $`(1-2\epsilon)^2-\epsilon^2-a/4\ge0`$ at $`p_i=\epsilon`$.

**Dimension three.** Take $`k=1/9`$ and write $`s=p_i`$. With $`j`$ running over the other two indices, at most one of the terms $`[3p_j-2]_+`$ is positive, and its value is at most $`[1-3s]_+`$. Thus

```math
9t_i\ge 4-[1-6s]_+-[1-3s]_+ .
```

On the intervals cut by $`1/6,1/3`$, the right side equals $`2+9s,3+3s,4`$ respectively. Each piece is at least $`2+2s`$ and at least $`8\sqrt{s(1-s)}`$. For the latter, square both sides. The first two quadratics after subtraction have positive leading coefficients and negative discriminants, and the last difference is $`16(1-2s)^2`$. The first bound proves the diagonal slack since $`9C_{ii}=1+3s`$. The second proves the cross bound since $`(1-p_i)(1-p_j)\ge p_i p_j`$ for distinct indices.

## A qubit with one qubit of memory

The remaining case is $`d=r=2`$. Write $`t=\|u\|^2`$, so $`A=|u\rangle\langle u|+R`$ with $`R\succeq0`$ of trace $`1-t`$. If $`u`$ has Schmidt coefficients $`\alpha,\beta`$, diagonalizing the block on the two equal-index vectors gives the positive trace of $`F(|u\rangle\langle u|)`$ as

```math
\phi(u)=\frac{t+\sqrt{t^2+12\alpha^2\beta^2}}4
\le\frac{3t}4 .
```

The negative of this traceless matrix has the same positive trace, so spectral decomposition and subadditivity bound the positive trace of $`-F(R)`$ by $`3(1-t)/4`$. Consequently

```math
g\le\tfrac34\phi(u)+\tfrac3{16}(1-t).
```

For $`t\le1/2`$ this gives $`g\le3/8`$. For $`t\ge1/2`$ the trace-norm bound $`\alpha+\beta\le1`$ implies $`2\alpha\beta\le1-t`$. Then $`t^2+3(1-t)^2\le1`$ and $`\phi(u)\le(t+1)/4`$, again giving $`g\le3/8=T`$. This proves optimality of direct forwarding.

[Return to the theorem](sequential-frontier.md) · [Check the four-level example](../learning/WORKED_EXAMPLE.md)
