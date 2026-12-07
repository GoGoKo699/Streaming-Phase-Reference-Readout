# Signal, reference, and receiver

The source sends $`n`$ qubits in known slot order. The bits $`x_1,\ldots,x_n`$ are independent and uniform. Bit $`x_t`$ is encoded as

```math
|\psi_{x_t}(\theta)\rangle
=\frac{|0\rangle+(-1)^{x_t}e^{i\theta}|1\rangle}{\sqrt2}.
```

The same unknown phase $`\theta`$ rotates every signal and a single supplied token. The signal charge has eigenvalues $`0,1`$. The token has support in charges $`0,\ldots,L`$, where $`L`$ is a nonnegative integer. We optimize its initial state within this span. A pure token has the form

```math
|c_\theta\rangle=\sum_{j=0}^{L}e^{ij\theta}c_j|j\rangle,
\qquad \sum_{j=0}^{L}|c_j|^2=1.
```

Here $`|j\rangle`$ can be any normalized vector in the charge-$`j`$ sector. The corresponding weight is zero when that charge is absent from the token. A common translation of all charge values has no effect on phase sensitivity. The physically relevant budget is the largest charge minus the smallest charge in the available spectrum. A consecutive ladder of span $`W`$ has $`W+1`$ levels.

## Allowed operations

The phase rotations act as $`e^{i\phi Q}`$ on a register of charge $`Q`$. All receiver operations are covariant under these rotations. Fresh ancillary states are invariant under the rotations. They may supply definite charge, and discarded systems may carry away definite charge. Every classical register, including a current guess, a past report, or a feedforward record, is invariant under phase rotations. Thus each classical outcome of an instrument has a covariant quantum map. Within any fixed total-charge sector the model allows arbitrary operations.

The **collective receiver** applies one charge-invariant measurement to the token and all $`n`$ signals. Its output is an $`n`$-bit word.

The **streaming receiver** processes the token and first qubit in the first slot. It then processes the next signal together with the quantum state and classical records it retained. It announces $`\hat x_t`$ before signal $`t+1`$ arrives. Each announcement is irrevocable. At each cut between arrivals the **total** charge spectrum of all retained quantum registers has span at most $`W`$. Charge degeneracy and the size of neutral records are unrestricted. All retained quantum systems count, including stored ancillary systems and unused parts of old signals. The cap applies on each transcript if the receiver chooses its next register classically. The active incoming qubit and temporary ancillary systems used during a slot are outside the interarrival budget. The final quantum output may be discarded. The interarrival budget applies for $`n\ge2`$.

## Success criterion

The score is the unconditional probability $`\Pr(\hat x=x)`$ that the whole word is correct. Each trial supplies exactly one aligned token and one signal per bit. The receiver may consume the token. Every trial ends with a full word, including on an overflow or a failed internal operation. Covariance makes the score independent of $`\theta`$, so a shared phase twirl gives the same figure of merit. We use $`P_{\mathrm{batch}}(n,L)`$ for the optimum collective score and $`P_{\mathrm{stream}}(n,L,W)`$ for the optimum streaming score, each with the token optimized under the same initial span bound.

The charge-span resource measures which charge coherences can be retained. The finite-width receiver on a consecutive ladder gives one concrete implementation within the model.
