# Introduction to Linear Algebra: Answer Key

`MTH-501` · [assignment sheets](strang_ila.md) · [test forms](strang_ila.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Elimination, the factorisation A = LU and rank

**Opening questions**

1. Exchange the row with a lower row that has a non-zero entry there. If none exists, that column has no pivot; for a square matrix this means the matrix is singular.
2. With $0 = 0$ there are infinitely many solutions (one free variable at least). With $0 = 5$ there is no solution.

**The steps left to you**

1. Carry out the second elimination step and read off the last multiplier and pivot.
2. Apply the same steps to $b$, then back substitute.

Answer: Pivots 2, 3, 4; multipliers $l_{21} = 2$, $l_{31} = 3$, $l_{32} = 2$; $c = (3, 6, 4)$ and $x = (1, 1, 1)$.

**Form A**

- **a1.** $L$ has rows (1, 0, 0), (3, 1, 0), (-2, 4, 1); $U$ has rows (2, 1, 3), (0, 1, -1), (0, 0, 2). Forward substitution gives $c = (7, -3, 4)$ and back substitution gives $x = (1, -1, 2)$.
- **a2.** Elimination leaves rows (1, 2, 3), (0, c - 4, 0) and (0, 0, c - 3). The rank is 2 when $c = 4$ or $c = 3$ and 3 for every other $c$. It is never 1.

**Form B**

- **b1.** $L$ has rows (1, 0, 0), (2, 1, 0), (-1, 3, 1); $U$ has rows (3, 1, 2), (0, 2, 1), (0, 0, -1). Forward substitution gives $c = (5, 1, 1)$ and back substitution gives $x = (2, 1, -1)$.
- **b2.** Elimination leaves rows (1, 2, 1), (0, c - 4, 0) and (0, 0, c - 2). The rank is 2 when $c = 4$ or $c = 2$ and 3 for every other $c$. It is never 1.

**Explanation: one point for each**

- Each elimination step subtracts a multiple of a pivot row from a lower row, which is multiplication by a lower triangular elimination matrix.
- Undoing the steps in reverse order puts the multipliers, unchanged, into the entries of $L$ below a unit diagonal.
- $U$ is the upper triangular matrix left at the end, with the pivots on its diagonal.
- Solving $Ax = b$ becomes two triangular solves: $Lc = b$ forward, then $Ux = c$ backward.
- If a zero appears in a pivot position a row exchange is needed, and the factorisation becomes $PA = LU$.

## u02: Vector spaces, the nullspace and the complete solution of Ax = b

**Opening questions**

1. The nullspace has dimension $5 - 3 = 2$. Yes: with three pivots there is one in every row, so the column space is all of three-dimensional space.
2. Set that free variable to 1 and the other free variables to 0, then read the pivot variables from $R$: they are minus the entries of the free column.

**The steps left to you**

1. Write one special solution for each of the free columns 2 and 4.
2. Reduce $b$ with the same row operations, check the zero row, and read off a particular solution with the free variables set to zero.

Answer: $x = (2, 0, 1, 0) + s(-2, 1, 0, 0) + t(-3, 0, -2, 1)$.

**Form A**

- **a1.** $R$ has rows (1, 2, 0, -1), (0, 0, 1, 1), (0, 0, 0, 0); rank 2. $x = (0, 0, 1, 0) + s(-2, 1, 0, 0) + t(1, 0, -1, 1)$.
- **a2.** Row 3 is row 1 plus row 2, so the condition is $b_3 = b_1 + b_2$. For $b = (1, 3, 4)$: $x = (-2, 0, 1) + s(-2, 1, 0)$.

**Form B**

- **b1.** $R$ has rows (1, -1, 0, -3), (0, 0, 1, 2), (0, 0, 0, 0); rank 2. $x = (-1, 0, 1, 0) + s(1, 1, 0, 0) + t(3, 0, -2, 1)$.
- **b2.** Row 3 is row 2 minus row 1, so the condition is $b_3 = b_2 - b_1$. For $b = (2, 5, 3)$: $x = (0, 0, 1) + s(-3, 1, 0)$.

**Explanation: one point for each**

- If $Ax_p = b$ and $Ax_n = 0$ then $A(x_p + x_n) = b$ by linearity.
- Conversely the difference of any two solutions is sent to zero, so it lies in the nullspace.
- The nullspace is spanned by the special solutions, one for each free column, so its dimension is the number of columns minus the rank.
- A particular solution is found by setting the free variables to zero and reading the pivot variables from the reduced right-hand side.
- A solution exists only when every zero row of the reduced matrix meets a zero on the right-hand side.

## u03: Independence, basis, dimension and the four fundamental subspaces

**Opening questions**

1. $r$, $r$, $n - r$ and $m - r$.
2. Row operations keep the row space and the nullspace. They change the column space and the left nullspace, although the dimensions stay the same.

**The steps left to you**

1. Use the rank to write the four dimensions.
2. Find a vector $y$ with $y^T A = 0$ by looking for a combination of the rows that gives the zero row.

Answer: Rank 2; dimensions: column space 2, row space 2, nullspace 0, left nullspace 1. Row 2 is twice row 1, so $y = (-2, 1, 0)$ spans the left nullspace.

**Form A**

- **a1.** Rank 2, pivots in columns 1 and 3. Row space: (1, 2, 0, -1), (0, 0, 1, 2). Column space: (1, 2, 3), (1, 3, 4). Nullspace: (-2, 1, 0, 0), (1, 0, -2, 1). Left nullspace: (1, 1, -1). Any other bases of the same subspaces score in full.
- **a2.** Rank $9 - 5 = 4$. The left nullspace has dimension $6 - 4 = 2$. $b$ must be orthogonal to the left nullspace, which is 2 independent conditions.

**Form B**

- **b1.** Rank 2, pivots in columns 1 and 2. Row space: (1, 0, 1, -1), (0, 1, 1, 1). Column space: (1, 2, 1), (1, 3, 2). Nullspace: (-1, -1, 1, 0), (1, -1, 0, 1). Left nullspace: (1, -1, 1). Any other bases of the same subspaces score in full.
- **b2.** Rank $8 - 5 = 3$. The nullspace has dimension $5 - 3 = 2$, so a solvable system has a two-parameter family of solutions.

**Explanation: one point for each**

- The row space and the column space both have dimension equal to the rank $r$.
- The nullspace has dimension $n - r$ and the left nullspace has dimension $m - r$.
- The nullspace is orthogonal to the row space, because $Ax = 0$ says that $x$ is orthogonal to every row.
- The left nullspace is orthogonal to the column space for the same reason applied to the transpose.
- Each pair fills its whole space: every vector in $n$ dimensions splits into a row space part plus a nullspace part.

## u04: Orthogonality, projections, least squares and Gram-Schmidt

**Opening questions**

1. $p = \frac{a^T b}{a^T a}\,a$. The error is perpendicular to $a$.
2. The normal equations $A^T A\hat{x} = A^T b$. The solution is unique exactly when the columns of $A$ are independent.

**The steps left to you**

1. Compute $p$ and $e = b - p$, and check that $e$ is perpendicular to $a$.
2. Write $P = \frac{a a^T}{a^T a}$ as rows.

Answer: $p = (1, 2, 2)$, $e = (2, -2, 1)$, and $P$ is $\frac{1}{9}$ times the matrix with rows (1, 2, 2), (2, 4, 4), (2, 4, 4).

**Form A**

- **a1.** $4C + 2D = 7$ and $2C + 6D = 9$. $C = \frac{6}{5}$, $D = \frac{11}{10}$. $e = (-\frac{1}{10}, -\frac{1}{5}, \frac{7}{10}, -\frac{2}{5})$ and $\|e\|^2 = \frac{7}{10}$.
- **a2.** $A = (1, -1, 0)$; $B = b - A = (1, 1, 1)$; $C = c - 0 \cdot A - \frac{5}{3}B = (-\frac{2}{3}, -\frac{2}{3}, \frac{4}{3})$. $q_1 = \frac{1}{\sqrt{2}}(1, -1, 0)$, $q_2 = \frac{1}{\sqrt{3}}(1, 1, 1)$, $q_3 = \frac{1}{\sqrt{6}}(-1, -1, 2)$.

**Form B**

- **b1.** $4C - 2D = 6$ and $-2C + 6D = -11$. $C = \frac{7}{10}$, $D = -\frac{8}{5}$. $e = (\frac{1}{10}, -\frac{3}{10}, \frac{3}{10}, -\frac{1}{10})$ and $\|e\|^2 = \frac{1}{5}$.
- **b2.** $A = (1, 0, 1)$; $B = b - A = (1, 1, -1)$; $C = c - \frac{3}{2}A + \frac{2}{3}B = (-\frac{5}{6}, \frac{5}{3}, \frac{5}{6})$. $q_1 = \frac{1}{\sqrt{2}}(1, 0, 1)$, $q_2 = \frac{1}{\sqrt{3}}(1, 1, -1)$, $q_3 = \frac{1}{\sqrt{6}}(-1, 2, 1)$.

**Explanation: one point for each**

- When $b$ is not in the column space, the closest reachable vector is the projection $p$ of $b$ onto the column space.
- Closest means that the error $e = b - p$ is perpendicular to the column space.
- Perpendicular to every column means $A^T(b - A\hat{x}) = 0$.
- Rearranged this is $A^T A\hat{x} = A^T b$.
- $A^T A$ is invertible exactly when the columns of $A$ are independent, and then $\hat{x}$ is unique.

## u05: Determinants: properties, cofactors and Cramer's rule

**Opening questions**

1. $\det(2A) = 2^3 \cdot 5 = 40$, $\det(A^{-1}) = \frac{1}{5}$, $\det(A^T A) = 25$.
2. An exchange reverses the sign, multiplying a row by $t$ multiplies the determinant by $t$, and subtracting a multiple of another row leaves it unchanged.

**The steps left to you**

1. Compute the 2 by 2 determinant and factor the product.
2. Set the product to zero.

Answer: $\det = (c - 1)(c^2 - 4) = (c - 1)(c - 2)(c + 2)$, so the matrix is singular for $c = 1$, $c = 2$ and $c = -2$.

**Form A**

- **a1.** Elimination without row exchanges gives pivots 1, 1, 1, 2, so the determinant is 2.
- **a2.** $\det A = 4$. Replacing column 2 by $b$ gives the matrix with rows (2, 5, 1), (1, 10, 2), (1, 3, 1), whose determinant is 6. $x_2 = \frac{6}{4} = \frac{3}{2}$.

**Form B**

- **b1.** Elimination without row exchanges gives pivots 1, 1, 1, 10, so the determinant is 10.
- **b2.** $\det A = 7$. Replacing column 2 by $b$ gives the matrix with rows (3, 5, 0), (1, 6, 1), (2, 4, 1), whose determinant is 11. $x_2 = \frac{11}{7}$.

**Explanation: one point for each**

- Subtracting a multiple of one row from another does not change the determinant.
- Each row exchange reverses the sign.
- Elimination therefore leaves a triangular matrix whose determinant is plus or minus that of the original.
- The determinant of a triangular matrix is the product of its diagonal entries, which are the pivots.
- A singular matrix has fewer pivots than rows, so elimination produces a zero row and the determinant is zero.

## u06: Eigenvalues, diagonalisation and symmetric positive definite matrices

**Opening questions**

1. They solve $\lambda^2 - 7\lambda + 10 = 0$, so they are 2 and 5.
2. The matrix with rows (2, 1) and (0, 2). Its eigenvalue 2 is repeated and it has only one independent eigenvector, (1, 0).

**The steps left to you**

1. Solve $(A - I)x = 0$ and scale the solution so that its entries add to 1.
2. Write $u_0$ as the steady state plus a multiple of (1, -1), then multiply each part by its eigenvalue to the power $k$.

Answer: Eigenvalues 1 and 0.5; steady state (0.6, 0.4); $A^k u_0 = (0.6, 0.4) + (0.5)^k(0.4, -0.4)$.

**Form A**

- **a1.** Eigenvalues 5 and $-1$ with eigenvectors (1, 1) and (2, -1). $u = \frac{1}{3}(1, 1) + \frac{1}{3}(2, -1)$, so $A^6 u = \frac{15625}{3}(1, 1) + \frac{1}{3}(2, -1) = (5209, 5208)$.
- **a2.** The leading determinants are 2, 3 and $3c - 2$, so it is positive definite exactly when $c > \frac{2}{3}$. At $c = 1$ the pivots are $2$, $\frac{3}{2}$ and $\frac{1}{3}$.

**Form B**

- **b1.** Eigenvalues 5 and $-2$ with eigenvectors (1, 1) and (3, -4). $u = \frac{4}{7}(1, 1) + \frac{1}{7}(3, -4)$, so $A^5 u = \frac{4 \cdot 3125}{7}(1, 1) - \frac{32}{7}(3, -4) = (1772, 1804)$.
- **b2.** The leading determinants are 3, 5 and $5c - 3$, so it is positive definite exactly when $c > \frac{3}{5}$. At $c = 1$ the pivots are $3$, $\frac{5}{3}$ and $\frac{2}{5}$.

**Explanation: one point for each**

- An $n$ by $n$ matrix can be diagonalised exactly when it has $n$ independent eigenvectors.
- Distinct eigenvalues guarantee independent eigenvectors; a repeated eigenvalue may or may not supply enough.
- With the eigenvectors as the columns of $X$, $AX = X\Lambda$, so $A = X\Lambda X^{-1}$.
- Then $A^k = X\Lambda^k X^{-1}$, because the inner factors $X^{-1}X$ cancel.
- A real symmetric matrix can always be diagonalised, with real eigenvalues and orthonormal eigenvectors.

## u07: The singular value decomposition

**Opening questions**

1. They are the square roots of the eigenvalues of $A^T A$. The number of non-zero singular values is the rank of $A$.
2. 5 and 3: for a symmetric matrix the singular values are the absolute values of the eigenvalues, listed in decreasing order.

**The steps left to you**

1. Normalise the column and the row to get $u_1$ and $v_1$.
2. The single singular value is the product of the two lengths.

Answer: $\sigma_1 = \sqrt{5} \cdot 3 = 3\sqrt{5}$, $u_1 = \frac{1}{\sqrt{5}}(1, 2)$, $v_1 = \frac{1}{3}(1, 2, 2)$. Check: $\sigma_1^2 = 45$ is the sum of the squares of all entries.

**Form A**

- **a1.** $A^T A$ has rows (2, 1), (1, 2) with eigenvalues 3 and 1: $\sigma_1 = \sqrt{3}$, $\sigma_2 = 1$. $v_1 = \frac{1}{\sqrt{2}}(1, 1)$, $v_2 = \frac{1}{\sqrt{2}}(1, -1)$, $u_1 = \frac{1}{\sqrt{6}}(1, 2, 1)$, $u_2 = \frac{1}{\sqrt{2}}(1, 0, -1)$. Closest rank 1 matrix $\sigma_1 u_1 v_1^T$: rows $(\frac{1}{2}, \frac{1}{2})$, $(1, 1)$, $(\frac{1}{2}, \frac{1}{2})$.
- **a2.** Rank 1: $A$ is the column (1, 3) times the row (1, 2), so $\sigma_1 = \sqrt{10}\sqrt{5} = 5\sqrt{2}$ and $\sigma_2 = 0$. $A^+ = \frac{v_1 u_1^T}{\sigma_1}$ is $\frac{1}{50}$ times the matrix with rows (1, 3), (2, 6). $x^+ = A^+ b = (\frac{2}{25}, \frac{4}{25})$.

**Form B**

- **b1.** $A^T A$ has rows (5, 1), (1, 5) with eigenvalues 6 and 4: $\sigma_1 = \sqrt{6}$, $\sigma_2 = 2$. $v_1 = \frac{1}{\sqrt{2}}(1, 1)$, $v_2 = \frac{1}{\sqrt{2}}(1, -1)$, $u_1 = \frac{1}{\sqrt{3}}(1, 1, 1)$, $u_2 = \frac{1}{\sqrt{2}}(1, 0, -1)$. Closest rank 1 matrix $\sigma_1 u_1 v_1^T$: all six entries equal to 1.
- **b2.** Rank 1: $A$ is the column (1, 2) times the row (2, 1), so $\sigma_1 = \sqrt{5}\sqrt{5} = 5$ and $\sigma_2 = 0$. $A^+ = \frac{v_1 u_1^T}{\sigma_1}$ is $\frac{1}{25}$ times the matrix with rows (2, 4), (1, 2). $x^+ = A^+ b = (\frac{6}{25}, \frac{3}{25})$.

**Explanation: one point for each**

- Every matrix factors as $A = U\Sigma V^T$ with orthonormal columns in $U$ and $V$ and non-negative singular values on the diagonal of $\Sigma$.
- The defining relation is $Av_i = \sigma_i u_i$: an orthonormal basis of inputs is sent to an orthogonal set of outputs.
- The $v_i$ are eigenvectors of $A^T A$ and the $u_i$ are eigenvectors of $AA^T$, with eigenvalues $\sigma_i^2$.
- The first $r$ vectors $v_i$ span the row space and the rest span the nullspace; the first $r$ vectors $u_i$ span the column space and the rest span the left nullspace.
- Keeping the largest $k$ singular values gives the closest matrix of rank $k$.
