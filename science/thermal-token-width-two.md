# Sector score and the width-two certificate

The [causal reduction](thermal-token.md) identifies an interior detector sector with the bath amplitudes $`(a,b,c,0)`$ and a token weight $`1/2`$. The sector score $`f`$ below excludes that token weight. It is homogeneous of degree two in the amplitudes. For $`a\ne 0`$, divide by $`a`$ and calculate $`f(1,b,c)`$. The opposite phase symmetry sets $`b`$ real. Write $`S=|b|^2+|c|^2`$, $`P=|bc|^2`$, and $`z=\operatorname{Re}(bc)`$.

## Exact sector formula

The [symbolic verifier](../verification/verify_width2.py) records explicit rational polynomials $`N,D`$ with $`f(1,b,c)=N(S,P,z)/D(S,P,z)`$. It checks the collision contraction and the score using the following identities. If $`A=16\rho`$ and $`B=16\dot\rho`$, the SLD formula is $`f=\operatorname{Tr}[B\,\mathcal L_A^{-1}(B)]/8`$, where $`\mathcal L_A(X)=AX+XA`$. The contraction at $`a=1`$ gives $`\det A=1`$. Hence $`A`$ and the Sylvester map are positive definite. The verifier constructs the reciprocal of $`x+y`$ in the polynomial ring modulo the characteristic equation of $`A`$ in each variable. Inserting the resulting left and right matrix powers gives $`N/D`$ by an exact polynomial identity. The denominator is the product of the six eigenvalue pair sums $`\lambda_i+\lambda_j`$ for $`i<j`$, and is positive.

## Phase maximum

Let $`t=\sqrt P`$ and $`v=S-2t`$. Both are nonnegative, and $`-t\le z\le t`$. Divide $`N(S,P,t)D(S,P,z)-N(S,P,z)D(S,P,t)`$ by $`t-z`$. Substitute $`S=2t+v,\ P=t^2,\ z=t(k-1)/(k+1)`$ and multiply by $`(1+k)^2`$. The verifier confirms that every nonzero coefficient in $`t,v,k`$ is positive. These substitutions cover $`z<t`$ for $`t>0`$, with equality immediate at $`z=t`$. An aligned nonnegative amplitude vector therefore maximizes the score for fixed squared magnitudes.

## Width-two supporting plane

Put $`\lambda=32699/47961`$ and $`\mu=30407/47961`$. At the aligned phase and with $`S=2t+v`$, the polynomial $`(\lambda+\mu S)D-N`$ has constant coefficient in $`v`$

```math
\frac{16(t-1)^2(4t^2+8t+5)(77118t^2+90571t+31335)}{47961}.
```

Its degree-one coefficient in $`v`$ is the sum of positive odd powers of $`t`$ and a positive quadratic in $`t^2`$. Higher coefficients in $`v`$ have nonnegative coefficients in $`t`$. The verifier checks all three statements. This proves $`f(a,b,c)\le\lambda|a|^2+\mu(|b|^2+|c|^2)`$. At $`a=0`$ the bound follows by lower semicontinuity of the SLD information, which is the supremum of the corresponding quadratic variational expression over Hermitian readout operators. The aligned vector $`(1,1,1)`$ attains equality and has $`f=427/219`$. Its three Fourier orbit effects exhaust each interior charge block. The token factor and the two extreme blocks give $`F_2^\star=500/219`$.
