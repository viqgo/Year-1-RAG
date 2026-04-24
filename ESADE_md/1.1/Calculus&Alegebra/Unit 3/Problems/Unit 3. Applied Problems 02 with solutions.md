# Unit 3. Applied Problems 02 with solutions

```markdown
# Calculus and Algebra

## UNIT 3: LINEAR ALGEBRA

### APPLIED PROBLEMS 02 WITH SOLUTIONS

#### DIAGONALIZATION

1. **Consider the matrix \( A = \begin{pmatrix} a & 1 \\ 0 & 2 \end{pmatrix} \):**
   a) Calculate the eigenvalues of \( A \) in terms of \( a \).
   
   b) For each eigenvalue, find a corresponding eigenvector.

   c) For what values of the parameter \( a \) will matrix \( A \) be diagonalizable?

2. **A company sells two distinct products. The revenue of each product, given by \( Y = \begin{pmatrix} y_1 \\ y_2 \end{pmatrix} \), is calculated in terms of the investment, \( X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \), using the expression \( Y = AX \), where**
   \[
   A = \begin{pmatrix} 3 & -2 \\ 0 & 1 \end{pmatrix}
   \]
   
   a) What can be said about the revenue if the investment is the same for the two products? What can be said about the profit?

   b) Prove that the eigenvalues of \( A \) are 1 and 3; find the corresponding eigenvectors.

   c) How should the company distribute the investment to achieve a revenue that is three times the investment made on each product?

3. **Find a matrix of order 3 with eigenvalues \(\lambda_1 = -1\), \(\lambda_2 = 1\), and \(\lambda_3 = 2\), with associated eigenvectors** 
   \[
   V_1 = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}, \quad V_2 = \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \quad V_3 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}
   \]

4. **Without performing any operation, give the dimension of the following square matrices, and justify if they are diagonalizable or not:**

   a) Matrix \( A \) such that \( p_A(\lambda) = (\lambda-3)(\lambda-1)(\lambda-2)(\lambda+1) \).

   b) Matrix \( B \) such that \( p_B(\lambda) = (\lambda-1)(\lambda^2+4) \).
   
   c) Matrix \( C \) such that \( c_{i,i} = i, \forall i \in \{1, .., 5\} \) and \( c_{i,j} = 0, i \neq j, \forall i,j \in \{1, .., 5\} \).

5. **Let \( A \) and \( B \) be 2 square matrices of the same order; knowing that \( U \) is an eigenvector of matrix \( A \) with eigenvalue \( \alpha \), and that the same vector \( U \) is an eigenvector of matrix \( A+B \) with eigenvalue \( \beta \), prove that \( U \) is also an eigenvector of matrix \( B \) and find its corresponding eigenvalue.**
```

---

```markdown
## Calculus and Algebra Study Notes

### Eigenvectors and Eigenvalues

**Problem 6: Matrix \( A \) and Vector \( V_1 \)**

Consider the matrix:
\[ A = \begin{pmatrix} 1 & 2 \\ a & -3 \end{pmatrix} \]
and the vector:
\[ V_1 = \begin{pmatrix} -2 \\ 3 \end{pmatrix} \]

#### Part (a)
- **Objective**: Find values of \( a \) such that \( V_1 \) is an eigenvector of \( A \) and the corresponding eigenvalue.
- **Process**:
  1. Set \( AV_1 = \lambda V_1 \).
  2. Solve for \( a \) and \( \lambda \).

#### Part (b)
- **Objective**: For the \( a \) obtained in part (a), find a matrix \( M \) such that \( M^{-1}AM \) is diagonal.
- **Approach**:
  1. Use the eigenvectors and eigenvectors relationship to construct \( M \).
  2. Diagonalize using similarity transformation.

#### Part (c)
- **Objective**: Calculate the matrix product \( M^{-1}AM \).
- **Method**:
  1. Use the matrix \( M \) from part (b).
  2. Perform matrix multiplication to achieve the diagonal form.

### Matrix Properties

**Problem 7: Matrix \( M \)**

Given:
\[ M = \begin{pmatrix} 2 & 3 \\ 4 & 0 \end{pmatrix} \]

#### Part (a)
- **Objective**: Calculate \( M^{-1} \).
- **Formula**: Use the formula for the inverse of a 2x2 matrix:
  \[
  M^{-1} = \frac{1}{\text{det}(M)} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}
  \]
  where \( M = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \).

#### Part (b)
- **Objective**: Show that vectors \( v_1 \) and \( v_2 \) are eigenvectors of matrix \( C \) with eigenvalues 1 and 0, respectively.
- **Given Vectors**:
  \[ v_1 = \begin{pmatrix} 1 \\ 2 \end{pmatrix}, \quad v_2 = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \]
- **Approach**:
  1. Calculate \( Cv_1 \) and \( Cv_2 \) and compare with expected eigenvalue results.

#### Part (c)
- **Objective**: Use the relationship \( C = M\Lambda M^{-1} \) to find \( C \).
- **Steps**:
  1. Identify \( \Lambda \) with diagonal elements as eigenvalues found in part (b).
  2. Compute \( C \) through the similarity transformation.

### Conclusion

These problems illustrate how to determine eigenvectors and eigenvalues of matrices, calculate inverses, and diagonalize matrices. Techniques include solving characteristic equations, using properties of transformations, and employing the fundamentals of linear algebra for matrix manipulation.
```

---

```markdown
# Calculus and Algebra

## Diagonalization

### Problem Answers

1. **Matrix and Eigenvalues**

   Given matrix:
   \[
   A = \begin{pmatrix} a & 1 \\ 0 & 2 \end{pmatrix}
   \]

   - **Characteristic Polynomial**:
     \[
     A - \lambda I = \begin{pmatrix} a-\lambda & 1 \\ 0 & 2-\lambda \end{pmatrix}
     \]
     \[
     P_A(\lambda) = |A - \lambda I| = (a-\lambda)(2-\lambda)
     \]

   - **Eigenvalues**:
     \[
     (a-\lambda)(2-\lambda) = 0 \Longrightarrow \lambda = a \quad \text{or} \quad \lambda = 2
     \]

   - **Eigenvectors**:
     - For \(\lambda = a\):
       - Matrix:
         \[
         A - \lambda I = \begin{pmatrix} 0 & 1 \\ 0 & 2-a \end{pmatrix}
         \]
       - Corresponding Eigenvector:
         \[
         \begin{pmatrix} 0 & 1 \\ 0 & 2-a \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
         \]
       - Solution implies \(x_2 = 0\). An eigenvector is \(\begin{pmatrix} 1 \\ 0 \end{pmatrix}\).

     - For \(\lambda = 2\):
       - Matrix:
         \[
         A - \lambda I = \begin{pmatrix} a-2 & 1 \\ 0 & 0 \end{pmatrix}
         \]
       - Corresponding Eigenvector:
         \[
         \begin{pmatrix} a-2 & 1 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
         \]
       - Solution implies \(x_2 = (2-a)x_1\). An eigenvector is \(\begin{pmatrix} 1 \\ 2-a \end{pmatrix}\).

   - **Diagonalizability**:
     - For \(a \neq 2\), there are 2 different real eigenvalues; hence, \(A\) is diagonalizable.
     - If \(a = 2\), the corresponding eigenvectors are linearly dependent, so matrix \(A\) will not diagonalize.

2. **Investment and Revenue Problem**

   - **Matrix Operation**:
     - Investment Vector:
       \[
       X = \begin{pmatrix} x \\ x \end{pmatrix}
       \]
     - Revenue Matrix:
       \[
       \begin{pmatrix} 3 & -2 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} x \\ x \end{pmatrix} = \begin{pmatrix} x \\ x \end{pmatrix}
       \]

   - **Eigenvectors and Eigenvalues**:
     - Vector \(\begin{pmatrix} a \\ a \end{pmatrix}\) is an eigenvector of matrix \(A\) with eigenvalue \(\lambda = 1\).

   - **Proof of Another Eigenvalue**:
     - Eigenvalue \(\lambda = 3\) is shown by:
       \[
       |A - 3I_2| = \begin{vmatrix} 0 & -2 \\ 0 & -2 \end{vmatrix} = 0
       \]
     - Corresponding eigenvectors \((x, y)\):
       \[
       \begin{pmatrix} 3 & -2 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = 3 \begin{pmatrix} x \\ y \end{pmatrix}
       \]
     - Leads to \(y = 0\); hence, eigenvectors are \(\begin{pmatrix} x \\ 0 \end{pmatrix}\).

   - **Investment Advice**:
     - To achieve revenue equal to 3 times the investment made, invest all money in the first product.
```

---

```markdown
### Provided Eigenvalues and Eigenvectors

**Diagonalization of a Matrix:**

Given a matrix \( A \), if you know its eigenvalues and corresponding eigenvectors, it can be diagonalized using:

\[ A = PDP^{-1} \]

Where:

- \( P = \begin{pmatrix} 1 & 1 \\ 0 & 0 \\ 0 & 2 \end{pmatrix} \)
- \( D = \begin{pmatrix} -1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix} \)

Calculation in WolframAlpha:

Input used:

\[ \left\{ \{1,1,1\}, \{1,0,0\}, 0,1,0\}, \{1,1,0,0,0,2\} \right\}^{T} \left( \{1,1,1\}, \{1,0,0\}, \{0,-1,0\} \right)^{-1} \]

Result:

\[ \begin{pmatrix} 2 & -3 \\ 0 & -1 \\ 0 & 1 \end{pmatrix} \]

**Conclusion:**

Matrix \( A \) is:

\[ \begin{pmatrix} 2 & -3 \\ 0 & -1 \\ 0 & 1 \end{pmatrix} \)

---

### Matrix Diagonalizability

4. **Examples:**

a) **Matrix \( A \):**

- Order: 4
- Diagonalizable: Yes, four different eigenvalues \( \{3, 1, 2, -1\} \).

b) **Matrix \( B \):**

- Order: 3
- Not Diagonalizable: No real eigenvalue \( \lambda \) exists such that \( \lambda^2 + 4 = 0 \).

c) **Matrix \( C \):**

- Order: 5
- Diagonalizable: Already a diagonal matrix:

\[ C = \begin{pmatrix} 1 & 0 & 0 & 0 & 0 \\ 2 & 0 & 0 & 0 & 0 \\ 0 & 4 & 0 & 0 & 0 \\ 0 & 0 & 4 & 0 & 0 \\ 0 & 0 & 0 & 5 & 0 \\ 0 & 0 & 0 & 0 & 5 \end{pmatrix} \]

---

### Eigenvectors and Eigenvalues

5. **Proof for Eigenvalue of Matrix \( B \):**

To prove \( BU = \lambda U \):

- Use the equality \( B = A + B - A \).

Computation:

\[ BU = ((A + B) - A)U = (A + B)U - AU \]

- Given \( AU = \alpha U \) and \( (A+B)U = \beta U \):

\[ BU = \beta U - \alpha U = (\beta - \alpha)U \]

**Conclusion:**

- \( U \) is an eigenvector of matrix \( B \).
- Corresponding eigenvalue: \( \beta - \alpha \).
```

---

```markdown
# Calculus and Algebra

## Key Concepts and Definitions

### Eigenvectors and Eigenvalues

- **Definition:** An eigenvector of a matrix \( A \) is a non-zero vector \( V \) such that \( AV = \lambda V \), where \( \lambda \) is a scalar, known as the eigenvalue.

### Characteristic Polynomial

- **Characteristic Polynomial:** Polynomial \( P_A(\lambda) = \det(A - \lambda I) \), whose roots are the eigenvalues of matrix \( A \).

## Core Explanations and Examples

### Problem 6

#### a) Determine Eigenvalue and Eigenvector

For \( V_1 \) to be an eigenvector of \( A \) with eigenvalue \( \lambda \):

\[
(A - \lambda I) V_1 = 0
\]

Given:

\[
A = \begin{pmatrix} 1 & 2-\lambda & a \\ -3 & 2 & 1-\lambda \end{pmatrix}, \quad V_1 = \begin{pmatrix} -2 \\ 3 \end{pmatrix}
\]

Plugging in, we get:

\[
\begin{pmatrix} 1 & 2-\lambda \\ -3 & 1-\lambda \end{pmatrix} \begin{pmatrix} -2 \\ 3 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
\]

Which simplifies to:

\[
\begin{cases} 
-1 + 2\lambda + 3a = 0 \\
6 - 3\lambda = 0 
\end{cases}
\]

Solving gives: \( \lambda = 2 \) and \( a = -1 \).

#### b) Eigenvectors of Matrix \( A \)

For \( a = -1 \), \( A \) matrix becomes:

\[
A = \begin{pmatrix} 1 & 2 \\ -3 & 1 \end{pmatrix}
\]

The characteristic polynomial:

\[
P_A(\lambda) = (1- \lambda)(1- \lambda) - 3 \times 2 = \lambda^2 - \frac{3}{2}\lambda - 1 
\]

Solves to eigenvalues \( \lambda = 2 \) or \( \lambda = -\frac{1}{2} \).

Find eigenvector \( V_2 \) for eigenvalue \(-\frac{1}{2}\):

\[
\left( A + \frac{1}{2} I_2 \right) V_2 = 0 
\]

Which results to:

\[
\begin{pmatrix} 1 & -1.5 \\ -3 & 1.5 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
\]

Leading to system:

\[
\begin{cases}
x - \frac{y}{3} = 0 \\
-\frac{3x}{2} + \frac{3y}{2} = 0 
\end{cases}
\]

Solving gives \( x = y \), so \( V_2 = \begin{pmatrix} 1 \\ 1 \end{pmatrix} \).

A possible matrix \( M \):

\[
M = \begin{pmatrix} -2 & 1 \\ 3 & 1 \end{pmatrix}
\]

#### c) Matrix Transformation

We know:

\[
M^{-1}AM = \begin{pmatrix} 2 & 0 \\ 0 & -\frac{1}{2} \end{pmatrix}
\]

- The first column of \( M \) is an eigenvector of \( A \) with eigenvalue 2.
- The second column of \( M \) is an eigenvector of \( A \) with eigenvalue \(-0.5\).

### Problem 7

#### a) Inverse Matrix Calculation

Given \( \det(M) = -12 \), then:

\[
M^{-1} = -\frac{1}{12} \begin{pmatrix} 0 & -3 \\ -4 & 2 \end{pmatrix} = \begin{pmatrix} 0 & \frac{1}{4} \\ \frac{1}{3} & -\frac{1}{6} \end{pmatrix}
\]

#### b) Column Vector Eigenvectors

- First column vector of \( M = \begin{pmatrix} 2 \\ 4 \end{pmatrix} = 2 \cdot \begin{pmatrix} 1 \\ 2 \end{pmatrix} \), is an eigenvector of \( C \) with eigenvalue 1.
- Second column vector of \( M = \begin{pmatrix} 3 \\ 0 \end{pmatrix} = 3 \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix} \), is an eigenvector of \( C \) with eigenvalue 0.

#### c) Matrix \( C \) Calculation

\[
C = \begin{pmatrix} 2 & 3 \\ 4 & 0 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0 \\ \frac{1}{4} \\ \frac{1}{3} & -\frac{1}{6} \end{pmatrix} = \begin{pmatrix} 0 & \frac{1}{2} \\ 0 & 1 \end{pmatrix}
\]
```
