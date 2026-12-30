# MTH-501: Reading and Problem Sets

Generated from [`literature/MTH-501.json`](../../literature/MTH-501.json). Course page: [`12_mathematics_foundation/README.md`](../../12_mathematics_foundation/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading supplies the probability that SOA Exam P tests and the linear algebra that a closed-book MIT 18.06 final tests, with discrete mathematics for the stretch paper. Every unit ends in problems of the kind those two exams set.

4 core source(s), 22 units, 150 of the course's 300 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Introduction to Probability](blitzstein_hwang.md) | Joseph K. Blitzstein and Jessica Hwang | book | Core | The primary probability text: it covers the whole Exam P syllabus from counting to the central limit theorem and derives each result before using it. |  |
| [Introduction to Linear Algebra](strang_ila.md) | Gilbert Strang | book | Core | The text the MIT 18.06 course and its past finals follow, so its chapters map one to one onto the closed-book exam paper. |  |
| [Mathematics for Computer Science](mcs.md) | Eric Lehman, F. Thomson Leighton and Albert R. Meyer | book | Core | The MIT 6.042J text: proof technique, number theory, graphs and recurrences, which the later theory courses assume and the stretch discrete mathematics paper tests. |  |
| [Exam P (Probability) syllabus and published sample questions](soa_exam_p.md) | Society of Actuaries | standard | Core | It defines what the outside exam tests and supplies the timed practice that the readiness check is built from. |  |
| MIT 18.06 Linear Algebra: lectures, problem sets and past exams | Gilbert Strang and the MIT Department of Mathematics | course | Reference | The public course whose past finals are the registered exam papers; its lectures and old exams are consulted alongside the Strang units, and no separate mastery is claimed. |  |

## Core sources, unit by unit

### Introduction to Probability

Joseph K. Blitzstein and Jessica Hwang. CRC Press, 2019, second edition. Free online: probabilitybook.net. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the readiness check.

[Assignment sheets](blitzstein_hwang.md) · [test forms](blitzstein_hwang.tests.md) · [answer key](blitzstein_hwang.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `MTH-501/blitzstein_hwang/u01` | [Counting and the naive definition of probability](blitzstein_hwang.md#u01) | Chapter 1 (Probability and counting): the naive definition, the multiplication rule, binomial coefficients, story proofs, the axioms and inclusion-exclusion | 7 | Q5, week 2 |
| `MTH-501/blitzstein_hwang/u02` | [Conditional probability, Bayes' rule and independence](blitzstein_hwang.md#u02) | Chapter 2 (Conditional probability): the definition, Bayes' rule, the law of total probability, independence and conditional independence | 7 | Q5, week 3 |
| `MTH-501/blitzstein_hwang/u03` | [Discrete random variables and the named discrete distributions](blitzstein_hwang.md#u03) | Chapter 3 (Random variables and their distributions) and Chapter 4 (Expectation) up to the Poisson distribution: Bernoulli, binomial, hypergeometric, geometric, negative binomial, Poisson, linearity of expectation and indicator variables | 7 | Q5, week 4 |
| `MTH-501/blitzstein_hwang/u04` | [Continuous random variables: densities, the uniform, normal and exponential](blitzstein_hwang.md#u04) | Chapter 5 (Continuous random variables): probability density functions, the uniform, universality of the uniform, the normal, the exponential and its memoryless property | 7 | Q5, week 5 |
| `MTH-501/blitzstein_hwang/u05` | [Moments, variance and moment generating functions](blitzstein_hwang.md#u05) | Chapter 4 (Expectation), the sections on variance and the law of the unconscious statistician, and Chapter 6 (Moments): summaries of a distribution, skewness, moment generating functions and sums of independent variables | 7 | Q5, week 7 |
| `MTH-501/blitzstein_hwang/u06` | [Transformations: change of variables and convolution](blitzstein_hwang.md#u06) | Chapter 8 (Transformations), the sections on change of variables and on convolutions | 7 | Q5, week 8 |
| `MTH-501/blitzstein_hwang/u07` | [Joint, marginal and conditional distributions](blitzstein_hwang.md#u07) | Chapter 7 (Joint distributions), the sections on joint, marginal and conditional distributions and on functions of two variables | 7 | Q5, week 9 |
| `MTH-501/blitzstein_hwang/u08` | [Covariance, correlation and conditional expectation](blitzstein_hwang.md#u08) | Chapter 7 (Joint distributions), the section on covariance and correlation, and Chapter 9 (Conditional expectation): Adam's law and Eve's law | 7 | Q5, week 10 |
| `MTH-501/blitzstein_hwang/u09` | [Order statistics, the law of large numbers and the central limit theorem](blitzstein_hwang.md#u09) | Chapter 8 (Transformations), the section on order statistics, and Chapter 10 (Inequalities and limit theorems) | 7 | Q5, week 11 |

### Introduction to Linear Algebra

Gilbert Strang. Wellesley-Cambridge Press, 2016, fifth edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper.

[Assignment sheets](strang_ila.md) · [test forms](strang_ila.tests.md) · [answer key](strang_ila.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `MTH-501/strang_ila/u01` | [Elimination, the factorisation A = LU and rank](strang_ila.md#u01) | Chapter 2 (Solving linear equations): the idea of elimination, elimination using matrices, rules for matrix operations, inverses, and the factorisation A = LU | 7 | Q6, week 1 |
| `MTH-501/strang_ila/u02` | [Vector spaces, the nullspace and the complete solution of Ax = b](strang_ila.md#u02) | Chapter 3 (Vector spaces and subspaces), the sections on spaces of vectors, the nullspace of A, and the complete solution to Ax = b | 7 | Q6, week 2 |
| `MTH-501/strang_ila/u03` | [Independence, basis, dimension and the four fundamental subspaces](strang_ila.md#u03) | Chapter 3 (Vector spaces and subspaces), the sections on independence, basis and dimension, and on the dimensions of the four subspaces | 7 | Q6, week 3 |
| `MTH-501/strang_ila/u04` | [Orthogonality, projections, least squares and Gram-Schmidt](strang_ila.md#u04) | Chapter 4 (Orthogonality): orthogonality of the four subspaces, projections, least squares approximations, orthonormal bases and Gram-Schmidt | 7 | Q6, week 4 |
| `MTH-501/strang_ila/u05` | [Determinants: properties, cofactors and Cramer's rule](strang_ila.md#u05) | Chapter 5 (Determinants): the properties of determinants, permutations and cofactors, Cramer's rule, inverses and volumes | 7 | Q6, week 5 |
| `MTH-501/strang_ila/u06` | [Eigenvalues, diagonalisation and symmetric positive definite matrices](strang_ila.md#u06) | Chapter 6 (Eigenvalues and eigenvectors): introduction to eigenvalues, diagonalising a matrix, symmetric matrices and positive definite matrices | 7 | Q6, week 6 |
| `MTH-501/strang_ila/u07` | [The singular value decomposition](strang_ila.md#u07) | Chapter 7 (The singular value decomposition): bases and matrices in the SVD, principal component analysis, and the geometry of the SVD including the pseudoinverse | 7 | Q6, week 7 |

### Mathematics for Computer Science

Eric Lehman, F. Thomson Leighton and Albert R. Meyer. MIT OpenCourseWare 6.042J text, revision of 2018. Free online: ocw.mit.edu, course 6.042J Mathematics for Computer Science, readings. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper.

[Assignment sheets](mcs.md) · [test forms](mcs.tests.md) · [answer key](mcs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `MTH-501/mcs/u01` | [Proof methods: contradiction, the well ordering principle and induction](mcs.md#u01) | Chapter 1 (What is a proof?), Chapter 2 (The well ordering principle) and Chapter 5 (Induction), including strong induction | 6 | Q6, week 7 |
| `MTH-501/mcs/u02` | [Number theory: greatest common divisors, modular arithmetic and RSA](mcs.md#u02) | Chapter 9 (Number theory): divisibility, the greatest common divisor and the extended Euclidean algorithm, modular arithmetic, multiplicative inverses, Euler's theorem and RSA | 7 | Q6, week 8 |
| `MTH-501/mcs/u03` | [Graphs: degrees, trees and counting arguments](mcs.md#u03) | Chapter 12 (Simple graphs): vertex degrees and the handshaking lemma, bipartite graphs, connectivity, trees and colouring; with the counting rules of Chapter 15 (Cardinality rules) as needed | 7 | Q6, week 9 |
| `MTH-501/mcs/u04` | [Sums, asymptotics and recurrences](mcs.md#u04) | Chapter 14 (Sums and asymptotics) and Chapter 22 (Recurrences): geometric sums, asymptotic notation, linear recurrences and divide-and-conquer recurrences | 6 | Q6, week 10 |

### Exam P (Probability) syllabus and published sample questions

Society of Actuaries. The syllabus and sample questions current on the Society of Actuaries Exam P page when the sitting is booked. Free online: soa.org, Exam P page. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the readiness check.

[Assignment sheets](soa_exam_p.md) · [test forms](soa_exam_p.tests.md) · [answer key](soa_exam_p.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `MTH-501/soa_exam_p/u01` | [Timed mixed practice: general probability and univariate random variables](soa_exam_p.md#u01) | Exam P syllabus, topics 1 (General Probability) and 2 (Univariate Random Variables), with the learning outcomes on deductibles, policy limits and mixed distributions | 6 | Q6, week 11 |
| `MTH-501/soa_exam_p/u02` | [Timed mixed practice: multivariate random variables and full-paper pacing](soa_exam_p.md#u02) | Exam P syllabus, topic 3 (Multivariate Random Variables): joint, marginal and conditional distributions, covariance, sums of independent variables and the normal approximation | 6 | Q6, week 11 |
