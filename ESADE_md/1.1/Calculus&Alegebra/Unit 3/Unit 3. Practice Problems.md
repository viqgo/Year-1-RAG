# Unit 3. Practice Problems

# Calculus and Algebra

## Unit 3: Linear Algebra

### Practice Problems with Solutions

#### Matrix Problems

1. For matrices 
   \[
   A = \begin{pmatrix} -2 & 0 & 1 \\ 0 & 2 & 3 \end{pmatrix}, \quad B = \begin{pmatrix} -2 & 1 & -1 \\ 3 & -2 & 0 \end{pmatrix}
   \]
   Perform the following operations:

   a) \(A + B\)

   b) \(A - B\)

   c) \(2A - 4B\)

   d) \(AB\)

2. Let \(A, B \in \mathbb{M}_{2 \times 2}\) with elements defined as \(a_{i,j} = (-1)^{i+j}\) and \(b_{i,j} = 2i+j\). Calculate:

   a) \(A + B\)

   b) \(A - 6B\)

3. A company sells 3 products over 4 quarters. The quantities are given by matrix:
   \[
   V = \begin{pmatrix}
   120 & 150 & 100 & 130 \\
   200 & 180 & 220 & 210 \\
   90 & 100 & 105 & 95
   \end{pmatrix}
   \]
   \(v_{i,j}\) represents the thousands of units of the \(i\)th product in the \(j\)th quarter.

   a) Calculate \(V^T\) (the transpose of \(V\)) and explain what \((V^T)_{i,j}\) represents.

   b) If each unit is sold at 2 EUR, calculate the income matrix \(I\) in thousand EUR.

4. Find the algebraic expression of the elements of the following matrices:

   a) \[
      A = \begin{pmatrix}
      3 & 3 & 3 \\
      3 & 3 & 3 \\
      3 & 3 & 3
      \end{pmatrix}
      \]

   b) \[
      B = \begin{pmatrix}
      1 & 1 & 1 \\
      2 & 2 & 2 \\
      3 & 3 & 3
      \end{pmatrix}
      \]

   c) \[
      C = \begin{pmatrix}
      1 & 1 & 1 \\
      2 & 1 & 2 \\
      3 & 3 & 1
      \end{pmatrix}
      \]

   d) \[
      D = \begin{pmatrix}
      1 & 2 & 3 \\
      2 & 4 & 6 \\
      3 & 6 & 9
      \end{pmatrix}
      \]

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts

### Matrix Transpose
For any matrices \( A \in \mathbb{M}_{n \times m} \) and \( B \in \mathbb{M}_{m \times p} \):
\[ (AB)^T = B^T A^T \]

### Systems of Equations
Given \( A = \begin{pmatrix} a & b \\ 2b & d \end{pmatrix} \), solve the system:
\[
\begin{cases} 
A + A^T = I_2 \\ 
A - A^T = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} 
\end{cases}
\]

### Matrix Multiplication
For matrices \( A = \begin{pmatrix} -1 & 1 & 1 \\ 0 & 2 & 2 \end{pmatrix} \) and \( B = \begin{pmatrix} 2 & 2 & 1 \\ 1 & -1 & 1 \end{pmatrix} \), calculate:
- \( AB \)
- \( BA \)
- \( AB^T \)
- \( A^T B \)

### Determinant Calculation
Given \( P, Q, R \) are square matrices of order 3 with \(|P|=4\), \(|Q|=-3\), \(|R|=2\), find:
\[ \text{det}((PQ)^T R^2 Q) \]

## Matrix Representation of Grades
Given \( A \in \mathbb{M}_{80 \times 4} \), express:
- Vector of average grade for each exam.
- Vector of final grades considering weightings: first exam 70%, others 10%.
- Average final grade of the entire class.

## Matrix Inversibility
For \( A=\begin{pmatrix} a & -1 \\ 1 & a \end{pmatrix} \), find the values of \( a \) such that \( A \) is invertible.

## Gaussian Elimination
Solve the system:
\[
\begin{cases} 
3x - 2y + z + 2t = 2 \\ 
x - y + 2t = z \\ 
x + z - 2t = 3 \\ 
2x + 2y = 6 + 2z + t 
\end{cases}
\]

## Diagonalization

### Linear Independence Conditions
- Condition for \( a \) so vectors \( \begin{pmatrix} a \\ 2 \end{pmatrix} \) and \( \begin{pmatrix} 3 \\ 2 \end{pmatrix} \) are linearly independent.
- Find \( b \) so vectors \( \begin{pmatrix} b \\ 2 \end{pmatrix} \) and \( \begin{pmatrix} 3 \\ 5 \end{pmatrix} \) are not linearly independent.

### Eigenvectors and Eigenvalues
- Prove \( \begin{pmatrix} 1 \\ 3 \end{pmatrix} \) and \( \begin{pmatrix} -1 \\ 1 \end{pmatrix} \) are eigenvectors of \( \begin{pmatrix} 2 & 1 \\ 3 & 4 \end{pmatrix} \) and find associated eigenvalues.

### Linearly Independent Eigenvectors
Prove if \( V_1 \) and \( V_2 \) are eigenvectors of a matrix \( A \) with eigenvalues \( \lambda_1 \) and \( \lambda_2 \) respectively, and \( \lambda_1 \neq \lambda_2 \), then \( V_1 \) and \( V_2 \) are linearly independent.
```

---

```markdown
## Calculus and Algebra Study Notes

### Eigenvectors and Eigenvalues

#### Problem 14
- **Given:**  
  Matrix \( A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 0 & 2 \\ 3 & 2 & 1 \end{pmatrix} \)

- **Questions:**
  - (a) Find \( s \) such that \( V = \begin{pmatrix} b \\ 0 \\ 1 \end{pmatrix} \) is an eigenvector of \( A \). Determine the associated eigenvalues.
  - (b) Find \( c \) such that \( V = \begin{pmatrix} 1 \\ c \\ 1 \end{pmatrix} \) is an eigenvector of \( A \). Determine the associated eigenvalues.

### Linear Independence and Linear Combinations

#### Problem 15
- **Given Vectors:**
  - \( V_1 = \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix} \)
  - \( V_2 = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix} \)
  - \( V_3 = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} \)

- **Questions:**
  - (a) Prove that \( V_1, V_2, \) and \( V_3 \) are linearly independent.
  - (b) Prove that \( V_1, V_2, \) and \( V_3 \) are eigenvectors of matrix \( A = \begin{pmatrix} 2 & 0 & -1 \\ 1 & 1 & -1 \\ 2 & 0 & -1 \end{pmatrix} \).
  - (c) Express \( \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} \) as a linear combination of \( V_1, V_2, \) and \( V_3 \): \( V_1 - V_3 \).
  - Write the following vectors as linear combinations of \( V_1, V_2, \) and \( V_3 \):
    - \( \begin{pmatrix} 6 \\ 0 \\ 0 \end{pmatrix} \), 
    - \( \begin{pmatrix} 3 \\ 4 \\ 4 \end{pmatrix} \),
    - \( \begin{pmatrix} 2 \\ 3 \\ 3 \end{pmatrix} \),
    - \( \begin{pmatrix} -1 \\ 0 \\ -2 \end{pmatrix} \).

### Diagonalization

#### Problem 16
- **Matrix:**  
  \( A = \begin{pmatrix} 2 & 0 & -1 \\ 1 & 1 & -1 \\ 2 & 0 & -1 \end{pmatrix} \)

- **Questions:**
  - (a) Find matrices \( P \) and \( D \) such that \( D = P^{-1}AP \) and \( D \) is diagonal.
  - (b) Express the calculation of \( A^{20} \) using the matrices \( D, P, \) and \( P^{-1} \). Calculate \( A^{20} \).

### Eigenvalues in Terms of Parameters

#### Problem 17
- **Matrix:**  
  \( A = \begin{pmatrix} 1 & 0 & 1 \\ 3 & 1 & 0 \\ 2 & 0 & a \end{pmatrix} \)

- **Questions:**
  - (a) Calculate the eigenvalues of matrix \( A \) in terms of \( a \).
  - (b) For \( a = 2 \), calculate the eigenvalues of matrix \( A \) and find one eigenvector for eigenvalue 0 with a second component equal to 1.

### True or False Questions

#### Problem 18
- **Statements:**
  - (a) If the characteristic polynomial of matrix \( A \) is \( \lambda^2 + 9 \), then matrix \( A \) is not diagonalizable.
  - (b) Knowing the characteristic polynomial of a matrix is always enough to determine if the matrix is diagonalizable or not.
  - (c) The square matrix \( A \) of order \( n \) with \( a_{i,j} = 1 \) for all \( i \in \{1, \ldots, n\} \) and \( j \in \{1, \ldots, n\} \) is diagonalizable.

- **Task:** Answer true or false and justify your answer clearly.
```

---

```markdown
## Calculus and Algebra

### Diagonalization of Matrices

#### Problem 19
Analyze if the following matrices are diagonalizable and find, if possible, the matrices \( D \) and \( P \) such that \( D = P^{-1} \cdot A \cdot P \):

**a)** 
\[ A = \begin{pmatrix} 2 & 3 \\ 0 & 2 \end{pmatrix} \]

**b)** 
\[ A = \begin{pmatrix} 0 & 5 \\ -5 & 0 \end{pmatrix} \]

**c)** 
\[ A = \begin{pmatrix} 3 & 3 \\ 3 & 3 \end{pmatrix} \]

#### Problem 20
If the characteristic polynomial of matrix \( A \) is \(\lambda^4 - 3\lambda^3 - \lambda^2 + 3\lambda\):

**a)** What is the dimension of matrix \( A \)? Justify your answer.

**b)** (*) Prove that matrix \( A \) is diagonalizable.

#### Problem 21
Consider the matrix \( C = \begin{pmatrix} 2 & c \\ -1 & c \end{pmatrix} \)

**a)** Find the characteristic polynomial of matrix \( C \), in terms of \( c \). 

**b)** Find the eigenvalues of matrix \( C \), in terms of \( c \). 

**c)** For \( c = 2 \), find all the corresponding eigenvectors of all real eigenvalues and discuss if matrix \( C \) is diagonalizable.

### Inner Products

#### Problem 22
Given the matrix \( M = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} \), justify that it defines a dot product and solve \( X \cdot Y = 2 \) for \( x \) with \( X = \begin{pmatrix} x \\ 1 \end{pmatrix} \) and \( Y = \begin{pmatrix} x \\ 2 \end{pmatrix} \).

#### Problem 23
Given the matrix \( A = \begin{pmatrix} 1 & a \\ a & b \end{pmatrix} \):

**a)** Find the condition that must fulfill \( a \) and \( b \) for \( A \) to define a dot product.

**b)** For \( b = 3 \), calculate the dot product, defined by \( A \), of vectors \( X = \begin{pmatrix} 1 \\ 2 \end{pmatrix} \) and \( Y = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \).

#### Problem 24
For \( X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \) and \( Y = \begin{pmatrix} y_1 \\ y_2 \end{pmatrix} \), write the matrices that correspond to the following operations and justify if they define a dot product:

**a)** \( X \cdot Y = x_1y_2 + 3x_2y_2 \).

**b)** \( X \cdot Y = 2x_2y_1 + 2x_2y_2 + 2x_1y_2 + 3x_1y_1 \).

**c)** \( X \cdot Y = x_1y_2 + 4x_1y_1 + x_2y_1 + 2x_2y_2 \).

**d)** \( X \cdot Y = 3x_2y_1 + 2x_2y_2 + x_1y_2 + 4x_1y_1 \).
```

---

```markdown
## Calculus and Algebra

### Problems and Solutions

#### Problem 25
Let \( B \in \mathcal{M}_{3 \times 3} \) be such that:

\[
b_{i,j} = 
\begin{cases} 
a & \text{if } i = j = 1 \\
b & \text{if } i = j \neq 1 \\
a & \text{if } i \neq j
\end{cases}
\]

**a)** For \( a = 1 \) and \( b = 2 \), prove that \( B \) defines a dot product.

**b)** Calculate \( V \cdot B W \), where 

\[
V = \begin{pmatrix} 0 \\ -1 \\ 2 \end{pmatrix}, \quad W = \begin{pmatrix} 1 \\ 3 \\ 1 \end{pmatrix}
\]

---

#### Problem 26
**a)** Determine which of the following matrices define a dot product. Justify your answer.

- \( A = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix} \)
- \( B = \begin{pmatrix} 1 & -1 & 2 \\ 1 & 2 & 0 \\ 2 & 0 & 5 \end{pmatrix} \)
- \( C = \begin{pmatrix} 1 & 0 & 4 \\ 0 & 2 & 0 \\ 4 & 0 & 3 \end{pmatrix} \)

**b)** For those matrices in the previous section that define a dot product, write the dot product in polynomial form, and calculate the product of the vectors 

\[
V = \begin{pmatrix} 1 \\ 2 \\ -1 \end{pmatrix}, \quad W = \begin{pmatrix} 0 \\ 2 \\ 2 \end{pmatrix}
\]

---

#### Problem 27
**a)** Find, in terms of \( a \), the norm of vectors 

\[
U = \begin{pmatrix} a \\ a \\ -a \\ -2a \end{pmatrix}, \quad V = \begin{pmatrix} a \\ 1 \\ 1 \\ a+1 \end{pmatrix}
\]

according to the standard dot product.

**b)** Calculate the values of \( a \) such that vectors \( U \) and \( V \) defined before are orthogonal, according to the standard dot product.

---

#### Problem 28
For 

\[
X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}, \quad Y = \begin{pmatrix} y_1 \\ y_2 \end{pmatrix}
\]

let’s consider the operation \( X \cdot Y = 3x_1y_1 + 2x_1y_2 + 2x_2y_1 + 2x_2y_2 \).

**a)** Prove that the operation defined above is a dot product.

**b)** Under the dot product defined above, find the values of \( a \) such that the norm of vector 

\[
Z = \begin{pmatrix} a \\ -2a \end{pmatrix}
\]

is equal to 1.

---

#### Problem 29
Let \( X, Y \in \mathcal{M}_{n \times 1} \) such that \( \|X\| = \|Y\| \) under a given dot product; using this dot product, calculate \( (X-Y) \cdot (X+Y) \).

---

#### Problem 30
Given the matrix 

\[
A = \begin{pmatrix} 5 & -2 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
\]

justify that it defines a dot product and find all non-null vectors orthogonal to 

\[
X = \begin{pmatrix} 2 \\ 5 \\ 1 \end{pmatrix}
\]

according to the dot product defined by \( A \).

---

#### Problem 31
Find all vectors 

\[
X = \begin{pmatrix} x \\ y \end{pmatrix}
\]

such that, according to the dot product defined by matrix 

\[
A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}
\]

\( \|X\|^2 = 2 \), but if we use the standard dot product, then \( \|X\|^2 = 1 \).
```

---

```markdown
## Calculus and Algebra

### Conic Sections

Let \( A = \begin{pmatrix} a & b \\ b & c \end{pmatrix} \) be a symmetric matrix, and let \( X = \begin{pmatrix} x \\ y \end{pmatrix} \). A conic section (or, simply, a conic) involves the quadratic function \( X^TAX \), and includes an added Euclidean dot product. Specifically, let \( V = \begin{pmatrix} d \\ e \\ f \end{pmatrix} \); the conic section for \( A \) and \( V \) is the curve containing all points \( X \in \mathbb{R}^2 \) such that \( X^TAX + V^T \begin{pmatrix} x \\ y \\ 1 \end{pmatrix} = 0 \).

The three main types of conics are:
- **Ellipses**
- **Parabolas**
- **Hyperbolas**

**Circles** are a special case of ellipses.

#### Key Points

- **Matrix Equation of a Conic**: Prove that \( a x^2 + b xy + c y^2 + dx + ey + f = 0 \) is equivalent to \( X^TAX + V^TX = 0 \).
- **Classification Based on \(|A|\)**:
  - Ellipses: \(|A| > 0\) (a circle if \( a = c \) and \( b = 0 \))
  - Parabolas: \(|A| = 0\)
  - Hyperbolas: \(|A| < 0\)

**Examples**:
1. Determine the type of conic for the curve \( 3x^2 + 2x - y^2 = 2 \).
2. Determine the type of conic for the curve \( -2x^2 + 3xy - 6y^2 - 13x + 12y + \pi = 0 \).

#### Special Case: Circles

Prove that circles (conics with \( A = \begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix} \) and \(|A| > 0\)) can be written as \( (x - x_0)^2 + (y - y_0)^2 = R^2 \), for given \( X_0 = (x_0, y_0) \) and \( R \).

- **Geometric Representation**: Draw a circle with center \( X_0 = (1, 4) \) and radius \( R = 2 \).

**Hint**: Use the identities:
\[
(x + \frac{d}{2a})^2 = x^2 + \frac{d}{a}x + \frac{d^2}{4a^2},
\]
\[
(y + \frac{e}{2a})^2 = y^2 + \frac{e}{a}y + \frac{e^2}{4a^2}
\]

#### Classification Exercise

Classify the curves \( \frac{x^2}{d_1^2} + \frac{y^2}{d_2^2} = 1 \) for given \( d_1 \) and \( d_2 \) using the previous classification rule.

### Vector Spaces

#### Problem 33: Vector Negation

Prove that \(-X = (-1) \otimes X\) for all vectors \( X \) in a vector space \( \mathbb{V} \). Justify each step using vector space axioms.

**Hint**: Start with \( X \oplus ((-1) \otimes X) \) and apply axiom number 6.

#### Problem 34: Determine Vector Spaces

Analyze whether or not the following sets are vector spaces over the given number set:

a) \( \mathbb{Q} \) over \( \mathbb{R} \), with standard addition and scalar multiplication.

b) \( \mathbb{R} \) over \( \mathbb{Q} \), with standard addition and scalar multiplication.

c) \( \mathbb{V} = \left\{ \begin{pmatrix} a \\ b \end{pmatrix} \in \mathbb{R}^2 \mid b > 0 \right\} \) over \( \mathbb{R} \), where addition is defined as:
   \[
   \begin{pmatrix} a \\ b \end{pmatrix} \oplus \begin{pmatrix} c \\ d \end{pmatrix} = \begin{pmatrix} ad + bc \\ bd \end{pmatrix}
   \]
   and scalar multiplication as:
   \[
   k \odot \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} ka b^{k-1} \\ b^k \end{pmatrix}
   \]
   for any \( k \in \mathbb{R} \).
```

---

```markdown
# Calculus and Algebra

## Core Concepts and Explanations

### Subspaces of Vector Spaces
Determine and justify whether or not the following are subspaces of the given vector space with the standard addition and scalar multiplication:
1. **Subspace 𝕊 in ℝ³**:  
   - **Definition**: 𝕊 = {(a, b, c) | 2a - b + 3c = 0}.
2. **Subspace 𝕊 in ℝⁿ**:  
   - **Definition**: 𝕊 = {X ∈ ℝⁿ | xᵢ ∈ ℚ}.
3. **Matrix Subspace 𝕊 in M₂×₂**:  
   - **Definition**: 𝕊 = {A ∈ M₂×₂ | a₁,₁ + a₂,₂ = 0}.
4. **Matrix Subspace 𝕊 in ℳm×n**:  
   - **Definition**: 𝕊 = {A ∈ ℳm×n | aᵢ,ⱼ ∈ ℤ}.
5. **Matrix Subspace 𝕊 in M₂×₂**:  
   - **Definition**: 𝕊 = {A ∈ M₂×₂ | a₁,₁ = a₁,₂ and a₂,ⱼ = 0}.
6. **Set of Continuous Functions as a Subset**:  
   - **Definition**: 𝕊, the set of continuous functions on any domain 𝔻, as a subset of ℱ(𝔻).

### Basis and Dimension
1. **Show that span(𝒮) is a vector subspace**:
   - **Formula**: For a set 𝒮 = {V₁, ..., Vₘ} in a vector space 𝕍 over 𝕂, span(𝒮) is a subspace.
2. **Determine if sets are bases of ℝ³**:
   - **Set 𝒜**: { (1, 1, 2), (1, -1, -1), (2, 1, 1) }
   - **Set ℬ**: { (1, -1, 1), (1, 2, -1), (3, 0, 1) }
   - **Set 𝒞**: { (1, 0, 1), (-1, 2, 1), (1, 3, 5), (2, -1, -4) }
   - **Set 𝒟**: { (0, 3, 2), (1, 0, -1), (-1, 2, 1) }

### Basis for Diagonal Matrices
1. **Find a basis and dimension**:
   - **Task**: Obtain a basis for the set of diagonal n×n matrices.
   - **Determine**: The dimension of this space.

## Key Arguments or Reasoning

### True or False Statements about Basis
Consider student analyses of a vector subspace of ℝ³ with dimension 2:
- **Arnold's Basis**: ℋ = { (3, 2, 3), (1, −2, 1) }
- **Betty's Basis**: ℬ = { (7, 2, 7), (2, 4, 2) }
- **Charles's Basis**: 𝒞 = { (7, 2, 7) }

#### Statements for Evaluation:
1. **Charles's Basis is Wrong**: True, since the dimension should be 2.
2. **Arnold and Betty's Bases Correspond to the Same Subspace**: Cannot confirm since the subspace specifics are unknown.
3. **Arnold and Betty's Bases Correspond to Different Subspaces**: False, they describe the same subspace.
4. **All Three Students are Wrong**: False, both Arnold and Betty described correct bases for a dimension 2 subspace.
```

---

```markdown
# Calculus and Algebra

## Core Concepts

### Basis of a Vector Space
- **Definition**: A set of vectors that are linearly independent and span the entire vector space.

### Null Space
- **Definition**: The set of all vectors that, when multiplied by the matrix, result in the zero vector.
- **Property**: Null space is a subspace.

### Fundamental Theorem of Linear Algebra
- **Part 2**: Relates the four fundamental subspaces of a matrix.

### Orthogonal and Orthonormal Sets
- **Orthogonal Set**: A set of vectors where each pair is orthogonal.
- **Orthonormal Basis**: An orthogonal set of unit vectors.

## Problems and Solutions

### Problem 40
- **Statement**: Prove that if ℬ={𝑋,𝑌} is a basis for a vector space 𝕍 over 𝕂, then ℬ′={𝑋,𝑌+𝑘𝑋} is also a basis for any 𝑘∈𝕂.
- **Analysis**: Modify basis element with scalar addition, retaining linear independence and spanning.

### Problem 41
- **Task**: Obtain a basis for 𝕊={𝐴∈𝑀2×2 | 𝑎1,1=−𝑎2,1 and 𝑎1,2=2𝑎2,2} and determine dim(𝕊).
- **Analysis**: Construct matrix conditions, derive independent vectors, calculate dimension.

### Problem 42
- **Justification**: For any 𝐴∈𝑀𝑚×𝑛, justify that Null(𝐴) is a subspace of ℝ𝑛.
- **Analysis**: Show closure under addition and scalar multiplication in Null space.

### Problem 43
- **Task**: Calculate a basis of each of the four fundamental spaces of the following matrices:
  - Matrix A, B, C

### Problem 44
- **Calculation**: For matrix 𝐵, obtain vectors 𝑌𝐶∈Col(𝐵) and 𝑌𝐿∈Null(𝐵𝑇) such that (3, −5, 11) = 𝑌𝐶 + 𝑌𝐿.

### Problem 45
- **Given**: Row(𝐴)=span{(3, 0, −1)} for 𝐴∈𝑀4×3.
- **Task**: Find Null(𝐴).

### Problem 46
- **Given**: Col(𝐴)=span{(3, −2, 0, −1)} for 𝐴∈𝑀4×3.
- **Task**: Find Null(𝐴).

### Problem 47
- **Task**: Prove part 2 of the Fundamental Theorem of Linear Algebra.

### Problem 48
- **Determine True or False**:
  - a) { (2, 0, 1), (1, 2, −2), (−1, 1, 2) } is an orthogonal set.
  - b) {1/√5(1, 2, 0), 1/√5(2, −1, 0), (0, 0, 1)} is an orthonormal basis for ℝ3.
  - c) If ℬ={𝑋1, 𝑋2, ..., 𝑋𝑘} is linearly independent in ℝ𝑛, then ℬ is orthogonal.
  - d) Let 𝑋∈𝕊 be a non-null vector where 𝕊 is a subspace of ℝ𝑛. Then 𝑋∉𝕊⊥. 

## Key Formulas and Their Meaning

- **Basis Change**: Adjusting vector space while retaining independence.
- **Null Space**: \( \text{Null}(A) = \{ x \in \mathbb{R}^n | Ax = 0 \} \).
- **Orthogonality Condition**: \( \text{Vectors } u, v \text{ are orthogonal if } u \cdot v = 0 \).
- **Orthonormality Condition**: Unit vectors orthogonal to each other. Normalized by magnitude.

```

---

```markdown
# Calculus and Algebra

## Core Concepts and Key Problems

### Orthogonal and Orthonormal Sets

49. 
- **Obtain an orthonormal set from the orthogonal set** 
  \[
  \{X,Y\} = \left\{ \begin{pmatrix} 2 \\ -1 \\ 1 \\ -3 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \\ -2 \\ 0 \end{pmatrix} \right\}
  \]
  
- **Prove that the orthonormal set obtained is a basis of** 
  \(\text{span}(\{X,Y\})\).

- **Determine the orthonormal decomposition of**
  \[
  U = \begin{pmatrix} 1 \\ -2 \\ 8 \\ -6 \end{pmatrix}
  \]
  and 
  \[
  V = \begin{pmatrix} -2 \\ 0 \\ 4 \\ 0 \end{pmatrix}
  \]
  with respect to the orthonormal basis obtained in part a.

### Null Space and Closest Vector

50. **Determine the vector in the null space of**
   \[
   A = \begin{pmatrix} 1 & 0 & -1 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{pmatrix}
   \]
   that is closest to 
   \[
   X = \begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix}
   \]

### Line and Parabola of Best Fit

51. **Line of Best Fit:** Given data set: \(\{(-1,0), (0,2), (1,5)\}\)

52. **Parabola of Best Fit:** Given data set: \(\{(1,0), (2,4), (2,3), (3,-1)\}\)

### Price Prediction Using Regression

53. (*) **Price Prediction for Airbnb Properties:**
   - Data: \(\{(0.9,310), (1.6,269), (2.8,224), (4.5,175)\}\)
   - Location: 3.2 kilometers from the city center. 
   - **Task:** Determine the price per night using both a linear model and a quadratic model by solving the appropriate normal system.

### Cubic of Best Fit

54. (*) **Given data set:** \(\{(-1,2), (0,-3), (1,1), (2,4)\}\)
   - **Obtain the cubic of best fit.**

### True or False Statements

55. **Determine, with justification, whether the following statements are true or false:**

   a) \(\left\{\begin{pmatrix} 1 \\ 1 \\ 3 \end{pmatrix}, \begin{pmatrix} 3 \\ 0 \\ -1 \end{pmatrix}, \begin{pmatrix} 1 \\ -10 \\ 3 \end{pmatrix}\right\}\) is an orthogonal set.
   
   b) \(\left\{ \begin{pmatrix} 1 \\ 2 \end{pmatrix}, \begin{pmatrix} 2 \\ -1 \end{pmatrix} \right\}\) is an orthonormal basis for \(\mathbb{R}^2\).
   
   c) If \(\mathcal{B} = \{X_1, X_2, \ldots, X_k\}\) is a spanning set for a subspace \(S\) of \(\mathbb{R}^n\), and if \(Y\) is orthogonal to \(X_i\) for every \(i\), then \(Y \in S^\perp\).
   
   d) The orthogonal complement of any \(n\)-dimensional subspace of \(\mathbb{R}^n\) will always contain at least one canonical vector.

### Orthonormal Set and Decomposition

56. **Obtain an orthonormal set from the orthogonal set**
    \[
    \{X,Y,Z\} = \left\{ \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix} \right\}
    \]
    and prove that this orthonormal set is a basis for \(\mathbb{R}^3\).

57. **Determine the orthonormal decomposition of**
    \[
    U = \begin{pmatrix} -1 \\ 3 \\ 3 \end{pmatrix}
    \]
    and 
    \[
    V = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}
    \]
    with respect to the orthonormal basis obtained in the last problem.
```

---

```markdown
# Calculus and Algebra

## Curve Fitting

Curve fitting is the process of constructing a curve, or a mathematical function, that best fits a series of data points. Here are examples of finding the parabola and cubic of best fit for given data sets.

### Parabola of Best Fit

Given the data set: 

- \((0,3)\)
- \((1,-1)\)
- \((2,1)\)
- \((3,5)\)

To find the parabola of best fit, we need to fit a quadratic function of the form:

\[ y = ax^2 + bx + c \]

This requires solving a system of equations derived from substituting the data points into the quadratic function to find the coefficients \(a\), \(b\), and \(c\).

### Cubic of Best Fit

Given the data set:

- \((1,-5)\)
- \((2,0)\)
- \((3,2)\)
- \((4,-1)\)

To find the cubic of best fit, we aim to fit the data to a cubic function of the form:

\[ y = ax^3 + bx^2 + cx + d \]

Solving a system of equations obtained by inputting each data point into this cubic function allows us to find the coefficients \(a\), \(b\), \(c\), and \(d\).

### Key Concepts

- **Curve Fitting:** The process of finding a curve that minimally deviates from a set of data points.
- **Quadratic Function:** A polynomial of degree 2, generally expressed as \( y = ax^2 + bx + c \).
- **Cubic Function:** A polynomial of degree 3, generally expressed as \( y = ax^3 + bx^2 + cx + d \).

### Formulas and Methods

- Use the method of least squares to minimize the sum of the squares of the residuals (differences between observed and predicted values).
- Solving linear systems for coefficients can be performed using matrices or other algebraic techniques.

#### Example Problem: Parabola of Best Fit

For the data set \((0,3), (1,-1), (2,1), (3,5)\):

1. Substitute each point into the quadratic equation.
2. Formulate a system of equations:
   - \(3 = a \cdot 0^2 + b \cdot 0 + c\)
   - \(\ldots\)

3. Solve to find the coefficients \(a\), \(b\), and \(c\).

_Note_: Calculations would be performed to provide specific values for example problems, generally involving matrix algebra or computational software.

By understanding and applying these techniques, we can effectively perform curve fitting for various sets of data in mathematical and real-world applications.
```

---

```markdown
# Calculus and Algebra Study Notes

## Matrices

### Problem Answers

#### 1. Matrix Operations

a) **Matrix Addition**  
\[ A+B = \begin{bmatrix} -2 & 0 & 1 \\ 0 & 2 & 3 \end{bmatrix} + \begin{bmatrix} -2 & 1 & -1 \\ 3 & -2 & 0 \end{bmatrix} = \begin{bmatrix} -4 & 1 & 0 \\ 3 & 0 & 3 \end{bmatrix} \]

b) **Matrix Subtraction**  
\[ A-B = \begin{bmatrix} -2 & 0 & 1 \\ 0 & 2 & 3 \end{bmatrix} - \begin{bmatrix} 2 & 1 & -1 \\ 3 & -2 & 0 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 2 \\ -3 & 4 & 3 \end{bmatrix} \]

c) **Combined Operations**  
\[ 2A-4B = \begin{bmatrix} -4 & 0 & 2 \\ 0 & 4 & 6 \end{bmatrix} - \begin{bmatrix} 8 & 4 & -4 \\ 12 & -8 & 0 \end{bmatrix} = \begin{bmatrix} 4 & -4 & 6 \\ -12 & 12 & 6 \end{bmatrix} \]

d) **Matrix Multiplication**  
- \( AB \) cannot be performed, because the number of columns of \( A \) (3) is different from the number of rows of \( B \) (2).

#### 2. Matrix Definitions and Results

Given:
- \( A = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} \)
- \( B = \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} \)

Operations:
- \( A+B = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} + \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} = \begin{bmatrix} 4 & 3 \\ 4 & 7 \end{bmatrix} \)

- \( A-6B = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} - 6 \begin{bmatrix} 3 & 4 \\ 5 & 6 \end{bmatrix} = \begin{bmatrix} -17 & -25 \\ -31 & -35 \end{bmatrix} \)

#### 3. Matrix Example

a) **Matrix \( VT \)**  
\[ VT = \begin{bmatrix} 120 & 200 & 90 \\ 150 & 180 & 100 \\ 100 & 220 & 105 \\ 130 & 210 & 95 \end{bmatrix} \]  
Where \( (VT)_{i,j} \) represents the quantity sold (in thousands of units) of the \( j^{th} \) product in the \( i^{th} \) quarter.

b) **Revenue Calculation**  
Given unit selling price is 2 EUR, the revenue \( I \) is:  
\[ I = 2 \times VT = \begin{bmatrix} 240 & 400 & 180 \\ 300 & 360 & 200 \\ 200 & 440 & 210 \\ 260 & 420 & 190 \end{bmatrix} \]  
Expressed in thousand EUR.

#### 4. Matrix Definitions

- \( a_{i,j} = 3 \)
- \( b_{i,j} = i \)
- \( c_{i,j} = \begin{cases} 1 & \text{if } i = j \\ i & \text{otherwise} \end{cases} \)
- \( d_{i,j} = i \times j \)
- \( e_{i,j} = \begin{cases} 1 & \text{if } i \leq j \\ 2 & \text{otherwise} \end{cases} \)

#### 5. Transpose and Multiplication Properties

Let \( C = AB \), then:  
- \( c_{i,j} = \sum_{k=1}^{m} a_{i,k}b_{k,j} \)  

For its transpose, matrix \( D \):  
- \( d_{i,j} = c_{j,i} = \sum_{k=1}^{m} a_{j,k}b_{k,i} \)  

For matrix \( E = B^{T}A^{T} \):  
- \( e_{i,j} = \sum_{k=1}^{m} b_{k,i}a_{j,k} = d_{i,j} \), so \( D = E \).
```

---

```markdown
# Calculus and Algebra - Study Notes

## Key Concepts

### System of Equations
1. When solving systems of linear equations, if adding equations leads to a contradiction (like resulting trouble with equivalency of identity matrix \( \neq I_2 \)), then the system has no solution.

### Matrix Multiplication
2. Matrix multiplication \( AB \) is only possible if the number of columns in \( A \) equals the number of rows in \( B \). If this condition is not met, products like \( AB \) and \( BA \) cannot be calculated.

### Specific Calculations
3. Given matrices, direct multiplication results:
   - \( A B^T = [-1, 1, 1; 0, 2, 2] \cdot [2, 1; 2, -1; 1, 1] = [1, -1; 6, 0] \)
   - \( A^T B = [-1, 0; 1, 2; 1, 2] \cdot [2, 2, 1; 1, -1, 1] = [-2, -2, -1; 4, 0, 3; 4, 0, 3] \)

### Determinants
4. Formula for determinant calculation and property of determinants:
   - \( \det((PQ)^T R^2 Q) = |\det((PQ)^T)| \cdot |R^2| \cdot |Q| = |PQ| \cdot 2^2 \cdot (-3) = -12|P| \cdot |Q| = 144 \)

### Practical Applications
5. Average and weighted grades:
   - **Average Calculation**: For matrix \( B \in \mathbb{M}_{1 \times 80} \) with \( b_{1,i} = 1 \) for \( i \in \{1, \ldots, 80\} \), matrix \( C = BA \) results in averages computed by \(\frac{1}{80}BA\).

6. **Weighted Average**:
   - Using a vector \( F \) of factors \([0.7, 0.1, 0.1, 0.1]^T \), final grades vector is computed as \( AF \).

7. **Class Average**:
   - To compute the class's final average grade, sum the final grades as \( \frac{1}{80}BAF \).

### Invertibility of a Matrix
8. A matrix \( A \) is invertible when its determinant \( |A| \neq 0 \). For the given condition \( a^2 + 1 \neq 0 \), \( A \) is invertible for all real \( a \).
```

---

```markdown
# Calculus and Algebra

## Solving Systems of Equations

### Matrix Representation

Consider the system of equations represented as \( A X = B \), where:

- Matrix \( A \) is:
  \[
  \begin{bmatrix}
  3 & -2 & 1 & 2 \\
  1 & -1 & -1 & 2 \\
  1 & 0 & 1 & -2 \\
  2 & 2 & -2 & -1 \\
  \end{bmatrix}
  \]

- Vector \( X \) is:
  \[
  \begin{bmatrix}
  x \\
  y \\
  z \\
  t \\
  \end{bmatrix}
  \]

- Vector \( B \) is:
  \[
  \begin{bmatrix}
  2 \\
  0 \\
  3 \\
  6 \\
  \end{bmatrix}
  \]

### Gaussian Elimination Process

To solve \( A X = B \), we use the extended matrix \( (A|B) \) and apply the Gaussian elimination process:

\[
\begin{bmatrix}
3 & -2 & 1 & 2 & | & 2 \\
1 & -1 & -1 & 2 & | & 0 \\
1 & 0 & 1 & -2 & | & 3 \\
2 & 2 & -2 & -1 & | & 6 \\
\end{bmatrix}
\]

Transformation steps yield:

\[
\begin{bmatrix}
1 & -\frac{2}{3} & \frac{1}{3} & \frac{2}{3} & | & \frac{2}{3} \\
0 & -\frac{1}{3} & \frac{-4}{3} & \frac{4}{3} & | & \frac{-2}{3} \\
0 & \frac{2}{3} & \frac{2}{3} & -\frac{8}{3} & | & \frac{7}{3} \\
0 & \frac{10}{3} & -\frac{8}{3} & -\frac{7}{3} & | & \frac{14}{3} \\
\end{bmatrix}
\]

The final reduced form is:

\[
\begin{bmatrix}
1 & -\frac{2}{3} & \frac{1}{3} & \frac{2}{3} & | & \frac{2}{3} \\
0 & 1 & 4 & -4 & | & 2 \\
0 & 0 & 1 & 0 & | & -\frac{1}{2} \\
0 & 0 & 0 & 1 & | & -\frac{10}{11} \\
\end{bmatrix}
\]

### Solution

The solution to the system is:
- \( t = -\frac{10}{11} \)
- \( z = -\frac{1}{2} \)
- \( y = 2 - 4z + 4t = \frac{4}{11} \)
- \( x = \frac{2}{3} + \frac{2}{3}y - \frac{1}{3}z - \frac{2}{3}t = \frac{37}{22} \)

## Diagonalization

### Linearly Independent Vectors

- **Example a:** If \( (a, 2) \) and \( (3, 2) \) are linearly independent, the determinant of the matrix \( \begin{bmatrix} a & 3 \\ 2 & 2 \end{bmatrix} \) is not zero. Thus, \( 2a - 6 \neq 0 \), leading to \( a \neq 3 \).

- **Example b:** If \( (b, 2) \) and \( (3, 5) \) are not linearly independent, the determinant must be zero, yielding \( 5b - 6 = 0 \), hence \( b = \frac{6}{5} \).

- **Example c:** With:
  \[
  \begin{bmatrix}
  2 & 1 \\
  3 & 4 \\
  \end{bmatrix}
  \begin{bmatrix}
  1 \\
  3 \\
  \end{bmatrix}
  =
  \begin{bmatrix}
  5 \\
  15 \\
  \end{bmatrix}
  \quad \text{and} \quad
  \begin{bmatrix}
  2 & 1 \\
  3 & 4 \\
  \end{bmatrix}
  \begin{bmatrix}
  -1 \\
  1 \\
  \end{bmatrix}
  =
  \begin{bmatrix}
  -1 \\
  1 \\
  \end{bmatrix}
  \]
  - \( (1, 3) \) is an eigenvector with eigenvalue 5.
  - \( (-1, 1) \) is an eigenvector with eigenvalue 1.

### Proof by Contradiction

Assuming \( \exists k \) such that \( V_1 = kV_2 \):
\[ \lambda_2 V_2 = AV_2 = A(kV_1) = kAV_1 = k\lambda_1 AV_1 = \lambda_1 A kV_1 = \lambda_1 AV_2 \]
This implies \(\lambda_2 = \lambda_1\), a contradiction. Therefore, \( V_1 \) and \( V_2 \) are linearly independent.
```

---

```markdown
# Calculus and Algebra

## Key Concepts

### Eigenvalues and Eigenvectors

#### Problem 14

**a)**  
Given the matrix equation:

\[
\begin{pmatrix}
1 & 2 & 3 \\
2 & 0 & 2 \\
3 & 2 & 1 \\
\end{pmatrix}
\begin{pmatrix}
b \\
0 \\
1 \\
\end{pmatrix}
= \lambda 
\begin{pmatrix}
b \\
0 \\
1 \\
\end{pmatrix}
\]

This can be expressed as the system of equations:

\[
\begin{cases}
b + 3 = \lambda b \\
2b + 2 = 0 \\
3b + 1 = \lambda 
\end{cases}
\]

From the second equation, we find \( b = -1 \). Using either the first or third equation gives \( \lambda = -2 \).

**b)**  
Given another matrix equation:

\[
\begin{pmatrix}
1 & 2 & 3 \\
2 & 0 & 2 \\
3 & 2 & 1 \\
\end{pmatrix}
\begin{pmatrix}
1 \\
c \\
1 \\
\end{pmatrix}
= \lambda 
\begin{pmatrix}
1 \\
c \\
1 \\
\end{pmatrix}
\]

This simplifies to:

\[
\begin{cases}
1 + 2c + 3 = \lambda \\
2 + 2 = \lambda c \\
3 + 2c + 1 = \lambda 
\end{cases}
\]

From the second equation, \( \lambda = \frac{4}{c} \). Solving the equation \( c^2 + 2c - 2 = 0 \) results in solutions \( c = -1 \pm \sqrt{3} \):

- For \( c_1 = -1 + \sqrt{3} \), the associated eigenvalue \( \lambda_1 = 2\sqrt{3} + 2 \).
- For \( c_2 = -1 - \sqrt{3} \), the associated eigenvalue \( \lambda_2 = 2 - 2\sqrt{3} \).

### Determinants and Linear Independence

#### Problem 15

**a)**  
To calculate the determinant of:

\[
\begin{vmatrix}
1 & 1 & 1 \\
2 & 1 & 1 \\
1 & 2 & 1 \\
\end{vmatrix}
\]

Developing by the first row, we get:

\[
\begin{vmatrix}
1 & 1 \\
2 & 1 \\
\end{vmatrix}
-
\begin{vmatrix}
2 & 1 \\
1 & 1 \\
\end{vmatrix}
+
\begin{vmatrix}
2 & 1 \\
1 & 2 \\
\end{vmatrix}
= -1 - 1 + 3 = 1 \neq 0
\]

Thus, the three vectors are linearly independent.

**b)**  
Verify \( V_1, V_2, V_3 \) are eigenvectors of matrix \( A \).

- For \( V_1 \):

\[
A V_1 = 
\begin{pmatrix}
2 & 0 & -1 \\
1 & 1 & -1 \\
2 & 0 & -1 \\
\end{pmatrix}
\begin{pmatrix}
1 \\
2 \\
1 \\
\end{pmatrix}
=
\begin{pmatrix}
1 \\
2 \\
1 \\
\end{pmatrix}
= 1 \cdot 
\begin{pmatrix}
1 \\
2 \\
1 \\
\end{pmatrix}
= 1 V_1
\]

- For \( V_2 \):

\[
A V_2 = 
\begin{pmatrix}
2 & 0 & -1 \\
1 & 1 & -1 \\
2 & 0 & -1 \\
\end{pmatrix}
\begin{pmatrix}
1 \\
1 \\
2 \\
\end{pmatrix}
=
\begin{pmatrix}
0 \\
0 \\
0 \\
\end{pmatrix}
= 0 
\begin{pmatrix}
1 \\
1 \\
2 \\
\end{pmatrix}
= 0 V_2
\]

- For \( V_3 \):

\[
A V_3 = 
\begin{pmatrix}
2 & 0 & -1 \\
1 & 1 & -1 \\
2 & 0 & -1 \\
\end{pmatrix}
\begin{pmatrix}
1 \\
1 \\
1 \\
\end{pmatrix}
=
\begin{pmatrix}
1 \\
1 \\
1 \\
\end{pmatrix}
= 1 
\begin{pmatrix}
1 \\
1 \\
1 \\
\end{pmatrix}
= 1 V_3
\]

**c)**  
Express 

\[
\begin{pmatrix}
6 \\
0 \\
0 \\
\end{pmatrix}
\]

as a linear combination of \( V_1, V_2, V_3 \). Solve:

\[
\begin{pmatrix}
a + b + c = 6 \\
2a + b + c = 0 \\
a + 2b + c = 0 \\
\end{pmatrix}
\]

with solutions \( a = b = -6 \), \( c = 18 \). Therefore:

\[
\begin{pmatrix}
6 \\
0 \\
0 \\
\end{pmatrix}
= -6 V_1 - 6 V_2 + 18 V_3
\]
```

---

```markdown
## Study Notes: Calculus and Algebra 

### Eigenvectors and Eigenvalues

#### Key Concepts:

1. **Eigenvectors and Eigenvalues**:
   - Eigenvectors \( V_1, V_2, \) and \( V_3 \) of matrix \( A \) have associated eigenvalues 1, 0, and 1 respectively.

2. **Matrices**:
   - Matrix \( P \) is formed by columns of eigenvectors:  
     \[
     P = \begin{pmatrix} 1 & 1 & 1 \\ 2 & 1 & 2 \\ 1 & 2 & 1 \end{pmatrix}
     \]
   - Diagonal matrix \( D \) where:
     \[
     D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}
     \]
   - Relation: \( D = P^{-1} A P \).

3. **Matrix Powers**:
   - Matrix power calculations:  
     \[
     A^{20} = PDP^{-1} = A
     \]
   - Explanation:
     - Since \( D = P^{-1}AP \), then \( PDP^{-1} = A \).
     - The product \( PDP^{-1} \) can be reduced since \( PP^{-1} = I_3 \) (identity matrix).
     - \( D^{20} = D \), so \( A^{20} = A \).

#### Example Calculation with Wolfram Alpha:

- Use Wolfram Alpha for eigenvalue calculation:
  - Eigenvalues of matrix \( A = \begin{pmatrix} 1 & 0 & 1 \\ 3 & 1 & 0 \\ 2 & 0 & a \end{pmatrix} \):
    \[
    \lambda_1 = 1, \quad \lambda_2 = \frac{1}{2}(-\sqrt{a^2 - 2a + 9} + a + 1), \quad \lambda_3 = \frac{1}{2}(\sqrt{a^2 - 2a + 9} + a + 1)
    \]

### Notable Points:

- Eigenvectors and eigenvalues are fundamental in understanding the transformation properties of matrices.
- The relationship \( D = P^{-1}AP \) is crucial for simplifying calculations involving powers of matrices.
- Utilizing computational tools like Wolfram Alpha can simplify the process of determining eigenvalues.
```

---

```markdown
### Calculus and Algebra

#### Eigenvalues and Eigenvectors

- **Eigenvalues Calculation**:  
  For \( a = 2 \), the eigenvalues are:
  - \( \lambda_1 = 1 \)
  - \( \lambda_2 = 0 \)
  - \( \lambda_3 = 3 \)

- **Using WolframAlpha**:  
  To find the eigenvector of matrix \( A \) with eigenvalue 0 (and second component equal to 1), use the system:
  - Equation: \(\begin{bmatrix} 1 & 0 & 1 \\ 3 & 1 & 0 \\ 2 & 0 & 2 \end{bmatrix} \begin{bmatrix} x \\ 1 \\ z \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}\)
  - Result: \(\begin{bmatrix} x \\ 1 \\ z \end{bmatrix} = \begin{bmatrix} -\frac{1}{3} \\ 1 \\ \frac{1}{3} \end{bmatrix}\)

#### Exercises

**18. True/False Statements**

a) **True**:  
   Equation: \(\lambda^2 + 9 = 0\) implies \(\lambda^2 = -9\).  
   This polynomial has no real roots, indicating matrix \( A \) has no eigenvalues.

b) **False**:  
   A matrix with a characteristic polynomial solution (eigenvalue) having multiplicity greater than 1 requires analysis of the matrix for linearly independent eigenvectors to determine diagonalizability.

c) **True**:  
   A matrix with all entries equal to 1 is symmetric, hence diagonalizable.

**19. Matrix Diagonalization**

a) **Characteristic Polynomial**:
   - \( p_A(\lambda) = (2 - \lambda)^2 = 0 \) implies \(\lambda = 2\).
   - Single eigenvalue \(\lambda = 2\) with multiplicity 2.
   - Equation: \((A - 2I)\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}\), leading to solution \( \begin{bmatrix} 0 \\ x \end{bmatrix} \).
   - Not diagonalizable as only one linearly independent eigenvector is present.

b) **Polynomial with No Eigenvalues**:  
   - \( p_A(\lambda) = \lambda^2 + 25 = 0 \) implies \(\lambda^2 = -25\).
   - Matrix \( A \) does not diagonalize as there are no eigenvalues.
```

---

```markdown
## Calculus and Algebra Study Notes

### Eigenvalues and Eigenvectors

#### Problem c)

- Characteristic Polynomial:  
  \( p_A(\lambda) = (3 - \lambda)^2 - 9 = \lambda^2 - 6\lambda = 0 \rightarrow \lambda = 0 \) or \(\lambda = 6\)

- Matrix \( A \) is diagonalizable because it has two different eigenvalues:  
  \( \lambda_1 = 0 \) and \( \lambda_2 = 6 \).

- **Finding Eigenvectors**:

  - For \(\lambda = 0\):  
    \[
    (A - 0I) \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 3 & 3 \\ 3 & 3 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \Rightarrow y = -x
    \]
    - Eigenvectors of eigenvalue 0 are \(\begin{pmatrix} x \\ -x \end{pmatrix}\) for any real number \( x \).

  - For \(\lambda = 6\):  
    \[
    (A - 6I) \begin{pmatrix} y \\ x \end{pmatrix} = \begin{pmatrix} -3 & 3 \\ 3 & -3 \end{pmatrix} \begin{pmatrix} y \\ x \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix} \Rightarrow y = x
    \]
    - Eigenvectors of eigenvalue 6 are \(\begin{pmatrix} x \\ x \end{pmatrix}\) for any real number \( x \).

- **Diagonalization**:  
  Taking \( P = \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} \) and \( D = \begin{pmatrix} 0 & 0 \\ 0 & 6 \end{pmatrix} \), we have \( D = P^{-1}AP \).

### Matrix Diagonalization

#### Problem 20

a) **Degree of the Polynomial**:  
   - Because \( p_A(\lambda) \) is of degree 4, \( A \in M_{4x4} \).

b) **Using Wolfram Alpha** to factor polynomial:  
   \[
   \lambda^4 - 3\lambda^3 - \lambda^2 + 3\lambda = \lambda(\lambda - 3)(\lambda - 1)(\lambda + 1)
   \]

- **Diagonalizability**:  
  Since all eigenvalues are distinct (0, 3, 1, and -1), matrix \( A \) is diagonalizable.

### Problem 21

Given matrix \( C = \begin{pmatrix} 2 & c \\ -1 & c \end{pmatrix} \), find the eigenvalues:

a) **Characteristic Polynomial**:
   \[
   p_C(\lambda) = (2 - \lambda)(c - \lambda) + c = \lambda^2 - (2+c)\lambda + 3c 
   \]

b) **Eigenvalues of \( C \)**:  
   \[
   \text{Roots of } p_C(\lambda) = 0 \Rightarrow \lambda = \frac{2+c \pm \sqrt{c^2 - 8c + 4}}{2}
   \]

c) **Diagonalizability for Specific Values**:  
   - For \( c = 2 \), \( c^2 - 8c + 4 = -8 < 0 \).
   - \( p_C(\lambda) \) has no real solutions, meaning \( C \) has no real eigenvalues and hence is not diagonalizable.
```

---

```markdown
# Inner Products

## Core Concepts

- **Dot Product Definition**: A matrix defines a dot product if it is symmetric and positive definite.

## Examples and Key Arguments

1. **Example Matrix \( M \)**
   - \( M = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} \)
   - **Symmetry & Positive Definiteness**
     - Symmetrical: Yes
     - \( m_{1,1} = 1 > 0 \)
     - Determinant: \( |M| = 1 > 0 \)
   - **Quadratic Solution**:
     - Given: \( (x_1)M(x_2) = x^2 - 3x + 2 = 0 \)
     - Solution: \( x = \frac{3 \pm \sqrt{9 - 4 \cdot 2}}{2} \Rightarrow x = 1 \) or \( x = 2 \)

2. **Matrix Conditions**
   - **General Matrix \( A \)**
     - Condition: \( |1 \quad a| \\ \quad a \quad b| = b - a^2 > 0 \Rightarrow b > a^2 \)
   - **Specific Matrix Example** with \( b = 3 \)
     - \( A = \begin{pmatrix} 1 & a \\ a & 3 \end{pmatrix} \)
     - Result: Calculation required based on specific \( a \) values.

3. **Symmetry and Definiteness Checks**
   - **Matrix \( \begin{pmatrix} 0 & 1 \\ 0 & 3 \end{pmatrix} \)**
     - Symmetric: No (Does not define a dot product)
   - **Matrix \( M = \begin{pmatrix} 3 & 2 \\ 2 & 2 \end{pmatrix} \)**
     - Symmetric: Yes
     - Definiteness: \( m_{1,1} = 3 > 0 \), \( |M| = 2 > 0 \)

4. **Multi-Dimensional Matrix \( B \)**
   - **Matrix \( B = \begin{pmatrix} a & a & a \\ a & b & a \\ a & a & b \end{pmatrix} \)**
     - Symmetry & Check:
       - \( a = 1, b = 2 \)
       - Symmetric: Yes
       - Positive Definite: Verified by sub-determinants and overall determinant

5. **Dot Product Calculation Using Matrix \( B \)**
   - Given Vectors \( V \) and \( W \)
   - Result: \( V^tBW = \frac{10}{3} \)

6. **Positive Definiteness Check**
   - **Matrix \( A \)**
     - Eigenvalue Check:
     - Characteristic Polynomial \( P_A(\lambda) = |A - \lambda I_3| \)
     - Determinant Calculation
     - Eigenvalues: Solve for roots to determine definiteness
```

---

```markdown
## Calculus and Algebra - Core Concepts and Explanations

### Positive Definite Matrices

- **Definition:** A matrix is positive definite if all its eigenvalues are positive. In such cases, the matrix defines a dot product.

- **Example:** For matrix \( A \), if its eigenvalues \( \lambda_1 \), \( \lambda_2 = \frac{3+\sqrt{5}}{2} \), and \( \lambda_3 = \frac{3-\sqrt{5}}{2} \) are all positive, then \( A \) is positive definite, defining a dot product.

- **Non-Example:** For matrix \( C \), since \(|C| = -26 < 0\), the matrix is not positive definite and does not define a dot product.

### Dot Product Application with Matrix A

- For matrix \( A \), the polynomial form of the dot product for vectors \( V \) and \( W \) is represented as:

  \[
  V^T A W = \begin{bmatrix} v_1 & v_2 & v_3 \end{bmatrix} \begin{bmatrix} 2 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix} \begin{bmatrix} w_1 \\ w_2 \\ w_3 \end{bmatrix}
  \]

- Calculation of dot product:

  \[
  V^T A W = 2v_1w_1 - v_1w_2 - v_2w_1 + v_2w_2 + 2v_3w_3
  \]

- **Example:**

  For vectors \( V=\begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix} \) and \( W=\begin{bmatrix} 0 \\ 2 \\ 2 \end{bmatrix} \):

  \[
  V^T A W = 2 \cdot 1 \cdot 0 - 1 \cdot 2 - 2 \cdot 0 + 2 \cdot 2 + 2(-1) \cdot 2 = -2
  \]

### Standard Dot Product and Norm Calculation

- **Dot Product Formula:**

  \[
  U \cdot V = U^T V 
  \]

- **Norm Calculation:**

  \[
  \| U \| = \sqrt{U^T U}
  \]

- **Example:** For vector \( U = \begin{bmatrix} a \\ a \\ -a \\ -2a \end{bmatrix} \):

  \[
  \| U \| = \sqrt{7a^2} = |a|\sqrt{7}
  \]

- **Example for \( V \):**

  \[
  \| V \| = \sqrt{2a^2 + 2a + 3}
  \]

### Determining Orthogonality

- **Dot Product for Orthogonality:**

  \[
  U \cdot V = U^T V = -a^2 - 2a
  \]

- **Orthogonality Condition:** \( U \cdot V = 0 \)

- **Example:** 

  - For \( a = 0 \), \( U = \begin{bmatrix} 0 \\ 0 \\ 0 \\ 0 \end{bmatrix} \), \( V = \begin{bmatrix} 0 \\ 1 \\ 1 \\ 1 \end{bmatrix} \) are orthogonal.
  - For \( a = -2 \), \( U = \begin{bmatrix} -2 \\ -2 \\ 2 \\ 4 \end{bmatrix} \), \( V = \begin{bmatrix} -2 \\ 1 \\ 1 \\ -1 \end{bmatrix} \) are orthogonal.
```

---

```markdown

# Calculus and Algebra

## Core Concepts

### Dot Product in Matrix Form
- **Matrix Form Operation**: The given operation can be expressed as:
  \[
  X \cdot Y = 3x_1y_1 + 2x_1y_2 + 2x_2y_1 + 2x_2y_2 = X^t 
  \begin{pmatrix} 
  3 & 2 \\
  2 & 2 
  \end{pmatrix}
  Y
  \]
  - **Symmetric Matrix**: \( M = 
  \begin{pmatrix} 
  3 & 2 \\ 
  2 & 2 
  \end{pmatrix}
  \)
    - Symmetric because \( m_{1,2} = m_{2,1} = 2 \)
  - **Positive Definite**: Criteria for positive definite are satisfied since \( m_{1,1} = 3 > 0 \) and \( |M| = 2 > 0 \)
  - Concludes that the operation is a dot product.

### Norm Calculation
- **Norm**: 
  \[
  \|Z\| = \sqrt{Z^t M Z}, 
  \]
  where \( M =
  \begin{pmatrix} 
  3 & 2 \\ 
  2 & 2 
  \end{pmatrix} 
  \)
  - Calculation: 
  \[
  \|Z\| = \sqrt{(a \, -2a)
  \begin{pmatrix} 
  3 & 2 \\ 
  2 & 2 
  \end{pmatrix}
  \begin{pmatrix} 
  a \\ 
  -2a 
  \end{pmatrix}} 
  = \sqrt{3a^2}
  \]
  - To achieve \(\|Z\| = 1\), \(3a^2 = 1\); thus \(a^2 = \frac{1}{3}\)
  - Possible values of \( a \): \(\frac{1}{\sqrt{3}}\) and \(-\frac{1}{\sqrt{3}}\).

## Key Properties and Examples

### Properties of the Dot Product
1. **Distributivity**:
   - \((X-Y) \cdot (X+Y) = X \cdot (X+Y) - Y \cdot (X+Y)\)
   - Simplifies to: \( X \cdot X - Y \cdot Y \) due to commutative property.

2. **Expressions**:
   - \( X \cdot (X+Y) = X \cdot X + X \cdot Y \)
   - \( Y \cdot (X+Y) = Y \cdot X + Y \cdot Y \)

3. **Expression Conclusion**:
   \[ 
   (X-Y) \cdot (X+Y) = \|X\|^2 - \|Y\|^2 
   \]
   - If \(\|X\| = \|Y\|\), \((X-Y) \cdot (X+Y) = 0\).

### Orthogonal Vectors with Symmetric Matrix
- **Vector Orthogonality** (Matrix \( A \)):
  - \( A \) is symmetric and positive definite.
  - Find vectors \( V = 
  \begin{pmatrix} 
  v_1 \\ 
  v_2 \\ 
  v_3 
  \end{pmatrix} 
  \) orthogonal to \( X = 
  \begin{pmatrix} 
  2 \\ 
  5 \\ 
  1 
  \end{pmatrix} 
  \).
  - Calculation: 
  \[
  X^t A V = 0 \Rightarrow
  (2 \, 5 \, 1)
  \begin{pmatrix} 
  5 & -2 & 0 \\ 
  -2 & 1 & 0 \\ 
  0 & 0 & 1 
  \end{pmatrix}
  \begin{pmatrix} 
  v_1 \\ 
  v_2 \\ 
  v_3 
  \end{pmatrix}
  = 0
  \]
  - Equivalent to solving: 
  \[
  (0 \, 1 \, 1)
  \begin{pmatrix} 
  v_1 \\ 
  v_2 \\ 
  v_3 
  \end{pmatrix}
  = 0 \Rightarrow V =
  \begin{pmatrix} 
  v_1 \\ 
  v_2 \\ 
  -v_2 
  \end{pmatrix} 
  \]

## Problem Solving

### Solving Norm Equations
1. **Norm under Defined Dot Product**:
   - \(\|X\|^2 = 2 \to (x \, y)
   \begin{pmatrix} 
   2 & 1 \\ 
   1 & 2 
   \end{pmatrix}
   \begin{pmatrix} 
   x \\ 
   y 
   \end{pmatrix}
   = 2 \Rightarrow 2x^2 + 2xy + 2y^2 = 2\)
   - Simplifies to: \(x^2 + xy + y^2 = 1\)

2. **Standard Dot Product**:
   - \(\|X\|^2 = 1 \to (x \, y)
   \begin{pmatrix} 
   x \\ 
   y 
   \end{pmatrix}
   = x^2 + y^2 = 1\)

3. **Combining Equations**:
   - Resulting in: \(xy = 0\) and \(x^2 + y^2 = 1\)
   - Logical solutions:
     - If \(x = 0\): \(y^2 = 1 \rightarrow X = 
     \begin{pmatrix} 
     0 \\ 
     1 
     \end{pmatrix} 
     \) or \( X = 
     \begin{pmatrix} 
     0 \\ 
     -1 
     \end{pmatrix} 
     \)
     - If \(y = 0\): \(x^2 = 1 \rightarrow X = 
     \begin{pmatrix} 
     1 \\ 
     0 
     \end{pmatrix} 
     \) or \( X =
     \begin{pmatrix} 
     -1 \\ 
     0 
     \end{pmatrix} 
     \)

- **Set of Solutions**: 
  \[
  \left\{
  \begin{pmatrix} 
  0 \\ 
  1 
  \end{pmatrix} ,
  \begin{pmatrix} 
  0 \\ 
  -1 
  \end{pmatrix} ,
  \begin{pmatrix} 
  1 \\ 
  0 
  \end{pmatrix} ,
  \begin{pmatrix} 
  -1 \\ 
  0 
  \end{pmatrix}
  \right\}
  \]

```

---

```markdown
## Calculus and Algebra: Conic Sections

### Problem 32

#### a) General Equation of Conics

The equation for a conic section is given by:  
\[ X^T A X + V^T X + d = 0 \]

Where \( X = \begin{pmatrix} x \\ y \end{pmatrix} \), \( A = \begin{pmatrix} a & \frac{b}{2} \\ \frac{b}{2} & c \end{pmatrix} \), \( V = \begin{pmatrix} d \\ e \\ f \end{pmatrix} \).

The expression can be expanded as:  
\[ ax^2 + bxy + cy^2 + dx + ey + f = 0 \]

#### b) Determinant and Conic Type

Calculate the determinant of the corresponding matrix to determine the type of conic section:

**(i) Hyperbola Example:**

Given matrix: \( \begin{vmatrix} 3 & 0 \\ 0 & -1 \end{vmatrix} = -3 \), which is less than 0.  
Equation: \( 3x^2 + 2x - y^2 = 2 \).

The graph of this equation is a hyperbola.

**(ii) Ellipse Example:**

Given matrix: \( \begin{vmatrix} -2 & 1.5 \\ 1.5 & -6 \end{vmatrix} = 9.75 \), which is greater than 0.  
Equation: \( -2x^2 + 3xy - 6y^2 - 13x + 12y + \pi = 0 \).

The graph of this equation is an ellipse.

#### c) Circle Condition and Equation

For \( a > 0 \) and determinant \(|A| \leq 0\):

Convert the general equation to:  
\[ ax^2 + ay^2 + dx + ey + f = 0 \]

Equates to:  
\[ (x + \frac{d}{2a})^2 + (y + \frac{e}{2a})^2 = \frac{-e^2}{4a^2} + \frac{d^2}{4a} + \frac{f}{a} \]

The circle's parameters:

- Center:  
  \[ x_0 = -\frac{d}{2a}, \quad y_0 = -\frac{e}{2a} \]

- Radius:  
  \[ R = \sqrt{\left(\frac{d}{2a}\right)^2 + \left(\frac{e}{2a}\right)^2 - \frac{f}{a}} \]

Equation of the circle:  
\[ (x - x_0)^2 + (y - y_0)^2 = R^2 \]
```

---

```markdown
## Vector Spaces

### Key Concepts

- The nonnegative condition of the expression:
  \[
  \left(\frac{d}{2a}\right)^2 + \left(\frac{e}{2a}\right)^2 - \frac{f}{a}
  \]
  Ensures the conic is not an empty set.

- **Matrix for Conics**:  
  The matrix defining the conic is:
  \[
  M = \begin{pmatrix} 
  \frac{1}{d_1^2} & 0 \\ 
  0 & \frac{1}{d_2^2} 
  \end{pmatrix} 
  \]
  The determinant \( |M| \) is positive, indicating an ellipse. If \( d_1 = d_2 \), the conic is a circle.

### Proofs and Theorems

33. **Proof of Vector Space Property**:

   - **Objective**: Prove \( X \oplus (-1 \otimes X) = 0_v \).
   - **Steps**:
     - By axiom #6, \( X = 1 \otimes X \).
     - By manipulation: 
       \[
       X \oplus (-1 \otimes X) = (1 \otimes X) \oplus ((-1) \otimes X) = (1 + (-1)) \otimes X = 0 \otimes X = 0_v
       \]
     - Establish a contradiction if \( 0 \otimes X \neq Y \oplus 0_v \), reinforcing the proof.

### Checks for Vector Spaces

34. **Example**:

   - **Real Numbers (\(\mathbb{R}\))**: Principles holding under axioms for vector space.

   - **Rationale for Non-Vector Space**:
     - \(\mathbb{Q}\) over \(\mathbb{R}\) not a vector space as certain elements (like \(\pi\)) are outside \(\mathbb{Q}\).

### Vector Space Axioms

b) **Axiom Verification**:

   1. **Closure under Addition**: \( x, y \in \mathbb{R} \Rightarrow x + y \in \mathbb{R} \)
   2. **Associativity of Addition**: \( x, y, z \in \mathbb{R} \Rightarrow (x + y) + z = x + (y + z) \)
   3. **Existence of Zero Vector**: \( x + 0 = x, \forall x \in \mathbb{R} \)
   4. **Existence of Additive Inverse**: \( \forall x \in \mathbb{R}, \exists -x \in \mathbb{R} \)
   5. **Closure under Scalar Multiplication**: \( x \in \mathbb{R}, 1x = x \)
   6. **Distribution of Scalars over Field Addition**: \( \forall x \in \mathbb{R}, (qr)x = q(rx) \)
   7. **Distribution of Scalars over Vector Addition**: \( (q + r)x = qx + rx \)
   8. **Compatibility of Scalar Multiplication**: \( (q + r)(x + y) = qx + qy + rx + ry \)

### Diagram Explanation

- **Ellipse Equation**: 
  - A plot illustrates the center and radii of a circular conic section.
  - Points and axes are labeled to show relationships between parameters like center and radius.

```

---

```markdown
## Core Concepts and Explanations

The following axioms pertain to operations within a certain vector space \( \mathbb{V} \) and involve operations such as addition and scalar multiplication.

### Axioms

1. **Addition of Vectors:**
   - **Commutativity:** 
     \[
     \left(\frac{a}{b}\right) \oplus \left(\frac{c}{d}\right) = \left(\frac{ad + bc}{bd}\right)
     \]
     Consequently, since \(bd > 0\), \( \left(\frac{ad + bc}{bd}\right) \in \mathbb{V} \).

2. **Associative Property:**
   - **Associativity:**
     \[
     \left(\left(\frac{a}{b}\right) \oplus \left(\frac{c}{d}\right)\right) \oplus \left(\frac{e}{f}\right) = \left(\frac{adf + bcf + bde}{bdf}\right) = \left(\frac{a(df) + b(cf + de)}{b(df)}\right)
     \]
     Which implies: 
     \[
     \left(\frac{a}{b}\right) \oplus \left(\frac{cf + de}{df}\right) = \left(\frac{a}{b}\right) \oplus \left(\left(\frac{c}{d}\right) \oplus \left(\frac{e}{f}\right)\right)
     \]

3. **Identity Element for Addition:**
   - The vector \(0_V = \left(\frac{0}{1}\right) \in \mathbb{V}\) serves as the identity since:
     \[
     \left(\frac{a}{b}\right) \oplus \left(\frac{0}{1}\right) = \left(\frac{a}{b}\right)
     \]

4. **Inverse Element for Addition:**
   - The additive inverse is given by:
     \[
     \left(\frac{-a}{b^2}\right) \in \mathbb{V}, \quad \left(\frac{a}{b}\right) \oplus \left(\frac{-a}{b^2}\right) = \left(\frac{0}{1}\right) = 0\mathbb{V}
     \]

5. **Scalar Multiplication:**
   - Identity element for scalar multiplication:
     \[
     1 \otimes \left(\frac{a}{b}\right) = \left(\frac{a}{b}\right)
     \]
   - General scalar multiplication:
     \[
     k \otimes \left(\frac{a}{b}\right) = \left(\frac{ka}{b^k}\right)
     \]

6. **Associative Property of Scalar Multiplication:**
   \[
   k \otimes (l \otimes \left(\frac{a}{b}\right)) = \left(\frac{kla}{b^{kl}}\right) = kl \otimes \left(\frac{a}{b}\right)
   \]

7. **Distributive Property:**
   \[
   (k \otimes \left(\frac{a}{b}\right)) \oplus (k \otimes \left(\frac{c}{d}\right)) \oplus (l \otimes \left(\frac{a}{b}\right)) \oplus (l \otimes \left(\frac{c}{d}\right)) = (k + l) \otimes \left(\frac{ad + bc}{bd}\right)
   \]

## Problem and Solution

**Subspace Verification:**

Given vectors \(X = \left(\frac{a}{b}{c}\right) \in \mathbb{S}\), where \(b = 2a + 3c\), and \(Y = \left(\frac{d}{e}{f}\right) \in \mathbb{S}\), where \(e = 2d + 3f\). The expression for linear combination \(kX + lY\) is:
\[
kX + lY = \left(\frac{ka + ld}{k(2a + 3c) + l(2d + 3f)}{kc + lf}\right) = \left(\frac{ka + ld}{2(ka + ld) + 3(kc + lf)}{kc + lf}\right)
\]
Hence, \( \mathbb{S} \) is a subspace of \( \mathbb{R}^3 \).
```

---

```markdown
## Calculus and Algebra Study Notes

### Core Concepts and Examples

#### Subspace Properties

- **Subspace of ℝⁿ and ℚⁿ:**
  - If \( \sqrt{2}X \not\in \mathbb{Q}^n \) for any \( X \in \mathbb{Q}^n \), then \( \mathbb{S} \) is not a subspace of \( \mathbb{R}^n \).

- **Matrix Subspace Verification:**
  - Given matrices \( A = \begin{pmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{pmatrix} \in \mathbb{S} \) and \( B = \begin{pmatrix} b_{1,1} & b_{1,2} \\ b_{2,1} & b_{2,2} \end{pmatrix} \in \mathbb{S} \) with the constraint \( a_{1,1} + a_{2,2} = 0 \), if \( k, l \in \mathbb{R} \), then:
    - The combination \( kA + lB = \begin{pmatrix} ka_{1,1} + lb_{1,1} & ka_{1,2} + lb_{1,2} \\ ka_{2,1} + lb_{2,1} & ka_{2,2} + lb_{2,2} \end{pmatrix} \in \mathbb{S} \), as it satisfies:
    \[
    k(a_{1,1} + a_{2,2}) + l(b_{1,1} + b_{2,2}) = 0
    \]
    - Thus, \( \mathbb{S} \) is a subspace of \( \mathcal{M}_{2 \times 2} \).

- **Special Matrix Forms:**
  - \( \mathbb{S} = \left\{ \begin{pmatrix} a & a \\ 0 & 0 \end{pmatrix} \middle| a \in \mathbb{R} \right\} \subset \mathcal{M}_{2 \times 2} \), and since for any \( k, l \in \mathbb{R} \):
    \[
    k\begin{pmatrix} a & a \\ 0 & 0 \end{pmatrix} + l\begin{pmatrix} b & b \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} ka + lb & ka + lb \\ 0 & 0 \end{pmatrix} \in \mathbb{S}
    \]
    - Therefore, \( \mathbb{S} \) is a subspace of \( \mathcal{M}_{2 \times 2} \).

- **Continuous Function Subspace:**
  - For functions \( f, g \in \mathbb{S} \) and scalars \( k, l \in \mathbb{R} \), the sum \( kf + lg \) remains continuous due to their continuity and the linearity of limits, implying \( kf + lg \in \mathbb{S} \).

#### Spanning Sets

- **Span Verification:**
  - Proving \( kX + lY \in \text{span}(\mathcal{S}) \): Given \( X, Y \in \text{span}(\mathcal{S}) \) with \( X = \sum_{i=1}^{m} x_i V_i \) and \( Y = \sum_{i=1}^{m} y_i V_i \), then:
  \[
  kX + lY = \sum_{i=1}^{m} (kx_i + ly_i) V_i
  \]
  - Therefore, \( kX + lY \in \text{span}(\mathcal{S}) \).

### Linear Independence and Basis

- **Determinant for Basis Criteria:**
  - For a matrix \( A = \begin{pmatrix} 1 & 1 & 2 \\ 1 & -1 & 1 \\ 2 & -1 & 1 \end{pmatrix} \):
    - The determinant \( |A| = 3 \neq 0 \) indicates \( \mathcal{A} \) is a basis of \( \mathbb{R}^3 \).

- **Linear Dependence:**
  - For \( B \), with determinant calculation leading to zero, it signifies \( \mathcal{B} \) is not a basis due to linear dependence.

- **Exceeding Vector Count:**
  - If \( \mathcal{C} \) has 4 vectors while in \( \mathbb{R}^3 \), it cannot be a basis.

- **Additional Examples:**
  - Checking matrices \( \begin{pmatrix} 0 & 1 & -1 \\ 3 & 0 & 2 \\ 2 & -1 & 1 \end{pmatrix} \) with a determinant of \( 4 \neq 0 \) indicates \( \mathcal{D} \) forms a basis for \( \mathbb{R}^3 \).

### Diagonal Matrices

- **Diagonal Basis Construction:**
  - For matrices \( M_k \in \mathcal{M}_{n \times n} \) with elements \( m_{i,j} \) as:
    - \( m_{i,j} = 1 \) if \( i = j = k \) and 0 otherwise.
  - The set \( \mathcal{B} = \{ M_1, \ldots, M_n \} \) is linearly independent and spans:
    \[
    \text{span}(\mathcal{B}) = \{ \text{all diagonal } n \times n \text{ matrices} \}
    \]
  - Thus, \( \mathcal{B} \) forms a basis with the dimension being \( n \).
```

---

```markdown
# Calculus and Algebra

## Core Concepts

- Vector Subspaces: A subspace defined by its basis vectors.
- Unique Representation Theorem: Ensures the existence of unique scalars for expressing vectors in terms of a given basis.

## Key Points and Examples

### Vector Subspaces and Bases

a) **Dimension of a Vector Subspace**  
   - Any basis of a vector subspace with dimension 2 must contain 2 vectors.

b) **Spanning Sets and Linear Independence**  
   - Sets 𝒜 and ℬ are linearly independent.
   - Demonstrated that `span(𝒜) = span(ℬ)`, indicating they span the same subspace of dimension 2.

c) **Basis Equivalence**  
   - Due to (b), 𝒜 and ℬ act as bases for the same vector subspace, showcasing the non-uniqueness of bases.

d) **Validity of Bases**  
   - Bases can be right or wrong; prior equivalence does not assure correctness.

### Unique Representation Theorem

- For vector 𝑍 in vector space 𝕍, unique numbers 𝑎 and 𝑏 exist such that:  
  \[
  Z = aX + bY = (a - bk)X + b(Y + kX)
  \]

- **Conclusion**:  
  ℬ′ = {𝑋, 𝑌 + 𝑘𝑋} is also a basis for 𝕍.

### Matrix Spaces

41. **Structure of Matrices in Space 𝕊**  
    - For matrix 𝐴 in 𝕊:  
      \[
      A = (a \ 2b \ -a \ b) = a (1 \ 0 \ -1 \ 0) + b (0 \ 2 \ 0 \ 1)
      \]
    - Basis of 𝕊:  
      \[
      ℬ = \{(1 \ 0 \ -1 \ 0), (0 \ 2 \ 0 \ 1)\}
      \]
    - Dimension:  
      \[
      \text{dim}(𝕊) = 2
      \]

42. **Null Space of a Matrix A, Null(𝐴)**  
    - For any vectors 𝑋, 𝑌 in Null(𝐴) and scalars 𝑘, 𝑙 in 𝕂:  
      \[
      A(kX + lY) = 0ₘ \Rightarrow kX + lY \in \text{Null}(𝐴)
      \]
    - Null(𝐴) is a subspace of ℝⁿ.

### Fundamental Spaces of Matrices

43. **Basis Calculation**

a) **For Matrix 𝐴:**
   
   (i) **Column Space, Col(𝐴):**  
       - \(|𝐴| = 0 \) implies columns are linearly dependent.  
       - Basis:  
         \[
         \{( 1 \ -1)\}
         \]

   (ii) **Row Space, Row(𝐴):**  
        - Since \(𝐴 = 𝐴^T\), Row(𝐴) = Col(𝐴).  
        - Basis:  
          \[
          \{( 1 \ -1)\}
          \]

   (iii) **Null Space, Null(𝐴):**  
         - Defined by:  
           \[
           Null(𝐴) = \{(𝑥 \ 𝑥) | 𝑥 \in ℝ\} = \text{span}\{(1 \ 1)\}
           \]
         - Basis:  
           \[
           \{(1 \ 1)\}
           \]

   (iv) **Left Null Space:**  
        - For 𝐵 in Null(𝐴^T), basis:  
          \[
          \{(1 \ 1)\}
          \]
```

---

```markdown
# Calculus and Algebra Study Notes

## Linear Algebra Concepts

### Basis of Column Space (Col)
- **Matrix B**: 
  - Column space: Col(𝐵) = span{(0, 1, 2), (3, 1, 5)}
  - The vectors are linearly independent as they are not multiples of each other.
  - Basis of Col(𝐵): {(0, 1, 2), (3, 1, 5)}

- **Matrix C**:
  - Col(𝐶) = span{(2, 0, -4), (1, -3, -1)}
  - Basis of Col(𝐶): {(2, 0, -4), (1, -3, -1)}

### Basis of Row Space (Row)
- **Matrix B**: 
  - Transpose: 𝐵ᵀ = (0, 1, 2; 3, 1, 5)
  - Row space: Row(𝐵) = span{(0, 3), (1, 1)}
  - The vectors are linearly independent as they are not multiples of each other.
  - Basis of Row(𝐵): {(0, 3), (1, 1)}

- **Matrix C**:
  - Row(𝐶) = span{(2, -2, 1), (0, 0, -3)}
  - The third row is a linear combination of the other two.
  - Basis of Row(𝐶): {(2, -2, 1), (0, 0, -3)}

### Basis of Null Space (Null)
- **Matrix B**:
  - Null(𝐵): = {0²} because dim(Null(𝐵)) = 𝑛 - dim(Row(𝐵)) = 2 - 2 = 0
  - Basis of Null(𝐵): {0²}

- **Matrix C**:
  - Null(𝐶) = {(𝑥, 𝑦, 𝑧) | 2𝑥−2𝑦+𝑧 = 0, −3𝑧 = 0}
  - Solution: {(𝑥, 𝑦, 𝑧) | 𝑥 = 𝑦 and 𝑧 = 0}
  - Basis of Null(𝐶): {(1, 1, 0)}

### Basis of Left Null Space (Null of Transpose)
- **Matrix B**:
  - Solve 𝐵ᵀ𝑋 = (0, 0) leading to 𝑏 = −2𝑐 and 3𝑎 + 3𝑐 = 0
  - General solution: X = (−𝑐, −2𝑐, 𝑐)
  - Basis of Null(𝐵ᵀ): {(-1, -2, 1)}

- **Matrix C**:
  - Null(𝐶ᵀ) = {(𝑥, 𝑦, 𝑧) | 2𝑥−4𝑧 = 0, 𝑥−3𝑦−𝑧 = 0}
  - Solution: {(𝑥, 𝑦, 𝑧) | 𝑥 = 2𝑧 and 𝑦 = 𝑧/3}
  - Basis of Null(𝐶ᵀ): {(2, 1, 3)}
```

---

```markdown
# Calculus and Algebra

## Core Concepts and Explanations

- Vector solutions and solving linear equations through Gaussian elimination.
- Understanding column space and null space of matrices.
- Application of the Fundamental Theorem of Linear Algebra to identify orthogonal vectors.

## Definitions

- **Column Space (Col)**: Set of all linear combinations of the columns of a matrix.
- **Null Space (Null)**: Set of all solutions to the homogeneous equation \(A\mathbf{x} = \mathbf{0}\).
- **Orthogonal Vectors**: Two vectors are orthogonal if their dot product is zero.

## Formulas and Their Meanings

1. **Solving Vector Equation**: Given bases of the column space and null space, express a vector as a sum of components from these bases.

   \[
   \mathbf{Y_C} = x\begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix} + y\begin{pmatrix} 3 \\ 1 \\ 5 \end{pmatrix}, \quad \mathbf{Y_L} = z\begin{pmatrix} -1 \\ -2 \\ 1 \end{pmatrix}
   \]

   Solve for \(x, y, z\) such that:

   \[
   x\begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix} + y\begin{pmatrix} 3 \\ 1 \\ 5 \end{pmatrix} + z\begin{pmatrix} -1 \\ -2 \\ 1 \end{pmatrix} = \begin{pmatrix} 3 \\ -5 \\ 11 \end{pmatrix}
   \]

2. **Gaussian Elimination**: Used to solve linear equations in matrix form:

   \[
   \begin{bmatrix} 0 & 3 & -1 \\ 1 & 1 & -2 \\ 2 & 5 & 1 \end{bmatrix} 
   \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 3 \\ -5 \\ 11 \end{bmatrix}
   \]

   Resulting in:

   - \(z=3\), \(y=2\), \(x=-1\).

3. **Orthogonality and Null Space**:
   - Fundamental Theorem of Linear Algebra implies for vector \(\mathbf{X} \in \text{Null}(A)\):

     \[
     \mathbf{X} = \begin{pmatrix} a \\ b \\ 3a \end{pmatrix} \quad \text{for any} \, a,b \in \mathbb{R}
     \]

     Therefore, \(\text{Null}(A) = \text{span}\left\{\begin{pmatrix} 1 \\ 0 \\ 3 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\right\}\).

## Examples and Key Arguments

1. **Example of Solving with Gaussian Elimination**:
   - Given:

     \[
     \left(\begin{array}{ccc|c}
     0 & 3 & -1 & 3 \\
     1 & 1 & -2 & -5 \\
     2 & 5 & 1 & 11 \\
     \end{array}\right)
     \]

     Through row transformations, we find the solution:

     - \(z=3\), \(y=2\), \(x=-1\).

     - \(\mathbf{Y_C} = -1\begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix} + 2\begin{pmatrix} 3 \\ 1 \\ 5 \end{pmatrix} = \begin{pmatrix} 6 \\ 1 \\ 8 \end{pmatrix}\)
     - \(\mathbf{Y_L} = 3\begin{pmatrix} -1 \\ -2 \\ 1 \end{pmatrix} = \begin{pmatrix} -3 \\ -6 \\ 3 \end{pmatrix}\)

2. **Basis for Null Space of A**:
   - Given the matrix \(A\) and expressing it as:

     \[
     A = \begin{pmatrix} 3a & 3b & 3c \\ -2a & -2b & -2c \\ 0 & 0 & 0 \\ -a & -b & -c \end{pmatrix}
     \]

   - Depending on non-zero criteria of \(a, b, c\), the basis for \(\text{Null}(A)\) changes:

     - If \(a \neq 0\): \(\left\{\begin{pmatrix} -\frac{b}{a} \\ 1 \\ 0 \end{pmatrix}, \begin{pmatrix} -\frac{c}{a} \\ 0 \\ 1 \end{pmatrix}\right\}\)
     - If \(b \neq 0\): \(\left\{\begin{pmatrix} 1 \\ -\frac{a}{b} \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ -\frac{c}{b} \\ 1 \end{pmatrix}\right\}\)
     - If \(c \neq 0\): \(\left\{\begin{pmatrix} 1 \\ 0 \\ -\frac{a}{c} \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ -\frac{b}{c} \end{pmatrix}\right\}\)
```

---

```markdown
# Core Concepts in Calculus and Algebra

## Orthogonality and Orthogonal Complements

47. **Orthogonality of Null and Column Spaces**

- If \( X \in \text{Null}(A^T) \), then \( A^T X = 0 \).
- If \( Y \in \text{Col}(A) \), there exists \( Z \in \mathbb{R}^n \) such that \( AZ = Y \).
- Transposing gives \( Z^T A^T = Y^T \Rightarrow Z^T A^T X = Y^T X = Y \cdot X \).
- Since \( Z^T A^T X = 0 \), because \( X \in \text{Null}(A^T) \), \( X \cdot Y = 0 \), showing \( X \) is orthogonal to \( Y \).

## True/False Statements about Orthogonality and Bases

48. 

- **(a) Statement:** False. 
  - Counterexample: \( (1, 2, -2) \cdot (-1, 1, 2) = -3 \neq 0 \) (vectors are not orthogonal).

- **(b) Statement:** True.
  - The set \(\left\{\frac{1}{\sqrt{5}}(1, 2, 0), \frac{1}{\sqrt{5}}(2, -1, 0), (0, 0, 1)\right\}\) is orthogonal and has norm 1 for each vector. Therefore, it is an orthonormal basis for \(\mathbb{R}^3\).

- **(c) Statement:** False.
  - Counterexample: \(\{(1, 0), (1, 1)\}\) is linearly independent but \((1, 0) \cdot (1, 1) = 1 \neq 0\) (not orthogonal).

- **(d) Statement:** True.
  - \(\mathbb{S} \cap \mathbb{S}^\perp = \{0_n\}\), depicting the orthogonality property.

## Basis and Orthonormal Sets

49. 

- **(a) Calculation of Norms:**

  - \(\|X\| = \sqrt{(2, -1, 1, -3) \cdot (2, -1, 1, -3)} = \sqrt{15}\)
  - \(\|Y\| = \sqrt{(1, 0, -2, 0) \cdot (1, 0, -2, 0)} = \sqrt{5}\)

  - The associated orthonormal set is \(\{ \hat{X}, \hat{Y} \} = \left\{\frac{1}{\sqrt{15}}X, \frac{1}{\sqrt{5}}Y\right\}\).

- **(b) Basis for Span:**

  - The set \(\left\{\frac{1}{\sqrt{15}}(2, -1, 1, -3), \frac{1}{\sqrt{5}}(1, 0, -2, 0)\right\}\) is a basis for \(\text{span}(\{X, Y\}) = \text{span}(\{\hat{X}, \hat{Y}\})\).

- **(c) Specific Calculations:**

  - \( U = \left(\frac{1}{\sqrt{15}}(2, -1, 1, -3) \cdot (1, -2, 8, -6)\right) \hat{X} + \left(\frac{1}{\sqrt{5}}(1, 0, -2, 0) \cdot (1, -2, 8, -6)\right) \hat{Y} = 2\sqrt{15} \hat{X} - 3\sqrt{5} \hat{Y} \).
```

---

```markdown
## Core Concepts in Calculus and Algebra

### Orthogonal Complements and Null Spaces

- **Null Space (Null(𝐴))**: The set of all vectors 𝑋 that satisfy 𝐴𝑋 = 0.
- **Orthogonal Complement of Row(𝐴)**: Null(𝐴), and is spanned by the vectors orthogonal to the rows of 𝐴.

#### Example: Finding Null(𝐴)
- Given: Row(𝐴) = span({(1, 0, -1)})
- Thus, Null(𝐴) = span{(1, 0, 1), (0, 1, 0)}.
- The orthonormal basis:  { \(\frac{1}{\sqrt{2}}(1, 0, 1)\), (0, 1, 0) }

#### Approximation Theorem
- The vector in Null(𝐴) closest to 𝑋 is calculated using:
  - \( \text{proj}_{\text{Null(𝐴)}}(𝑋) = \left(\frac{1}{\sqrt{2}}(1, 0, 1) \cdot (0, 1, 2)\right)\frac{1}{\sqrt{2}}(1, 0, 1) + \left((0, 1, 0) \cdot (0, 1, 2)\right)(0, 1, 0) = (1, 1, 1) \)

### Linear Regression and Fitting Polynomial

#### Example 1: Line of Best Fit
- Given matrix 𝑋 and vector 𝑌:
  - \( 𝑋 = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \end{bmatrix} \)
  - \( 𝑌 = \begin{bmatrix} 0 \\ 2 \\ 5 \end{bmatrix} \)
- Calculating 𝑋ᵀ𝑋 and 𝑋ᵀ𝑌:
  - \( 𝑋ᵀ𝑋 = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix} \)
  - \( 𝑋ᵀ𝑌 = \begin{bmatrix} 7 \\ 5 \end{bmatrix} \)
- The normal system of equations:
  - \( \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} 𝑎 \\ 𝑏 \end{bmatrix} = \begin{bmatrix} 7 \\ 5 \end{bmatrix} \)
- Solution:
  - \( 𝑎 = \frac{7}{3}, 𝑏 = \frac{5}{2} \)
- Resulting line of best fit: \( 𝑓(𝑥) = \frac{7}{3} + \frac{5}{2}𝑥 \)

#### Example 2: Fitting a Quadratic Polynomial
- Matrices 𝑋 and 𝑌:
  - \( 𝑋 = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 2 & 4 \\ 1 & 3 & 9 \end{bmatrix} \)
  - \( 𝑌 = \begin{bmatrix} 0 \\ 4 \\ 3 \\ -1 \end{bmatrix} \)
- Calculating 𝑋ᵀ𝑋 and 𝑋ᵀ𝑌:
  - \( 𝑋ᵀ𝑋 = \begin{bmatrix} 4 & 8 & 18 \\ 8 & 18 & 44 \\ 18 & 44 & 114 \end{bmatrix} \)
  - \( 𝑋ᵀ𝑌 = \begin{bmatrix} 6 \\ 11 \\ 19 \end{bmatrix} \)
```

---

```markdown
## Calculus and Algebra Study Notes

### Solutions to Linear Systems and Best Fit Models

#### Core Concepts

- **Normal Equation for Linear Regression**: To find the best fit line or curve through a given set of data points, we use the normal equations derived from minimizing the sum of squared residuals. The general form is:
  \[
  X^TXA = X^TY
  \]

#### Formulas and Their Meaning

- **Best Fit Parabola**: For quadratic regression, solving the system:
  \[
  \begin{bmatrix}
  4 & 8 & 18 \\
  8 & 18 & 44 \\
  18 & 44 & 114
  \end{bmatrix}
  \begin{bmatrix}
  a \\
  b \\
  c
  \end{bmatrix}
  =
  \begin{bmatrix}
  6 \\
  11 \\
  19
  \end{bmatrix}
  \]
  Results in a parabola of best fit \( f(x) = -\frac{23}{2} + \frac{31}{2}x - 4x^2 \).

- **Linear Model Example**: Given \( X \) and \( Y \):
  \[
  X = \begin{bmatrix}
  1 & 0.9 \\
  1 & 1.6 \\
  1 & 2.8 \\
  1 & 4.5
  \end{bmatrix}, \quad Y = \begin{bmatrix}
  310 \\
  269 \\
  224 \\
  175
  \end{bmatrix}
  \]
  Solving using \( X^TXA = X^TY \) gives:
  \[
  a = \frac{99517}{298}, \quad b = -\frac{5440}{291}
  \]
  Line of best fit: 
  \[
  f(x) = \frac{99517}{298} - \frac{5440}{291}x
  \]

- **Quadratic Model Example**: Solve for:
  \[
  X = \begin{bmatrix}
  1 & 0.9 & 0.9^2 \\
  1 & 1.6 & 1.6^2 \\
  1 & 2.8 & 2.8^2 \\
  1 & 4.5 & 4.5^2
  \end{bmatrix}, \quad Y = \begin{bmatrix}
  310 \\
  269 \\
  224 \\
  175
  \end{bmatrix}
  \]
  Resulting parabola of best fit:
  \[
  f(x) \approx 361.94 - 64.094x + 5.0337x^2
  \]

#### Examples

- **Charge Calculation**: Using the linear model, the charge for a property at 3.2 km from the center is:
  \[
  f(3.2) \approx 217.13 \text{ EUR}
  \]
  Using the quadratic model:
  \[
  f(3.2) = 208.38 \text{ EUR}
  \]

#### Key Arguments

- **Linear and Quadratic Models**: The choice between a linear and quadratic model depends on data fitting accuracy. The quadratic model generally provides a better fit for nonlinear trends.

### Orthogonality and Basis

#### Definitions and Key Arguments

- **Orthogonal Vectors**: Two vectors \( \mathbf{u} \) and \( \mathbf{v} \) are orthogonal if their dot product is zero: \( \mathbf{u} \cdot \mathbf{v} = 0 \).

- **Basis and Orthogonality**:
  - True: Example calculations affirm orthogonality in vectors \( \mathbf{u} \cdot \mathbf{v} = 0 \).
  - False: Vectors not normalized but still form a basis if they are linearly independent.
  - True: If \( Y \) is orthogonal to every vector in \( S \), then \( Y \) is part of the orthogonal complement \( S^\perp \).
  - False: A zero-dimensional orthogonal complement contains only the zero vector.

```

---

```markdown
## Calculus and Algebra

### Orthonormal Basis for ℝ³
- **Vectors and Norms:**
  - ‖𝑋‖ = √3
  - ‖𝑌‖ = √2
  - ‖𝑍‖ = √6

- **Orthonormal Set:**
  \[
  \{𝑋̂, 𝑌̂, 𝑍̂\} = \left\{\frac{1}{\sqrt{3}}𝑋, \frac{1}{\sqrt{2}}𝑌, \frac{1}{\sqrt{6}}𝑍\right\} = \left\{\frac{1}{\sqrt{3}}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}, \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \frac{1}{\sqrt{6}}\begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix}\right\}
  \]

- **Basis Property:**
  - The set is a basis for ℝ³ as the vectors are linearly independent and span ℝ³.

### Linear Combinations
- **Combination for 𝑈:**
  \[
  𝑈 = \left(\frac{1}{\sqrt{3}}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}\cdot\begin{pmatrix} -1 \\ 3 \\ 3 \end{pmatrix}\right)𝑋̂ + \left(\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}\cdot\begin{pmatrix} -1 \\ 3 \\ 3 \end{pmatrix}\right)𝑌̂ + \left(\frac{1}{\sqrt{6}}\begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix}\cdot\begin{pmatrix} -1 \\ 3 \\ 3 \end{pmatrix}\right)𝑍̂ 
  = \frac{5}{\sqrt{3}}𝑋̂ - \frac{4}{\sqrt{2}}𝑌̂ - \frac{4}{\sqrt{6}}𝑍̂
  \]

- **Combination for 𝑉:**
  \[
  𝑉 = \left(\frac{1}{\sqrt{3}}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}\cdot\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\right)𝑋̂ + \left(\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}\cdot\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\right)𝑌̂ + \left(\frac{1}{\sqrt{6}}\begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix}\cdot\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\right)𝑍̂ 
  = \frac{1}{\sqrt{3}}𝑋̂ - \frac{2}{\sqrt{6}}𝑍̂
  \]

### Polynomial Fitting
- **Quadratic Fit:**
  - **Matrices:**
    \[
    𝑋 = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 3 & 9 \end{pmatrix}, \quad 𝑌 = \begin{pmatrix} 3 \\ -1 \\ 1 \\ 5 \end{pmatrix}
    \]
    \[
    𝑋^𝑇 = \begin{pmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 3 \\ 0 & 1 & 4 & 9 \end{pmatrix}
    \]
  - **Normal Equations:**
    \[
    𝑋^𝑇𝑋 = \begin{pmatrix} 4 & 6 & 14 \\ 6 & 14 & 36 \\ 14 & 36 & 98 \end{pmatrix}, \quad 𝑋^𝑇𝑌 = \begin{pmatrix} 8 \\ 16 \\ 48 \end{pmatrix}
    \]
  - **Solution:**
    - Using Gaussian elimination, find \(𝐴 = \begin{pmatrix} \frac{14}{5} \\ -\frac{26}{5} \\ 2 \end{pmatrix}\)
  - **Parabola of Best Fit:**
    \[
    𝑓(𝑥) = \frac{14}{5} - \frac{26}{5}𝑥 + 2𝑥^2
    \]

- **Cubic Fit:**
  - **Matrices:**
    \[
    𝑋 = \begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 4 & 8 \\ 1 & 3 & 9 & 27 \\ 1 & 4 & 16 & 64 \end{pmatrix}, \quad 𝑌 = \begin{pmatrix} -5 \\ 0 \\ 2 \\ -1 \end{pmatrix}
    \]
  - **Solution:**
    - Using a solver, find \(𝐴 = \begin{pmatrix} -11 \\ \frac{35}{6} \\ \frac{1}{2} \\ -\frac{1}{3} \end{pmatrix}\)
  - **Cubic of Best Fit:**
    \[
    𝑓(𝑥) = -11 + \frac{35}{6}𝑥 + \frac{1}{2}𝑥^2 - \frac{1}{3}𝑥^3
    \]
```
