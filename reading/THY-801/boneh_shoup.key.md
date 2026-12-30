# A Graduate Course in Applied Cryptography: Answer Key

`THY-801` · [assignment sheets](boneh_shoup.md) · [test forms](boneh_shoup.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Security games, advantage and the hybrid argument

**Opening questions**

1. The absolute difference between the probabilities that the adversary outputs 1 in experiment 0 and in experiment 1. The scheme is secure if every efficient adversary has negligible advantage.
2. The adversary asks for the encryption of $m_0$, then submits the challenge pair $(m_0, m_1)$ and compares the challenge ciphertext with the one it already has. It wins with advantage 1.

**The steps left to you**

1. Compute the probability that each distinguisher outputs 1 on an output of $G$.
2. Subtract.

Answer: On $G$ the last bit is 1 with probability $1/4$, so $A$ has advantage $|1/4 - 1/2| = 1/4$. $B$ outputs 1 with probability 1 on $G$, so its advantage is $1/2$.

**Form A**

- **a1.** (1) Hybrid $H_j$: the first $j$ pairs are answered with an encryption of the right-hand message, the rest with the left-hand message; $H_0$ and $H_Q$ are the two experiments. (2) Adjacent hybrids differ only in the answer to query $j$. (3) The reduction forwards query $j$ to its own single-message challenger and answers all other queries by encrypting the appropriate message itself; this is possible because it holds the public key. (4) Its advantage equals the gap between $H_{j-1}$ and $H_j$, so each gap is at most $\epsilon$. (5) Triangle inequality: at most $Q \epsilon = 2^{20} \cdot 2^{-100} = 2^{-80}$.
- **a2.** For $m_0$ the ciphertext is uniform on $\{0,1,2,3\}$, so $c = 4$ never happens. For $m_1$ it is uniform on $\{1,2,3,4\}$, so $c = 4$ has probability $1/4$. Advantage $1/4$. No adversary does better because the advantage is at most the statistical distance of the two ciphertext distributions, which is $\frac{1}{2}(1/4 + 0 + 0 + 0 + 1/4) = 1/4$.

**Form B**

- **b1.** (1) $H_0$: the real output $G(a) \| G(b)$ with $(a, b) = G(s)$. (2) $H_1$: $a$ and $b$ are truly random; a distinguisher between $H_0$ and $H_1$ gives a distinguisher for $G$ that applies $G$ to both halves of its challenge. (3) $H_2$: the first half is truly random and the second is $G(b)$; the reduction embeds its challenge as the first half and computes $G(b)$ itself. (4) $H_3$: both halves are truly random; the reduction embeds its challenge as the second half. (5) Three steps of at most $\epsilon$ each give at most $3 \epsilon = 3 \cdot 2^{-90}$.
- **b2.** For $m_0$ the ciphertext is uniform on $\{0,1,2\}$, so the adversary never outputs 1. For $m_1$ it is uniform on $\{2,3,4\}$, so it outputs 1 with probability $2/3$. Advantage $2/3$. No adversary does better because the statistical distance of the two distributions is $\frac{1}{2}(1/3 + 1/3 + 0 + 1/3 + 1/3) = 2/3$: they overlap only at $c = 2$.

**Explanation: one point for each**

- The two experiments to be compared are joined by a chain of intermediate experiments, the hybrids.
- Neighbouring hybrids differ in exactly one place where a single use of the underlying assumption applies.
- For each neighbouring pair a reduction embeds its own challenge at that place and simulates everything else by itself.
- The reduction must be efficient and must be able to produce the rest of the experiment without the secret it is attacking.
- The triangle inequality adds the gaps, so the total advantage is at most the number of hybrids times the advantage against the assumption.

## u02: Schnorr identification: completeness, special soundness and honest-verifier zero knowledge

**Opening questions**

1. The discrete logarithm $\alpha$ of the public key $u = g^\alpha$. Messages: a commitment $u_t = g^{\alpha_t}$ for random $\alpha_t$, a random challenge $c$ from the verifier, and the response $\alpha_z = \alpha_t + \alpha c \bmod q$. The verifier checks $g^{\alpha_z} = u_t \cdot u^c$.
2. Two accepting conversations with the same commitment and different challenges give two linear equations in $\alpha$ and $\alpha_t$, from which anyone computes $\alpha = (\alpha_z - \alpha_z')/(c - c') \bmod q$.

**The steps left to you**

1. Compute the two differences modulo 11 and the inverse of the challenge difference.
2. Multiply, and check that $g$ to the result equals $u$.

Answer: $\alpha = (4 - 6)/(3 - 8) = (-2)/(-5) = 2 \cdot 5^{-1} \bmod 11$. Since $5 \cdot 9 = 45 \equiv 1$, $5^{-1} = 9$ and $\alpha = 18 \bmod 11 = 7$. Check: $2^7 \bmod 23 = 13 = u$.

**Form A**

- **a1.** Left side: $2^{13} \bmod 47 = 14$. Right side: $42^5 \bmod 47 = 24$ and $28 \cdot 24 = 672 \bmod 47 = 14$. Both sides are 14, so the conversation is accepted.
- **a2.** $\alpha = (13 - 6)/(5 - 17) = 7 \cdot (-12)^{-1} = 7 \cdot 11^{-1} \bmod 23$. Since $11 \cdot 21 = 231 \equiv 1$, the inverse is 21 and $\alpha = 147 \bmod 23 = 9$. Check: $2^9 = 512 \bmod 47 = 42 = u$.

**Form B**

- **b1.** Left side: $4^7 \bmod 59 = 41$. Right side: $35^6 \bmod 59 = 29$ and $17 \cdot 29 = 493 \bmod 59 = 21$. Since $41 \ne 21$ the conversation is rejected. (The response that would be accepted is 5, since $4^5 \bmod 59 = 21$.)
- **b2.** $\alpha = (5 - 16)/(6 - 19) = (-11) \cdot (-13)^{-1} = 11 \cdot 13^{-1} \bmod 29$. Since $13 \cdot 9 = 117 \equiv 1$, the inverse is 9 and $\alpha = 99 \bmod 29 = 12$. Check: $4^{12} \bmod 59 = 35 = u$.

**Explanation: one point for each**

- A simulator without the secret picks the challenge $c$ and the response $\alpha_z$ at random first and sets $u_t = g^{\alpha_z} u^{-c}$.
- The simulated conversation is accepting and has exactly the distribution of a real conversation with an honest verifier, so real conversations reveal nothing about the secret.
- The simulation fails against a verifier who chooses $c$ after seeing $u_t$ in a way that depends on it, which is why the guarantee is only for honest verifiers.
- Special soundness: from two accepting conversations with the same commitment and different challenges the secret is computed as $(\alpha_z - \alpha_z')/(c - c')$.
- A prover that succeeds with noticeable probability can be rewound to give two such conversations, so it could compute the discrete logarithm; under the discrete logarithm assumption impersonation is infeasible.

## u03: From identification to signatures: the Fiat-Shamir transform

**Opening questions**

1. The output of a hash function applied to the message and the commitment (and, for proofs, the statement). In the security proof the hash is modelled as a random oracle.
2. The prover can fix the commitment and the response first, compute the challenge, and only then solve for a statement that makes the check pass. It obtains valid proofs for statements whose witness it does not know.

**The steps left to you**

1. Apply the special soundness formula to the two responses and challenges.
2. Check the result against the public key.

Answer: $\alpha = (7 - 0)/(5 - 4) = 7 \bmod 11$, and $2^7 \bmod 23 = 13 = u$.

**Form A**

- **a1.** Challenge: $c = (33 + 28) \bmod 23 = 15$. Left side: $2^7 \bmod 47 = 34$. Right side: $42^{15} \bmod 47 = 6$ and $28 \cdot 6 = 168 \bmod 47 = 27$. Since $34 \ne 27$ the signature is rejected. (The same pair is a valid signature on $m = 10$, where $c = 12$ and $42^{12} \equiv 18$, $28 \cdot 18 \equiv 34$.)
- **a2.** $c = 7$. The check $g^{\alpha_z} = u_t u^c$ gives $u^7 = 2^{10} \cdot 3^{-1} \bmod 47$. $2^{10} \bmod 47 = 37$ and $3^{-1} = 16$, so $u^7 = 592 \bmod 47 = 28$. Raise to $7^{-1} \bmod 23 = 10$: $u = 28^{10} \bmod 47 = 4$. Check: $4^7 \bmod 47 = 28$ and $3 \cdot 28 = 84 \bmod 47 = 37 = 2^{10}$. The forger never needed the discrete logarithm of $u_t$, so it has a proof for a key chosen after the fact; hashing $u$ into the challenge prevents this.

**Form B**

- **b1.** Challenge: $c = (24 + 17) \bmod 29 = 12$. Left side: $4^{19} \bmod 59 = 19$. Right side: $35^{12} \bmod 59 = 15$ and $17 \cdot 15 = 255 \bmod 59 = 19$. Both sides are 19, so the signature is valid.
- **b2.** $c = 11$. The check $g^{\alpha_z} = u_t u^c$ gives $u^{11} = 4^6 \cdot 5^{-1} \bmod 59$. $4^6 \bmod 59 = 25$ and $5^{-1} = 12$, so $u^{11} = 300 \bmod 59 = 5$. Raise to $11^{-1} \bmod 29 = 8$: $u = 5^{8} \bmod 59 = 45$. Check: $45^{11} \bmod 59 = 5$ and $5 \cdot 5 = 25 \bmod 59 = 25 = 4^6$. The forger never needed the discrete logarithm of $u_t$, so it has a proof for a key chosen after the fact; hashing $u$ into the challenge prevents this.

**Explanation: one point for each**

- The challenge is the hash of the message and the commitment, and the hash is modelled as a random oracle that the reduction controls.
- Signing queries are answered without the secret key by the zero-knowledge simulator, programming the oracle at the simulated point.
- A forger must have asked the oracle about its forged message and commitment, otherwise it guesses the challenge only with negligible probability.
- The reduction runs the forger again with the same randomness but a fresh oracle answer at that query (rewinding, the forking lemma), and gets two forgeries with the same commitment and different challenges.
- Special soundness then yields the discrete logarithm of the public key; the rewinding costs a loss in the reduction that is roughly quadratic in the forger's success probability.

## u04: Learning with errors, Regev encryption and Ring-LWE

**Opening questions**

1. Given a random matrix $A$ over $\mathbb{Z}_q$ and $b = As + e \bmod q$, where $s$ is secret and $e$ has small entries, find $s$. The decision version asks to tell $(A, b)$ from a uniformly random pair.
2. Elimination multiplies and adds the equations with large coefficients modulo $q$, so the small errors are multiplied too and become as large as $q$; the result carries no information about $s$.

**The steps left to you**

1. Compute the two inner products and reduce them modulo 89.
2. Subtract from $b$ and round.

Answer: First: $\langle a, s \rangle = 340 \equiv 73$, $d = 30 - 73 \equiv 46$, close to 44, so $m = 1$ (error 2). Second: $\langle a, s \rangle = 247 \equiv 69$, $d = 73 - 69 = 4$, close to 0, so $m = 0$ (error 4).

**Form A**

- **a1.** $us = 6 + 9x + 22x^2 + 28x^3$. $w = v - us = (0, 17, -20, 1)$ in the centred range. Bits 0, 1, 1, 0, so the message is $x + x^2$.
- **a2.** The total error is at most $3r$ in absolute value. $q/4 = 832.25$, so $3r \le 832$ gives $r \le 277$ (then $3r = 831$). Decryption computes the error plus the message bit times about $q/2$ and rounds to the nearer of 0 and $q/2$; these two points are $q/2$ apart, so rounding is right exactly when the error moves the value by less than half of that, $q/4$.

**Form B**

- **b1.** $us = 39 + 27x + 18x^2 + 11x^3$. $w = v - us = (20, -20, -1, 19)$ in the centred range. Bits 1, 1, 0, 1, so the message is $1 + x + x^3$.
- **b2.** The total error is at most $5r$. $q/4 = 3072.25$, so $5r \le 3072$ gives $r \le 614$ (then $5r = 3070$). A total error of 3100 exceeds $q/4$: an encryption of 0 lands nearer to $q/2 = 6144$ than to 0 and decrypts to 1, and an encryption of 1 likewise decrypts to 0.

**Explanation: one point for each**

- The public key is $(A, b = As + e)$ and the secret key is $s$; a ciphertext of a bit $m$ is $(r^T A, \; r^T b + m \lfloor q/2 \rfloor)$ for a random 0/1 vector $r$.
- Decryption subtracts $r^T A s$ and is left with $r^T e + m \lfloor q/2 \rfloor$; it rounds to 0 or $q/2$, which is correct when $|r^T e| < q/4$.
- First security step: by decision LWE the public key is indistinguishable from a uniformly random pair $(A, b)$.
- Second step: with a uniformly random public key and enough samples, the leftover hash lemma makes $(r^T A, r^T b)$ statistically close to uniform, so the ciphertext hides $m$.
- Ring-LWE replaces the matrix by one ring element and vectors by polynomials, which shrinks the keys and makes multiplication fast, under a hardness assumption about ideal lattices.
