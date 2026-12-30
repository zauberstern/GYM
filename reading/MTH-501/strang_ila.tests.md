# Introduction to Linear Algebra: Test Forms

`MTH-501` · [assignment sheets](strang_ila.md) · [answer key](strang_ila.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Elimination, the factorisation A = LU and rank

`MTH-501/strang_ila/u01`

**Form A**

- **a1.** Let $A$ be the matrix with rows (2, 1, 3), (6, 4, 8) and (-4, 2, -8). Factor $A = LU$, then solve $Ax = b$ for $b = (7, 18, -22)$.
- **a2.** For each real number $c$ find the rank of the matrix with rows (1, 2, 3), (2, c, 6) and (1, 2, c).

**Form B**

- **b1.** Let $A$ be the matrix with rows (3, 1, 2), (6, 4, 5) and (-3, 5, 0). Factor $A = LU$, then solve $Ax = b$ for $b = (5, 11, -1)$.
- **b2.** For each real number $c$ find the rank of the matrix with rows (1, 2, 1), (2, c, 2) and (3, 6, c + 1).

**Explain (both forms).** Explain why elimination without row exchanges is the same as factoring $A = LU$, and what the factorisation is used for.

## u02: Vector spaces, the nullspace and the complete solution of Ax = b

`MTH-501/strang_ila/u02`

**Form A**

- **a1.** Let $A$ be the matrix with rows (1, 2, 1, 0), (2, 4, 3, 1) and (1, 2, 2, 1). Find its reduced row echelon form, its rank, and the complete solution of $Ax = b$ for $b = (1, 3, 2)$.
- **a2.** Let $A$ be the matrix with rows (1, 2, 3), (2, 4, 7) and (3, 6, 10). Find the condition on $b = (b_1, b_2, b_3)$ for $Ax = b$ to be solvable, and the complete solution when $b = (1, 3, 4)$.

**Form B**

- **b1.** Let $A$ be the matrix with rows (1, -1, 2, 1), (2, -2, 5, 4) and (1, -1, 3, 3). Find its reduced row echelon form, its rank, and the complete solution of $Ax = b$ for $b = (1, 3, 2)$.
- **b2.** Let $A$ be the matrix with rows (1, 3, 2), (2, 6, 5) and (1, 3, 3). Find the condition on $b = (b_1, b_2, b_3)$ for $Ax = b$ to be solvable, and the complete solution when $b = (2, 5, 3)$.

**Explain (both forms).** Explain why the complete solution of $Ax = b$ is one particular solution plus the whole nullspace.

## u03: Independence, basis, dimension and the four fundamental subspaces

`MTH-501/strang_ila/u03`

**Form A**

- **a1.** Let $A$ be the matrix with rows (1, 2, 1, 1), (2, 4, 3, 4) and (3, 6, 4, 5). Give the rank and a basis for each of the four fundamental subspaces.
- **a2.** A matrix has 6 rows and 9 columns and its nullspace has dimension 5. Find its rank, the dimension of its left nullspace, and the number of independent conditions that $b$ must satisfy for $Ax = b$ to be solvable.

**Form B**

- **b1.** Let $A$ be the matrix with rows (1, 1, 2, 0), (2, 3, 5, 1) and (1, 2, 3, 1). Give the rank and a basis for each of the four fundamental subspaces.
- **b2.** A matrix has 8 rows and 5 columns and its left nullspace has dimension 5. Find its rank and the dimension of its nullspace, and say how many free parameters the solution of $Ax = b$ has when a solution exists.

**Explain (both forms).** Explain the fundamental theorem of linear algebra as it concerns the dimensions and the orthogonality of the four subspaces.

## u04: Orthogonality, projections, least squares and Gram-Schmidt

`MTH-501/strang_ila/u04`

**Form A**

- **a1.** Fit the line $b = C + Dt$ by least squares to the points $(t, b) = (-1, 0), (0, 1), (1, 3), (2, 3)$. Give the normal equations, $C$, $D$ and the squared length of the error.
- **a2.** Apply Gram-Schmidt to $a = (1, -1, 0)$, $b = (2, 0, 1)$, $c = (1, 1, 3)$ in that order. Give the three orthogonal vectors before normalising and the orthonormal vectors $q_1, q_2, q_3$.

**Form B**

- **b1.** Fit the line $b = C + Dt$ by least squares to the points $(t, b) = (-2, 4), (-1, 2), (0, 1), (1, -1)$. Give the normal equations, $C$, $D$ and the squared length of the error.
- **b2.** Apply Gram-Schmidt to $a = (1, 0, 1)$, $b = (2, 1, 0)$, $c = (0, 1, 3)$ in that order. Give the three orthogonal vectors before normalising and the orthonormal vectors $q_1, q_2, q_3$.

**Explain (both forms).** Explain why the least squares solution satisfies the normal equations, in terms of the column space of $A$.

## u05: Determinants: properties, cofactors and Cramer's rule

`MTH-501/strang_ila/u05`

**Form A**

- **a1.** Find the determinant of the matrix with rows (1, 1, 2, 0), (2, 3, 4, 1), (0, 2, 1, 3) and (1, 0, 3, 2), and state the pivots.
- **a2.** Let $A$ be the matrix with rows (2, 1, 1), (1, 3, 2), (1, 0, 1) and let $b = (5, 10, 3)$. Use Cramer's rule to find $x_2$ in $Ax = b$.

**Form B**

- **b1.** Find the determinant of the matrix with rows (1, 0, 2, 1), (2, 1, 5, 0), (1, 1, 4, 2) and (0, 2, 1, 3), and state the pivots.
- **b2.** Let $A$ be the matrix with rows (3, 1, 0), (1, 2, 1), (2, 0, 1) and let $b = (5, 6, 4)$. Use Cramer's rule to find $x_2$ in $Ax = b$.

**Explain (both forms).** Explain why the determinant of a square matrix is the product of its pivots, up to sign, and why it is zero exactly when the matrix is singular.

## u06: Eigenvalues, diagonalisation and symmetric positive definite matrices

`MTH-501/strang_ila/u06`

**Form A**

- **a1.** Let $A$ be the matrix with rows (1, 4) and (2, 3). Find its eigenvalues and eigenvectors and use them to compute $A^6 u$ for $u = (1, 0)$ exactly.
- **a2.** For which values of $c$ is the symmetric matrix with rows (2, -1, 0), (-1, 2, -1) and (0, -1, c) positive definite? Give its three pivots when $c = 1$.

**Form B**

- **b1.** Let $A$ be the matrix with rows (2, 3) and (4, 1). Find its eigenvalues and eigenvectors and use them to compute $A^5 u$ for $u = (1, 0)$ exactly.
- **b2.** For which values of $c$ is the symmetric matrix with rows (3, -1, 0), (-1, 2, -1) and (0, -1, c) positive definite? Give its three pivots when $c = 1$.

**Explain (both forms).** Explain when a square matrix can be diagonalised and why diagonalisation makes powers of the matrix easy.

## u07: The singular value decomposition

`MTH-501/strang_ila/u07`

**Form A**

- **a1.** Let $A$ be the 3 by 2 matrix with rows (1, 0), (1, 1) and (0, 1). Find its singular values, the vectors $v_1, v_2, u_1, u_2$, and the closest matrix of rank 1.
- **a2.** Let $A$ be the matrix with rows (1, 2) and (3, 6). Find its singular values, its pseudoinverse $A^+$, and the shortest least squares solution of $Ax = b$ for $b = (1, 1)$.

**Form B**

- **b1.** Let $A$ be the 3 by 2 matrix with rows (2, 0), (1, 1) and (0, 2). Find its singular values, the vectors $v_1, v_2, u_1, u_2$, and the closest matrix of rank 1.
- **b2.** Let $A$ be the matrix with rows (2, 1) and (4, 2). Find its singular values, its pseudoinverse $A^+$, and the shortest least squares solution of $Ax = b$ for $b = (1, 1)$.

**Explain (both forms).** Explain what the singular value decomposition says about any matrix $A$ and how it connects to the four fundamental subspaces.
