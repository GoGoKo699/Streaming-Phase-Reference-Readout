# The width-one tangent certificate

The [charge-block reduction](thermal-token.md#causal-reduction) and the [phase envelope](thermal-token-width-two.md#phase-maximum) reduce the width-one converse to two diagonal effect budgets. The three entries of each budget refer to the bath labels $`00,01,10`$. The token weight $`1/2`$ cancels against the two identical interior charge sectors.

For a vector in the first budget, set $`u=|a|^2`$ and take the aligned phases. After scaling to $`b=1`$, define $`g(u,c)=f(\sqrt u,1,c)`$. Homogeneity extends the resulting bound to arbitrary $`b\ne0`$, and lower semicontinuity extends it to $`b=0`$. For the second budget the middle mode is absent. Write $`H(u,v)=f(\sqrt u,0,\sqrt v)`$. Substitution into the sector formula gives

```math
H(u,v)=\frac{2u^3+8u^2v+5uv^2+v^3}{2(3u^2+3uv+v^2)}.
```

This function is concave on the nonnegative quadrant. It is the perspective of $`H(1,v)`$, whose second derivative is the negative of $`(v^3+12v^2+27v+15)/(v^2+3v+3)^3`$. The tangent plane to $`H`$ at any positive pair therefore bounds every two-mode effect vector.

## A global tangent for the three-mode sector

The [exact verifier](../verification/verify_thermal_width1.py) forms $`G(r)=g(1-r^2,r)+H(r^2,1-r^2)`$ using the same sector polynomials. It isolates the stationary root in $`[0.59056907708420,0.59056907708421]`$ by exact rational interval evaluation. The derivative numerator has opposite signs at the endpoints and a strictly negative derivative within the interval. The derivative denominator is positive there.

Let $`u_0=1-r^2`$. Define the coefficients $`\ell_a=\partial_u g(u_0,r)`$, $`\ell_c=\partial_c g(u_0,r)/(2r)`$, and $`\ell_b=g(u_0,r)-\ell_a u_0-\ell_c r^2`$. They give a tangent in the squared magnitudes. To check the global upper bound, take the polynomial gap obtained by multiplying $`\ell_a u+\ell_b+\ell_c c^2-g(u,c)`$ by the positive sector denominator and clearing the coefficient denominators. The verifier checks its nonnegativity on the entire positive quadrant in six regions.

| Region relative to $`(u_0,r)`$ | Nonnegative coordinate substitution |
| --- | --- |
| Above in both coordinates | $`u=u_0+s,\ c=r+t`$, then split into the two regions $`s\ge t`$ and $`t\ge s`$ |
| Below in both coordinates | $`u=u_0/(1+s),\ c=r/(1+t)`$, then split into the same two regions |
| Above in one coordinate | Use the above substitution for that coordinate and the below substitution for the other |

For each split, replace the larger coordinate by the sum of two nonnegative coordinates. Clear powers of $`1+s`$ and $`1+t`$ wherever they appear. Each transformed coefficient is an integer polynomial in $`r`$ after clearing a common positive denominator. Exact rational interval Horner evaluation certifies that every coefficient is either identically zero or strictly positive throughout the isolating interval. This proves $`\ell_a|a|^2+\ell_b|b|^2+\ell_c|c|^2`$ is a global upper bound on the score of a three-mode effect.

## Apply both planes to all flags

Sum the three-mode plane over the first budget $`(x,1,1-x)`$. Sum the two-mode plane at $`(r^2,1-r^2)`$ over the second budget $`(1-x,0,x)`$. Their combined slope in $`x`$ is zero because $`G'(r)=0`$. Hence every causal width-one receiver has score at most $`1/3+G(r)`$. The two aligned phase orbits at $`x=1-r^2`$ reach equality and are realized by the square-root interval Kraus maps. The exact optimum is $`2.2084518408386659566`$ to the displayed precision.

If the first flag projects onto $`\{0,1\}`$ or $`\{2\}`$ while preserving each window, its fixed $`A=I`$ omits the allocation optimization. The width-two plane bounds the full interior sector. The two-mode tangent at equal squared amplitudes bounds the second sector's two-mode part. Their attainable contributions with the token weight are $`427/438`$ and $`4/7`$. The singleton contributes $`1/4`$, giving $`4353/2044`$ after the $`1/3`$ from the two extremes.
