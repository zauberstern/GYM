# Introduction to Linear Algebra: Assignment Sheets

`MTH-501` · Gilbert Strang · Wellesley-Cambridge Press, 2016, fifth edition · [course reading page](README.md) · [test forms](strang_ila.tests.md) · [answer key](strang_ila.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Elimination, the factorisation A = LU and rank

`MTH-501/strang_ila/u01` · read: Chapter 2 (Solving linear equations): the idea of elimination, elimination using matrices, rules for matrix operations, inverses, and the factorisation A = LU · 7 hours

The edition's own exercises: Problem sets for the sections on elimination, on inverses and on A = LU

**Before reading, attempt these two questions.**

1. During elimination a zero appears in a pivot position, with a non-zero entry somewhere below it in the same column. What do you do, and what does it mean if every entry below is zero as well?
2. Elimination on a 3 by 3 system produces the row $0 = 0$. What are the possibilities for the number of solutions of the original system, and what if the row had been $0 = 5$?

**Worked example.** Let $A$ be the matrix with rows (1, 2, 1), (2, 5, 4) and (3, 8, 10) and let $b = (4, 11, 21)$. Factor $A = LU$ and solve $Ax = b$.

1. Subtract 2 times row 1 from row 2 and 3 times row 1 from row 3: the rows become (1, 2, 1), (0, 1, 2), (0, 2, 7). The multipliers are $l_{21} = 2$ and $l_{31} = 3$.
2. Subtract 2 times row 2 from row 3: the last row becomes (0, 0, 3). The multiplier is $l_{32} = 2$.
3. $U$ has rows (1, 2, 1), (0, 1, 2), (0, 0, 3) and $L$ has rows (1, 0, 0), (2, 1, 0), (3, 2, 1).
4. Forward substitution $Lc = b$: $c_1 = 4$, $c_2 = 11 - 8 = 3$, $c_3 = 21 - 12 - 6 = 3$.
5. Back substitution $Ux = c$: $x_3 = 1$, $x_2 = 3 - 2 = 1$, $x_1 = 4 - 2 - 1 = 1$.

Answer: $L$ has rows (1, 0, 0), (2, 1, 0), (3, 2, 1); $U$ has rows (1, 2, 1), (0, 1, 2), (0, 0, 3); $x = (1, 1, 1)$.

**Now you, with some steps given.** Let $A$ be the matrix with rows (2, 1, 0), (4, 5, 3) and (6, 9, 10) and let $b = (3, 12, 25)$. Find the three pivots, the three multipliers, and the solution of $Ax = b$.

1. The first step uses multipliers $l_{21} = 2$ and $l_{31} = 3$ and leaves rows (2, 1, 0), (0, 3, 3), (0, 6, 10).

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why elimination without row exchanges is the same as factoring $A = LU$, and what the factorisation is used for.

Sit it: `make sit UNIT=MTH-501/strang_ila/u01`

<a id="u02"></a>

## u02: Vector spaces, the nullspace and the complete solution of Ax = b

`MTH-501/strang_ila/u02` · read: Chapter 3 (Vector spaces and subspaces), the sections on spaces of vectors, the nullspace of A, and the complete solution to Ax = b · 7 hours

The edition's own exercises: Problem sets for the sections on the nullspace and on the complete solution

**Before reading, attempt these two questions.**

1. $A$ is a 3 by 5 matrix of rank 3. What is the dimension of its nullspace, and is $Ax = b$ solvable for every $b$?
2. After reducing $A$ to its reduced row echelon form $R$, how do you write down one special solution of $Ax = 0$ for each free column?

**Worked example.** Let $A$ be the matrix with rows (1, 3, 1, 2), (2, 6, 4, 8) and (0, 0, 2, 4). Find the reduced row echelon form, the rank, the special solutions, and the complete solution of $Ax = b$ for $b = (1, 4, 2)$.

1. Subtract 2 times row 1 from row 2: (0, 0, 2, 4). Row 3 is now equal to row 2, so it becomes a zero row.
2. Divide row 2 by 2 to get (0, 0, 1, 2) and subtract it from row 1: $R$ has rows (1, 3, 0, 0), (0, 0, 1, 2), (0, 0, 0, 0). The rank is 2 with pivots in columns 1 and 3.
3. Free columns 2 and 4 give the special solutions (-3, 1, 0, 0) and (0, 0, -2, 1).
4. The same steps on $b$ give (0, 1, 0), so the system is consistent. With the free variables set to zero the particular solution is (0, 0, 1, 0).

Answer: Rank 2; $x = (0, 0, 1, 0) + s(-3, 1, 0, 0) + t(0, 0, -2, 1)$ for any numbers $s$ and $t$.

**Now you, with some steps given.** Let $A$ be the matrix with rows (1, 2, 0, 3), (2, 4, 1, 8) and (3, 6, 1, 11). Find the special solutions and the complete solution of $Ax = b$ for $b = (2, 5, 7)$.

1. The reduced row echelon form has rows (1, 2, 0, 3), (0, 0, 1, 2), (0, 0, 0, 0), with pivots in columns 1 and 3.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the complete solution of $Ax = b$ is one particular solution plus the whole nullspace.

Sit it: `make sit UNIT=MTH-501/strang_ila/u02`

<a id="u03"></a>

## u03: Independence, basis, dimension and the four fundamental subspaces

`MTH-501/strang_ila/u03` · read: Chapter 3 (Vector spaces and subspaces), the sections on independence, basis and dimension, and on the dimensions of the four subspaces · 7 hours

The edition's own exercises: Problem sets for the sections on independence, basis and dimension and on the four subspaces

**Before reading, attempt these two questions.**

1. $A$ is an $m$ by $n$ matrix of rank $r$. Give the dimensions of its column space, row space, nullspace and left nullspace.
2. Which of the four subspaces are changed by row operations on $A$, and which are not?

**Worked example.** Let $A$ be the matrix with rows (1, 0, 2, 1), (0, 1, 1, -1) and (1, 1, 3, 0). Find a basis for each of the four fundamental subspaces.

1. Row 3 minus row 1 minus row 2 is zero, so the reduced form has rows (1, 0, 2, 1), (0, 1, 1, -1), (0, 0, 0, 0). The rank is 2 with pivots in columns 1 and 2.
2. Row space: the two non-zero rows (1, 0, 2, 1) and (0, 1, 1, -1).
3. Column space: the pivot columns of the original $A$, which are (1, 0, 1) and (0, 1, 1).
4. Nullspace: the special solutions for free columns 3 and 4, (-2, -1, 1, 0) and (-1, 1, 0, 1).
5. Left nullspace: the combination of rows that gave zero, (1, 1, -1). Its dimension is $3 - 2 = 1$.

Answer: Row space: (1, 0, 2, 1), (0, 1, 1, -1). Column space: (1, 0, 1), (0, 1, 1). Nullspace: (-2, -1, 1, 0), (-1, 1, 0, 1). Left nullspace: (1, 1, -1).

**Now you, with some steps given.** Let $A$ be the 3 by 2 matrix with rows (1, 2), (2, 4) and (3, 7). Find the rank, the dimensions of the four subspaces, and a basis for the left nullspace.

1. The two columns (1, 2, 3) and (2, 4, 7) are not multiples of each other, so the rank is 2 and the nullspace contains only the zero vector.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the fundamental theorem of linear algebra as it concerns the dimensions and the orthogonality of the four subspaces.

Sit it: `make sit UNIT=MTH-501/strang_ila/u03`

<a id="u04"></a>

## u04: Orthogonality, projections, least squares and Gram-Schmidt

`MTH-501/strang_ila/u04` · read: Chapter 4 (Orthogonality): orthogonality of the four subspaces, projections, least squares approximations, orthonormal bases and Gram-Schmidt · 7 hours

The edition's own exercises: Problem sets for the sections on projections, least squares and Gram-Schmidt

**Before reading, attempt these two questions.**

1. What is the projection of $b$ onto the line through a non-zero vector $a$, and what is true of the error $e = b - p$?
2. $Ax = b$ has no solution. Which equation does the least squares solution $\hat{x}$ satisfy, and when is it unique?

**Worked example.** Fit the line $b = C + Dt$ by least squares to the four points $(t, b) = (0, 1), (1, 3), (2, 4), (3, 4)$. Give $C$, $D$, the error vector and its squared length.

1. $A$ has columns (1, 1, 1, 1) and (0, 1, 2, 3), and $b = (1, 3, 4, 4)$.
2. $A^T A$ has rows (4, 6) and (6, 14), and $A^T b = (12, 23)$.
3. Solve $4C + 6D = 12$ and $6C + 14D = 23$: the determinant is 20, $C = \frac{168 - 138}{20} = \frac{3}{2}$ and $D = \frac{92 - 72}{20} = 1$.
4. The fitted values are $(1.5, 2.5, 3.5, 4.5)$, so $e = b - p = (-\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{1}{2})$ and $\|e\|^2 = 1$.
5. Check: $e$ is orthogonal to both columns of $A$.

Answer: $C = \frac{3}{2}$, $D = 1$, $e = (-\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{1}{2})$, $\|e\|^2 = 1$.

**Now you, with some steps given.** Project $b = (3, 0, 3)$ onto the line through $a = (1, 2, 2)$. Give the projection $p$, the error $e$ and the projection matrix $P$.

1. $a^T b = 9$ and $a^T a = 9$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the least squares solution satisfies the normal equations, in terms of the column space of $A$.

Sit it: `make sit UNIT=MTH-501/strang_ila/u04`

<a id="u05"></a>

## u05: Determinants: properties, cofactors and Cramer's rule

`MTH-501/strang_ila/u05` · read: Chapter 5 (Determinants): the properties of determinants, permutations and cofactors, Cramer's rule, inverses and volumes · 7 hours

The edition's own exercises: Problem sets for the three sections of the chapter

**Before reading, attempt these two questions.**

1. $A$ is 3 by 3 with $\det A = 5$. Find $\det(2A)$, $\det(A^{-1})$ and $\det(A^T A)$.
2. How does each of the three row operations (exchange two rows, multiply a row by $t$, subtract a multiple of one row from another) change the determinant?

**Worked example.** Find the determinant of the matrix with rows (1, 2, 0, 1), (2, 5, 1, 0), (0, 1, 3, 2) and (1, 0, 2, 4) by elimination.

1. Subtract 2 times row 1 from row 2 and row 1 from row 4: rows (1, 2, 0, 1), (0, 1, 1, -2), (0, 1, 3, 2), (0, -2, 2, 3).
2. Subtract row 2 from row 3 and add 2 times row 2 to row 4: rows 3 and 4 become (0, 0, 2, 4) and (0, 0, 4, -1).
3. Subtract 2 times row 3 from row 4: (0, 0, 0, -9).
4. No rows were exchanged, so the determinant is the product of the pivots $1 \cdot 1 \cdot 2 \cdot (-9)$.

Answer: $-18$

**Now you, with some steps given.** For which values of $c$ is the matrix with rows (c, 2, 0), (2, c, 0) and (1, 1, c - 1) singular?

1. Expanding along the third column leaves only one term: $(c - 1)$ times the determinant of the 2 by 2 matrix with rows (c, 2) and (2, c).

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the determinant of a square matrix is the product of its pivots, up to sign, and why it is zero exactly when the matrix is singular.

Sit it: `make sit UNIT=MTH-501/strang_ila/u05`

<a id="u06"></a>

## u06: Eigenvalues, diagonalisation and symmetric positive definite matrices

`MTH-501/strang_ila/u06` · read: Chapter 6 (Eigenvalues and eigenvectors): introduction to eigenvalues, diagonalising a matrix, symmetric matrices and positive definite matrices · 7 hours

The edition's own exercises: Problem sets for the sections on eigenvalues, diagonalisation, symmetric matrices and positive definite matrices

**Before reading, attempt these two questions.**

1. A 2 by 2 matrix has trace 7 and determinant 10. What are its eigenvalues?
2. Give a 2 by 2 matrix that cannot be diagonalised and say what it lacks.

**Worked example.** Let $A$ be the matrix with rows (4, 1) and (2, 3). Find its eigenvalues and eigenvectors, write $A = X\Lambda X^{-1}$, and compute $A^4$.

1. Trace 7 and determinant 10 give $\lambda^2 - 7\lambda + 10 = 0$, so $\lambda = 5$ and $\lambda = 2$.
2. $A - 5I$ has rows (-1, 1), (2, -2): eigenvector (1, 1). $A - 2I$ has rows (2, 1), (2, 1): eigenvector (1, -2).
3. $X$ has columns (1, 1) and (1, -2); $X^{-1}$ has rows $(\frac{2}{3}, \frac{1}{3})$ and $(\frac{1}{3}, -\frac{1}{3})$.
4. $A^4 = X\Lambda^4 X^{-1}$ with $\Lambda^4$ having diagonal entries 625 and 16.
5. Multiply out: first row $\left(\frac{1250 + 16}{3}, \frac{625 - 16}{3}\right)$, second row $\left(\frac{1250 - 32}{3}, \frac{625 + 32}{3}\right)$.

Answer: Eigenvalues 5 and 2 with eigenvectors (1, 1) and (1, -2); $A^4$ has rows (422, 203) and (406, 219).

**Now you, with some steps given.** Let $A$ be the Markov matrix with rows (0.8, 0.3) and (0.2, 0.7). Find its eigenvalues, its steady state, and $A^k u_0$ for $u_0 = (1, 0)$.

1. The columns add to 1, so one eigenvalue is 1; the trace 1.5 gives the other as 0.5.
2. The eigenvector for 0.5 is (1, -1).

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when a square matrix can be diagonalised and why diagonalisation makes powers of the matrix easy.

Sit it: `make sit UNIT=MTH-501/strang_ila/u06`

<a id="u07"></a>

## u07: The singular value decomposition

`MTH-501/strang_ila/u07` · read: Chapter 7 (The singular value decomposition): bases and matrices in the SVD, principal component analysis, and the geometry of the SVD including the pseudoinverse · 7 hours

The edition's own exercises: Problem sets for the sections on the bases and matrices in the SVD and on its geometry

**Before reading, attempt these two questions.**

1. How are the singular values of $A$ related to the eigenvalues of $A^T A$, and how many of them are non-zero?
2. $A$ is symmetric with eigenvalues 3 and $-5$. What are its singular values?

**Worked example.** Find the singular value decomposition of the matrix $A$ with rows (4, 0) and (3, -5): the singular values and the unit vectors $v_1, v_2, u_1, u_2$.

1. $A^T A$ has rows (25, -15) and (-15, 25). Its eigenvalues are 40 and 10, so $\sigma_1 = 2\sqrt{10}$ and $\sigma_2 = \sqrt{10}$.
2. The eigenvectors are $v_1 = \frac{1}{\sqrt{2}}(1, -1)$ for 40 and $v_2 = \frac{1}{\sqrt{2}}(1, 1)$ for 10.
3. $u_1 = \frac{Av_1}{\sigma_1} = \frac{(4, 8)}{\sqrt{2} \cdot 2\sqrt{10}} = \frac{1}{\sqrt{5}}(1, 2)$.
4. $u_2 = \frac{Av_2}{\sigma_2} = \frac{(4, -2)}{\sqrt{2} \cdot \sqrt{10}} = \frac{1}{\sqrt{5}}(2, -1)$.
5. Check: $\sigma_1\sigma_2 = 20 = |\det A|$, and $u_1$ is perpendicular to $u_2$.

Answer: $\sigma_1 = 2\sqrt{10}$, $\sigma_2 = \sqrt{10}$; $v_1 = \frac{1}{\sqrt{2}}(1, -1)$, $v_2 = \frac{1}{\sqrt{2}}(1, 1)$; $u_1 = \frac{1}{\sqrt{5}}(1, 2)$, $u_2 = \frac{1}{\sqrt{5}}(2, -1)$. Reversing the sign of a pair $u_i, v_i$ together is also correct.

**Now you, with some steps given.** Find the non-zero singular values of the matrix $A$ with rows (1, 2, 2) and (2, 4, 4), with the matching unit vectors $u_1$ and $v_1$.

1. Row 2 is twice row 1, so the rank is 1 and $A$ is the column (1, 2) times the row (1, 2, 2).

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what the singular value decomposition says about any matrix $A$ and how it connects to the four fundamental subspaces.

Sit it: `make sit UNIT=MTH-501/strang_ila/u07`
