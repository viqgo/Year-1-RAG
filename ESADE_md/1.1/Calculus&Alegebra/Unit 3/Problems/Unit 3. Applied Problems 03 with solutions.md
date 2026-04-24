# Unit 3. Applied Problems 03 with solutions

```markdown
# UNIT 3. LINEAR ALGEBRA

## APPLIED PROBLEMS 03 WITH SOLUTIONS

### DOT PRODUCTS

1. **For vectors** \( X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \) **and** \( Y = \begin{pmatrix} y_1 \\ y_2 \end{pmatrix} \), **we define the operation** \( X \cdot Y = 2x_1y_1 + 2x_1y_2 + 2x_2y_1 + 5x_2y_2 \).

   - **Prove that the operation defined is a dot product.**

   - **Calculate the dot product of vectors** \( \begin{pmatrix} 1 \\ 3 \end{pmatrix} \) **and** \( \begin{pmatrix} 2 \\ 4 \end{pmatrix} \) **according to the dot product defined above and the standard dot product.**

   - **Calculate the value of** \( k \) **such that** \( Z = \begin{pmatrix} 1 \\ k \end{pmatrix} \) **and** \( T = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \) **are orthogonal according to the dot product defined above.**

   - **Using the previous result for** \( k \), **is there any non-null vector** \( V \) **that is orthogonal to both** \( Z \) **and** \( T \) **under that dot product?**

2. **An online library wants to measure the “similarity” of book preferences for 3 of its customers. The relationship among 4 books is defined by the matrix**  
   \[
   M = \begin{pmatrix}
   2 & 1 & 0 & 2 \\
   1 & 3 & 1 & 0 \\
   0 & 2 & 1 & 0 \\
   1 & 0 & 0 & 5 
   \end{pmatrix}
   \]

   - **Customer ratings, recorded as vectors:**  
     \( C_1 = \begin{pmatrix} 2 \\ 1 \\ 5 \\ 4 \end{pmatrix} \),  
     \( C_2 = \begin{pmatrix} 3 \\ 0 \\ 4 \\ 2 \end{pmatrix} \),  
     \( C_3 = \begin{pmatrix} 0 \\ 5 \\ 4 \\ 3 \end{pmatrix} \)

   - **Justify that** \( M \) **is the matrix of a dot product.**

   - **The company uses the following formula to calculate the "similarity" between any two customers' preferences** \( C_i \) **and** \( C_j \):  
     \[
     \text{Sim}(C_i, C_j) = \frac{C_i \cdot M C_j}{\|C_i\|_M \|C_j\|_M}
     \]
     \( (i, j \in \{1, 2, 3\}) \).  
     **Who is the first customer more similar to?**

3. **Let** \( B \) **be a symmetric** \( 2 \times 2 \) **matrix with eigenvalues 1 and 3, and corresponding eigenvectors** \( X = \begin{pmatrix} 1 \\ 2 \end{pmatrix} \) **and** \( Y = \begin{pmatrix} -2 \\ 1 \end{pmatrix} \) **respectively. Without explicitly finding matrix** \( B \):

   - **Prove that** \( B \) **is a matrix of a dot product.**

   - **Calculate the dot products** \( X \cdot Y \) **and** \( Y \cdot X \) **according to** \( B \).

   - **Calculate the norm of** \( X \) **and the norm of** \( Y \) **according to the dot product defined by** \( B \).
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts and Explanations

### Matrix and Dot Product
- A matrix **A** can define a dot product, affecting how vectors **U** and **V** interact.

## Definitions, Formulas, and Their Meaning

1. **Orthogonality in Custom Dot Product**
    - If **U · U** = 4, **V · V** = 1, and **(2U + V) · (2U + V)** = 17,
    - **U** and **V** are orthogonal if their dot product, considering **A**, results in zero.

2. **Vector Norm and Dot Product Identity**
   - For vectors **X** and **Y**,
     \[
     ‖X - Y‖^2 + ‖X + Y‖^2 = 2‖X‖^2 + 2‖Y‖^2
     \]
   - Valid under any dot product.

3. **Symmetric Matrix and Polynomial Eigenvalues**
   - For **A** symmetric with polynomial \( P_A(\lambda) = (-a - \lambda)(1 - \lambda)(\lambda - b) \):
     - Investigate values of **a** and **b** so **A** defines a dot product.

## Examples, Key Arguments or Reasoning

### Symmetric Matrix Dot Product
- **Example (b)**
  - \( a = -3 \), \( b = 5 \)
  - **V** eigenvector of **A** with eigenvalue 1, Euclidean norm 3.
  - To check if **A** defines a dot product, compute the norm of **V** under this new condition.

### Eigenvalue Composition
- **Example (c)**
  - If \( a = -4 \), \( b = 3 \):
  - **A** is structured as
    \[
    \begin{pmatrix}
    x & 0 & 0 \\
    0 & y & 0 \\
    0 & 0 & 1
    \end{pmatrix}
    \]

- Calculate values for **x** and **y**, and compute the dot product for vectors **V1** and **V2** based on **A**.

### Norm Calculation in Custom Dot Product
- **Example 7**
  - **A** = 
    \[
    \begin{pmatrix}
    2 & -2 \\
    -2 & 3
    \end{pmatrix}
    \]
  - Find **k** such that \[
  \text{Norm of } X = kV1 - kV2 = 1
  \]
  - Compute and adjust **k** for the desired norm.

## Additional Problem Solving

### Conic Curves Classification (Problem 8)
- Analyze and plot using the given conic equations:
  1. \( (x + 2)(y - 3) = 3xy + x^2 \)
  2. \( (x + 2)(x - 3) = y(y - 1) \)
  3. Given matrix and equation for concept check:
     \[
     (xy)\begin{pmatrix}
     -1 & 2 \\
     2 & 2
     \end{pmatrix}(x y) + \begin{pmatrix}
     2 & 1 & -1
     \end{pmatrix}(x y 1) = 0
     \]
```

---

```markdown
# Calculus and Algebra

## Dot Products

### Problem 1

**a)** We define a dot product using the matrix operation:

\[
X \cdot Y = X^tAY
\]

Where \( A = \begin{pmatrix} 2 & 2 \\ 2 & 5 \end{pmatrix} \).  
Matrix \( A \) is symmetric and positive definite because \( a_{1,1} = 2 > 0 \) and \(|A| = 6 > 0\). 

**b)** Calculation examples:

\[
\begin{pmatrix} 1 \\ 3 \end{pmatrix} \cdot A \begin{pmatrix} 2 \\ 4 \end{pmatrix} = (1\ 3)\begin{pmatrix} 2 & 2 \\ 2 & 5 \end{pmatrix}\begin{pmatrix} 2 \\ 4 \end{pmatrix} = 84
\]

\[
\begin{pmatrix} 1 \\ 3 \end{pmatrix} \cdot I_2 \begin{pmatrix} 2 \\ 4 \end{pmatrix} = (1\ 3)\begin{pmatrix} 2 \\ 4 \end{pmatrix} = 14
\]

**c)** Finding \( k \):

\[
Z^tA^T = 0 \implies (1\ k)\begin{pmatrix} 2 & 2 \\ 2 & 5 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix} = 0 \implies 2 + 2k = 0 \implies k = -1
\]

**d)** Orthogonality condition:

For vector \( V = \begin{pmatrix} v_1 \\ v_2 \end{pmatrix} \), such that \( Z \cdot A V = T \cdot A V = 0 \):

\[
\begin{pmatrix} 1 \\ -1 \end{pmatrix}(2v_1 + 2v_2) = \begin{pmatrix} 1 \\ 0 \end{pmatrix}(2v_1 + 5v_2)= 0
\]

Solve:

\[
-3v_2 = 2v_1 + 2v_2 = 0 \implies v_2 = 0
\]

Substitute back:

\[
v_1 = 0
\]

Thus, \( V = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \) is the only vector orthogonal to both \( Z \) and \( T \).

### Problem 2

**a)** Check symmetry and positive definiteness of \( M \):

Matrix \( M \) is symmetric and positive definite, demonstrating properties for dot product:

\[
m_{1,2} = 1 = m_{2,1}, \quad m_{1,1} = 2 > 0, \quad \text{and other determinant checks ensure positivity.}
\]

**b)** Similarity calculations:

1. Find \( Sim(C_1, C_2) \):

\[
Sim(C_1, C_2) = \frac{C_1^TMC_2}{\sqrt{C_1^TMC_1}\sqrt{C_2^TMC_2}} = \frac{111}{\sqrt{162}\sqrt{78}} \approx 0.9875
\]

2. Find \( Sim(C_1, C_3) \):

\[
Sim(C_1, C_3) = \frac{C_1^TMC_3}{\sqrt{C_1^TMC_1}\sqrt{C_3^TMC_3}} = \frac{146}{\sqrt{162}\sqrt{176}} \approx 0.8646
\]

**Conclusion:**  
The first customer is more similar to the second one than to the third, in terms of book preferences.
```

---

```markdown
## Core Concepts

### Positive Definite Matrix
- A 2 × 2 symmetric matrix with positive eigenvalues is positive definite.
- Such a matrix can be considered the matrix of a dot product.

### Eigenvectors and Orthogonality
- If \( Y \) is an eigenvector of matrix \( B \) with eigenvalue 3, then \( B \cdot Y = 3Y \).
- The calculation involves:
  \[
  X \cdot Y = X^tBY = \begin{bmatrix} 1 & 2 \end{bmatrix} \cdot 3 \begin{bmatrix} -2 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 \end{bmatrix} \begin{bmatrix} -6 \\ 3 \end{bmatrix} = 0
  \]
- For \( B \cdot X = X \),
  \[
  Y \cdot X = Y^tBX = Y^tX = \begin{bmatrix} -2 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ 2 \end{bmatrix} = 0
  \]
- Eigenvectors with different eigenvalues are orthogonal.

### Norm Calculations
- Norm of vector \( X \):
  \[
  \| X \| = \sqrt{X \cdot X} = \sqrt{X^tBX} = \sqrt{X^tX} = \sqrt{\begin{bmatrix} 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ 2 \end{bmatrix}} = \sqrt{5}
  \]
- Norm of vector \( Y \):
  \[
  \| Y \| = \sqrt{Y \cdot Y} = \sqrt{Y^tBY} = \sqrt{3Y^tY} = \sqrt{3 \cdot \begin{bmatrix} -2 & 1 \end{bmatrix} \begin{bmatrix} -2 \\ 1 \end{bmatrix}} = \sqrt{15}
  \]

## Key Arguments

### Dot Product
- The expression for dot product:
  \[
  17 = (2U + V)\cdot (2U + V) = 4U \cdot U + 4U \cdot V + V \cdot V
  \]
- Given \( U \cdot U = 4 \) and \( V \cdot V = 1 \), the equation simplifies to:
  \[
  17 = 17 + 4U \cdot V \Rightarrow U \cdot V = 0
  \]
- Vectors \( U \) and \( V \) are orthogonal.

### Vector Norm Properties
- Using dot product for vector sum:
  \[
  \| X - Y \|^2 + \| X + Y \|^2 = (X - Y) \cdot (X - Y) + (X + Y) \cdot (X + Y)
  \]
- Expansion of the above gives:
  \[
  (X - Y) \cdot (X - Y) = X \cdot X - 2X \cdot Y + Y \cdot Y
  \]
  \[
  (X + Y) \cdot (X + Y) = X \cdot X + 2X \cdot Y + Y \cdot Y
  \]
- It follows:
  \[
  \| X - Y \|^2 + \| X + Y \|^2 = 2X \cdot X + 2Y \cdot Y = 2\| X \|^2 + 2\| Y \|^2
  \]

## Definitions

### Eigenvalues and Dot Product
1. **Eigenvalues of Matrix \( A \)**
   - \( A \)'s eigenvalues are \(-a, 1, b\).
   - \( A \) defines a dot product if all eigenvalues are positive; hence, \( a < 0 \) and \( b > 0 \).

2. **Vector Norms Using Eigenvector Conditions**
   - If \( X \) is an eigenvector of \( A \) for eigenvalue 1, then \( A \cdot X = X \).
   - This gives:
     \[
     X \cdot A \cdot X = X^t \cdot A \cdot X = \| X \|^2 = 9
     \]
   - Thus, \( \| X \|_A = 3 \).

3. **Matrix and Eigenvalue Relationship**
   - Diagonalization: If \( A \) is diagonalizable and diagonal, the matrix eigenvalues appear:
     \[
     V_1 \cdot A \cdot V_2 = \begin{bmatrix} -1 \\ 2 \\ 1 \end{bmatrix}^T \begin{bmatrix} 4 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 2 \\ 0 \\ 2 \end{bmatrix} = -6
     \]

### Symmetric and Positive Definite Matrix
- If \( A \) is symmetric (e.g., \( a_{1,2} = a_{2,1} = -2 \)) and positive definite (i.e., \( a_{1,1} = 2 > 0 \) and \( |A| = 2 > 0 \)), it defines a dot product.
- Calculation:
  \[
  \| X \|_A = \begin{bmatrix} k \\ -k \end{bmatrix}^T \begin{bmatrix} 2 & -2 \\ -2 & 3 \end{bmatrix} \begin{bmatrix} k \\ -k \end{bmatrix} = 9k^2 = 1 \Rightarrow k = \pm \frac{1}{3}
  \]
```

---

```markdown
## Study Notes: Conics and Determinants

### Core Concepts

- **Conic Sections**: Conics are curves obtained by intersecting a plane with a double-napped cone. The general second-degree equation of conics is given by:
  \[
  Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0
  \]
  The type of conic (ellipse, parabola, hyperbola) is determined by the determinant of the corresponding matrix of coefficients.

- **Matrix Determinant**: The determinant of the matrix formed by the coefficients of the quadratic terms (useful for identifying the type of conic) is:
  \[
  \begin{vmatrix}
  A & \frac{B}{2} \\
  \frac{B}{2} & C
  \end{vmatrix}
  = AC - \left(\frac{B}{2}\right)^2
  \]

  - If determinant > 0: Conic is an ellipse.
  - If determinant = 0: Conic is a parabola.
  - If determinant < 0: Conic is a hyperbola.

### Examples

#### Part A
- **Equation**: \((x + 2)(y - 3) = 3xy + x^2 = 0\)
- **Conversion**: Transform and simplify:
  \[
  xy - 3x + 2y - 6 - 3xy + x^2 = 0 \rightarrow x^2 - 2xy - 3x + 2y - 6 = 0
  \]
- **Matrix**:
  \[
  \begin{bmatrix}
  1 & -1 \\
  -1 & 0
  \end{bmatrix}
  \]
- **Determinant**: 
  \[
  \begin{vmatrix}
  1 & -1 \\
  -1 & 0
  \end{vmatrix}
  = 1 \times 0 - (-1) \times (-1) = -1 < 0
  \]
  - **Conic Type**: Hyperbola

- **Graph Description**: 
  - The graph displayed in Wolfram Alpha depicts the shape of a hyperbola.

#### Part B
- **Equation**: \((x+2)(x-3) = y(y-1)\)
- **Conversion**: Transform and simplify:
  \[
  x^2 - x - 6 - y^2 + y = 0
  \]
- **Matrix**:
  \[
  \begin{bmatrix}
  1 & 0 \\
  0 & -1
  \end{bmatrix}
  \]
- **Determinant**:
  \[
  \begin{vmatrix}
  1 & 0 \\
  0 & -1
  \end{vmatrix}
  = 1 \times (-1) - 0 = -1 < 0
  \]
  - **Conic Type**: Hyperbola

- **Graph Description**: 
  - The graph shown represents a hyperbola, as illustrated on Wolfram Alpha.

---
```

---

```markdown
### Study Notes: Calculus and Algebra - Hyperbola

#### Determining the Type of Conic Section

- **Matrix Determinant Evaluation**: 
  \[
  \begin{vmatrix}
  -1 & 2 \\
  2 & 2 
  \end{vmatrix}
  = (-1)(2) - (2)(2) = -2 - 4 = -6 < 0 
  \]
  - Since the determinant is less than 0, this indicates that the conic is a **hyperbola**.

#### Plotting the Hyperbola

- **Polynomial Expression for the Hyperbola**:
  \[
  -x^2 + 4xy + 2y^2 + 2x + y - 1 = 0
  \]
  - This equation represents the hyperbola that is graphed.

- **Graphing Tool**: The graphing of the hyperbola is done using Wolfram Alpha.

#### Graph Interpretation

- **Graph Characteristics**:
  - The plot typically shows two branches of a hyperbola.
  - The branches appear to open in opposite directions, characteristic of a hyperbola.
  - In this case, the visual indicates the structure and behavior of the hyperbola in the coordinate plane.

- **Practical Example**:
  - By using the expression and understanding the matrix determinant evaluation, this approach aids in the identification and plotting of hyperbolic conic sections in calculus and algebra coursework.

#### Summary

- Negative determinant indicates a hyperbola.
- Use the polynomial expression to plot and visualize the conic.
- Visualization tools like Wolfram Alpha can simplify complex graph plotting.
```
