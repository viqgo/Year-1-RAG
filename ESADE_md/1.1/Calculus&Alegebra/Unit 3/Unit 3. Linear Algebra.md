# Unit 3. Linear Algebra

```markdown
# Calculus and Algebra  
## Unit 3. Linear Algebra  

### Core Concepts and Explanations

- **Linear Algebra**: 
  - The branch of mathematics concerning linear equations, linear functions, and their representations through matrices and vector spaces.

### Definitions

- **Vector**: 
  - An element of a vector space, often represented as an array of numbers, which has both magnitude and direction.
  
- **Matrix**:
  - A rectangular array of numbers or expressions arranged in rows and columns that represents a linear transformation.

- **Linear Transformation**:
  - A mapping between two vector spaces that preserves vector addition and scalar multiplication.

### Formulas and Their Meaning

- **Equation of a Line**: 
  - \( y = mx + b \)
  - Represents a straight line with slope \( m \) and \( y \)-intercept \( b \).

- **Dot Product**:
  - \( \mathbf{a} \cdot \mathbf{b} = a_1b_1 + a_2b_2 + \dots + a_nb_n \)
  - Represents the product of the magnitudes of two vectors and the cosine of the angle between them.

- **Matrix Multiplication**:
  - \( C = AB \)
  - Where \( C[i][j] = \sum_{k} A[i][k] \times B[k][j] \), illustrating multiplication of rows by columns.

### Examples

- **Solving Systems of Linear Equations**:
  - Use matrix representations to express and solve systems, such as:
    \[
    \begin{align*}
    2x + 3y &= 5 \\
    4x - y &= 6
    \end{align*}
    \]
  - Can be represented as \( AX = B \) where \( A \) is the matrix of coefficients, \( X \) the vector of variables, and \( B \) the vector of solutions.

### Key Arguments or Reasoning

- **Vector Spaces**:
  - Abstract structures allowing vector addition and scalar multiplication.
  - Subspaces, bases, and dimensions play crucial roles in understanding vector spaces.

### Detailed Descriptions of Graphs, Charts, or Diagrams

- **Graph of a Linear Function**:
  - A straight line depicting the relationship characterized by \( y = mx + b \).
  - The slope \( m \) determines the inclination, while \( b \) dictates the intercept on the \( y \)-axis.

- **Matrix Representation**:
  - Rows represent different equations or transformations; columns view the influence of individual variables.

### Summary

Linear Algebra serves as a foundational tool in mathematics, focusing on concepts like vectors, matrices, and transformations. It provides essential techniques for solving equations, understanding geometric interpretations, and applying mathematical reasoning to practical problems.
```

---

```markdown
# Contents

## 01. Introduction to matrices
- **Definition**
  - Description of matrices and their applications.
- **Matrix operations**
  - Explains addition, subtraction, and multiplication of matrices.
- **Systems of linear equations**
  - How matrices are used to solve these systems.

## 02. Matrix diagonalization
- **Linear independence**
  - Definition and significance of linearly independent vectors.
- **Eigenvectors and eigenvalues**
  - Explanation of how eigenvectors and eigenvalues are determined and their importance in diagonalization.

## 03. Inner products
- **Definition**
  - Introduction to the concept of inner products.
- **Generalization to quadratic forms**
  - How inner products extend to quadratic forms and their uses.

## 04. Vector spaces
- **Definition**
  - Introduction to vector spaces and their components.
- **Vector subspace**
  - Explanation of what makes a subspace within a vector space.
- **Basis**
  - The concept of basis vectors and how they form a vector space.
- **Linear functions**
  - Understanding linearity and its applications within vector spaces.
- **Matrices again**
  - Reintroduction of matrices in the context of vector spaces.
- **Fundamental subspaces**
  - The role fundamental subspaces play in linear algebra.
- **Projections**
  - How projections work in vector spaces and their practical uses.
- **Algebra & Calculus**
  - How algebra and calculus integrate within the study of vector spaces.
```

---

```markdown
# 01 Introduction to Matrices

### Key Figures:
- **James Joseph Sylvester (1814-1897)**
- **Arthur Cayley (1821-1895)**

### Overview:
Understanding the basics of matrices is key to many areas in mathematics and applied sciences. Matrices are essential in various calculations and data manipulation processes.

### Core Concepts:

#### Definition of a Matrix:
- A **matrix** is an arrangement of numbers in rows and columns.
- Matrices are denoted by uppercase letters and the dimensions are given as `m x n` where `m` is the number of rows and `n` is the number of columns.

#### Matrix Representation:
- An example of a 2x3 matrix:
  
  \[
  A = \begin{bmatrix}
  a_{11} & a_{12} & a_{13} \\
  a_{21} & a_{22} & a_{23}
  \end{bmatrix}
  \]

#### Operations on Matrices:
- **Addition:** Matrices can be added if they are of the same dimension by adding corresponding elements.
- **Multiplication:** Matrices can be multiplied if the number of columns in the first matrix equals the number of rows in the second matrix.

#### Special Types of Matrices:
- **Square Matrix:** A matrix with the same number of rows and columns (`n x n`).
- **Identity Matrix (I):** A square matrix with ones on the diagonal and zeros elsewhere.
  
  \[
  I = \begin{bmatrix}
  1 & 0 & 0 \\
  0 & 1 & 0 \\
  0 & 0 & 1
  \end{bmatrix}
  \]

- **Zero Matrix:** A matrix where all elements are zero.

### Historical Context:
- Matrices have been utilized in mathematics since ancient times, but prominent development occurred through the works of Sylvester and Cayley.
- Sylvester introduced the term **matrix**.
- Cayley contributed significantly to matrix theory, especially in the area of matrix algebra.

### Applications:
- Matrices are crucial in solving systems of linear equations.
- They are used in computer graphics to perform linear transformations.
- In statistics, matrices represent data sets and transformations needed in various algorithms.

### Summary:
Matrices provide a fundamental structure for mathematical formulations across various disciplines. Mastery of matrix operations and concepts is critical for advanced studies in mathematics, engineering, physics, and computer science.
```

---

```markdown
# 01. Introduction to Matrices

## Key Concepts

- **Data Representation**: Data is often represented in tables of numbers. These tables can be used effectively to organize and manipulate data.

- **Matrix Definition**: A matrix is a table of real numbers treated as a single mathematical object. In mathematics, matrices allow for compact and versatile representation of numerical data, enabling easy manipulation through operations like addition, multiplication, and transformation.

- **Linear Algebra**: This branch of mathematics focuses on matrix operations and their applications. Linear algebra is fundamental in various fields, including computer science, engineering, and economics.

## Example

### Amazon Net Sales (in bn USD)

|   | 2020 | 2021  | 2022  | 2023  | 2024  |
|---|------|-------|-------|-------|-------|
| **Q1** | 75.5 | 108.5 | 116.4 | 127.4 | 143.3 |
| **Q2** | 88.9 | 113.1 | 121.2 | 134.4 | 148.0 |
| **Q3** | 96.2 | 110.8 | 127.1 | 143.1 | 158.9 |
| **Q4** | 125.6 | 137.4 | 149.2 | 170.0 | 187.8 |

This dataset is represented as a matrix `A`, showcasing quarterly net sales data for a given company over multiple years. It illustrates how a matrix can compactly encapsulate and display structured data.

## Objectives

- **Define Matrices**: Understand the basic structure and the representation of data in matrix form.

- **Apply Matrix Operations**: Learn how to perform and apply various operations on matrices, crucial for solving mathematical problems in linear algebra.
```

---

```markdown
# 01. Introduction to Matrices

## Definition

- A **matrix** is a collection of real numbers organized into rows and columns.
- A matrix \( A \) of dimension \( m \times n \) is one with \( m \) rows and \( n \) columns and has the following general form:

  \[
  A = 
  \begin{pmatrix}
  a_{1,1} & a_{1,2} & \cdots & a_{1,n} \\
  a_{2,1} & a_{2,2} & \cdots & a_{2,n} \\
  \vdots  & \vdots  & \ddots & \vdots  \\
  a_{m,1} & a_{m,2} & \cdots & a_{m,n}
  \end{pmatrix}
  \]

## Note

- The element of the matrix \( A \) in the \( i^{th} \) row and the \( j^{th} \) column is denoted \( a_{i,j} \), and is a real number \((a_{i,j} \in \mathbb{R})\).
- The set of all \( m \times n \) matrices is denoted \( \mathbb{M}_{m \times n} \), so we write \( A \in \mathbb{M}_{m \times n} \).
```

---

```markdown
# 01. Introduction to Matrices

## Example

- **Amazon’s net quarterly sales (2020-2024), in bn USD, can be written as a matrix:**  
  \( A \in \mathcal{M}_{4 \times 5} \)

### Amazon Net Sales Matrix
- **Matrix Representation (in bn USD):**

  |       | 2020 | 2021 | 2022 | 2023 | 2024 |
  |-------|------|------|------|------|------|
  | **Q1** | 75.5 | 108.5 | 116.4 | 127.4 | 143.3 |
  | **Q2** | 88.9 | 113.1 | 121.2 | 134.4 | 148.0 |
  | **Q3** | 96.2 | 110.8 | 127.1 | 143.1 | 158.9 |
  | **Q4** | 125.6 | 137.4 | 149.2 | 170.0 | 187.8 |

### Matrix Details
- **Matrix Size:**  
  This is a \(4 \times 5\) matrix.

- **Element Notation:**  
  The element \(a_{i,j}\) represents the net sales, in bn USD, in the \(i^{th}\) quarter of the year \(2019 + j\).

- **Examples:**
  - \(a_{1,3} = 116.4\):  
    Represents the net sales in **Q1 2022** in bn USD.
    
  - \(a_{3,4} = 143.1\):  
    Represents the net sales in **Q3 2023** in bn USD.
```

---

```markdown
# 01. Introduction to Matrices

## Types of Matrices

### Square Matrix
- **Definition**: A matrix where the number of rows equals the number of columns, denoted as \( m = n \).

### Symmetric Matrix
- **Definition**: A square matrix such that \( a_{i,j} = a_{j,i}, \forall i, j \).

### Diagonal Matrix
- **Definition**: A square matrix where all the off-diagonal elements are 0.

### Identity Matrix of Order \( n \)
- **Definition**: A diagonal matrix whose \( n \) diagonal elements are all equal to 1.

## Examples

1. **Square Matrix Example**
   \[
   \begin{pmatrix}
   1 & 3 & 1 \\
   2 & -1 & -1 \\
   0 & -4 & 7
   \end{pmatrix}
   \]

2. **Symmetric Matrix Example**
   \[
   \begin{pmatrix}
   0 & 3 & -1 \\
   3 & -1 & 4 \\
   -1 & 4 & 7
   \end{pmatrix}
   \]

3. **Diagonal Matrix Example**
   \[
   \begin{pmatrix}
   1 & 0 & 0 \\
   0 & -1 & 0 \\
   0 & 0 & 7
   \end{pmatrix}
   \]

4. **Identity Matrix Example**
   - Order 3:
     \[
     I_3 = \begin{pmatrix}
     1 & 0 & 0 \\
     0 & 1 & 0 \\
     0 & 0 & 1
     \end{pmatrix}
     \]
   - General form:
     \[
     I_n = \begin{pmatrix}
     1 & 0 & \cdots & 0 \\
     0 & 1 & \cdots & 0 \\
     \vdots & \vdots & \ddots & \vdots \\
     0 & 0 & \cdots & 1
     \end{pmatrix}
     \]
```

---

```markdown
# 01. Introduction to Matrices

## Types of Matrices

- **Column Vector**: A matrix with only one column.

- **Row Vector**: A matrix with only one row.

- **Zero or Null Matrix**: All the elements of the matrix are 0.

- **Upper (Lower) Triangular Matrix**: The only non-null elements can be found on the diagonal or above (below) it.

## Examples

1. **Column Vector Example**:
   \[
   \begin{pmatrix}
   -3 \\
   4
   \end{pmatrix}
   \]

2. **Row Vector Example**:
   \[
   \begin{pmatrix}
   5 & 0 & -1
   \end{pmatrix}
   \]

3. **Zero or Null Matrix Examples**:
   - \(0_3 = (0\ 0\ 0)\)
   - \(0_{3 \times 3} = \begin{pmatrix}
   0 & 0 & 0 \\
   0 & 0 & 0 \\
   0 & 0 & 0
   \end{pmatrix}\)

4. **Upper Triangular Matrix Example**:
   \[
   \begin{pmatrix}
   2 & 0 & -\frac{1}{4} \\
   0 & 3 & 1 \\
   0 & 0 & -2
   \end{pmatrix}
   \]

5. **Lower Triangular Matrix Example**:
   \[
   \begin{pmatrix}
   -1 & 0 & 0 \\
   -5 & -\frac{1}{2} & 0 \\
   \pi & \sqrt{2} & 8.2
   \end{pmatrix}
   \]
```

---

```markdown
# 01. Introduction to Matrices

## Exercise

### Write down the following:

1. **A square matrix \( A \) with three columns**, such that \( a_{i,j} = ij \) for all \( i \) and \( j \).

   - **Is \( A \) symmetric?**
     - To determine if \( A \) is symmetric, check if \( a_{i,j} = a_{j,i} \) for all \( i \) and \( j \).
     - For the given matrix, consider \( A = \begin{bmatrix} 1\cdot1 & 1\cdot2 & 1\cdot3 \\ 2\cdot1 & 2\cdot2 & 2\cdot3 \\ 3\cdot1 & 3\cdot2 & 3\cdot3 \end{bmatrix} \).
     - Check symmetry:
       - \( a_{1,2} = 2 \) but \( a_{2,1} = 2 \)
       - \( a_{1,3} = 3 \) and \( a_{3,1} = 3 \)
     - Since \( a_{i,j} = a_{j,i} \) for all \( i \) and \( j \), matrix \( A \) is symmetric.

2. **A diagonal matrix \( B \in \mathcal{M}_{4 \times 4} \) such that \( b_{i,i} = \sqrt{i} \) for all \( i \).**

   - **Diagonal Matrix:**
     - A matrix with non-zero elements only on its main diagonal.
     - Example: \( B = \begin{bmatrix} \sqrt{1} & 0 & 0 & 0 \\ 0 & \sqrt{2} & 0 & 0 \\ 0 & 0 & \sqrt{3} & 0 \\ 0 & 0 & 0 & \sqrt{4} \end{bmatrix} \).

3. **A row vector \( C \in \mathcal{M}_{1 \times 6} \) such that:**
   - \( c_{1,1} = 0 \)
   - \( c_{1,2} = 1 \)
   - \( c_{1,j} = c_{1,j-2} + c_{1,j-1} \) for \( \forall j \geq 3 \).

   - **Constructing Vector \( C \):**
     - Start with initial values: \( c_{1,1} = 0 \), \( c_{1,2} = 1 \).
     - For \( j = 3 \): \( c_{1,3} = c_{1,1} + c_{1,2} = 0 + 1 = 1 \).
     - For \( j = 4 \): \( c_{1,4} = c_{1,2} + c_{1,3} = 1 + 1 = 2 \).
     - For \( j = 5 \): \( c_{1,5} = c_{1,3} + c_{1,4} = 1 + 2 = 3 \).
     - For \( j = 6 \): \( c_{1,6} = c_{1,4} + c_{1,5} = 2 + 3 = 5 \).
     - Resulting vector: \( C = \begin{bmatrix} 0 & 1 & 1 & 2 & 3 & 5 \end{bmatrix} \).

---
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Operations

- **Transpose**:
  - For a matrix \( A \in \mathcal{M}_{n \times m} \), the transpose \( A^T \) is defined as:
    \[
    (a^T)_{i,j} = a_{j,i}
    \]
  - This means that the rows and columns of the matrix are switched.

- **Sum**:
  - For matrices \( A, B \in \mathcal{M}_{n \times m} \), their sum is a matrix in \( \mathcal{M}_{n \times m} \) defined as:
    \[
    (A + B)_{i,j} = a_{i,j} + b_{i,j}
    \]

- **Product with a Scalar**:
  - For a scalar \( k \in \mathbb{R} \) and a matrix \( A \in \mathcal{M}_{n \times m} \), the product is a matrix in \( \mathcal{M}_{n \times m} \) defined as:
    \[
    (kA)_{i,j} = ka_{i,j}
    \]

## Properties

- **Double Transpose**:
  \[
  (A^T)^T = A
  \]
  - The transpose of the transpose of a matrix is the original matrix.

- **Symmetric Matrix**:
  - A matrix \( A \) is symmetric if and only if:
    \[
    A = A^T
    \]

- **Transpose of a Sum**:
  \[
  (A + B)^T = A^T + B^T
  \]
  - The transpose of the sum of two matrices is equal to the sum of their transposes.

- **Transpose of a Scalar Product**:
  \[
  (kA)^T = k(A^T)
  \]
  - The transpose of a scalar multiplied by a matrix is the scalar multiplied by the transpose of the matrix.
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Exercise

- **Revenues and Costs Overview:**
  - Product 1 Revenues (5 days): 30, 50, 40, 60, 60 €
  - Product 1 Costs: 10, 20, 10, 20, 20 €
  - Product 2 Revenues: 60, 100, 80, 80, 100 €
  - Product 2 Costs: 20, 40, 30, 30, 40 €

### Tasks

1. **Matrix Definitions:**
   - Define **Matrix R**:
     - `rᵢⱼ` represents the revenue of the *i-th product* on the *j-th day*.
   - Define **Matrix C**:
     - `cᵢⱼ` represents the cost of the *i-th product* on the *j-th day*.

2. **Determine Numerical Values:**
   - Calculate the following using matrices **R** and **C**:

   - **Cost and Revenue Analysis:**
     - Cost of the 1<sup>st</sup> product on Thursday:
       - From Matrix C: 20 €
     - Revenue of the 2<sup>nd</sup> product on Tuesday:
       - From Matrix R: 100 €

   - **Matrix Constructions and Calculations:**

     - Matrix **A**: `aᵢⱼ` is the revenue on the *i-th day* of the week for the *j-th product*.
       - Example: Adjust row and column positions to examine daily earnings for each product.

     - Matrix **B**: `bᵢⱼ` is the profit made on the *i-th product* on the *j-th day* of the week.
       - Profit Calculation: `bᵢⱼ = rᵢⱼ - cᵢⱼ`

     - Matrix **D**: `dᵢⱼ` is the cost of the *i-th product* on the *j-th day* converted to dollars.
       - Conversion Formula: `dᵢⱼ = cᵢⱼ * 1.1`
       - Example: For product costing 20 €, the dollar equivalent is 22 $.

### Key Points

- **Matrix Operations:** Understanding and applying basic operations to calculate revenues, costs, and profits.
- **Currency Conversion:** Applying a fixed conversion rate to adjust costs in different currencies.
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Definition: Matrix Product

- **Matrix Product**: The product of two matrices \( A \in \mathcal{M}_{m \times n} \) and \( B \in \mathcal{M}_{n \times p} \) (where the number of columns of \( A \) must be the same as the number of rows of \( B \)) is a matrix \( C = AB \in \mathcal{M}_{m \times p} \).

### Formula

- Each element \( c_{i,j} \) of the resulting matrix \( C \) is given by:

  \[
  c_{i,j} = \sum_{k=1}^{n} a_{i,k} b_{k,j}
  \]

### Explanation of Elements

- **Matrix A**: 
  \[
  \begin{pmatrix}
  a_{1,1} & \cdots & a_{1,k} & \cdots & a_{1,n} \\
  \vdots & & \vdots & & \vdots \\
  a_{i,1} & \cdots & a_{i,k} & \cdots & a_{i,n} \\
  \vdots & & \vdots & & \vdots \\
  a_{m,1} & \cdots & a_{m,k} & \cdots & a_{m,n}
  \end{pmatrix}
  \]

- **Matrix B**:
  \[
  \begin{pmatrix}
  b_{1,1} & \cdots & b_{1,j} & \cdots & b_{1,p} \\
  \vdots & & \vdots & & \vdots \\
  b_{k,1} & \cdots & b_{k,j} & \cdots & b_{k,p} \\
  \vdots & & \vdots & & \vdots \\
  b_{n,1} & \cdots & b_{n,j} & \cdots & b_{n,p}
  \end{pmatrix}
  \]

- **Resulting Matrix C**:
  \[
  \begin{pmatrix}
  c_{1,1} & \cdots & c_{1,j} & \cdots & c_{1,p} \\
  \vdots & & \vdots & & \vdots \\
  c_{i,1} & \cdots & c_{i,j} & \cdots & c_{i,p} \\
  \vdots & & \vdots & & \vdots \\
  c_{m,1} & \cdots & c_{m,j} & \cdots & c_{m,p}
  \end{pmatrix}
  \]

- To compute an element \( c_{i,j} \) in the product matrix \( C \), take the dot product of the \( i \)-th row of matrix \( A \) with the \( j \)-th column of matrix \( B \).

### Key Points

- The resulting matrix \( C \) will have a dimension of \( m \times p \).
- Matrix multiplication is only possible when the number of columns in the first matrix matches the number of rows in the second matrix.
- The calculation involves summing the products of corresponding elements from the rows of the first matrix and the columns of the second matrix.
```

---

```markdown
# 01. Introduction to matrices. Matrix operations

## Properties of Matrix Products

- In general, \( AB \neq BA \); one of the two products may not exist.
  
- Distributive property:
  \[
  (A + B)(C + D) = A(C + D) + B(C + D) = (A + B)C + (A + B)D = AC + AD + BC + BD
  \]

- For any square matrix \( A \in \mathcal{M}_{n \times n} \):
  \[
  AI_n = I_nA = A
  \]

- Transpose of a product:
  \[
  (AB)^T = B^T A^T
  \]

## Exercises

1. **Matrix Multiplication:**
   - For \( A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, B = \begin{pmatrix} 0 & 1 & -2 \\ 1 & 0 & 3 \end{pmatrix} \), calculate, if possible, \( AB \) and \( BA \).

2. **Proof Exercise:**
   - Prove that the statement is incorrect: "The product of two symmetric matrices is a symmetric matrix."

### Detailed Steps

- **Matrix Multiplication Example:**

  To calculate \( AB \):
  - Multiply each row of \( A \) by each column of \( B \).

  To calculate \( BA \):
  - Note that this product might not be possible due to dimension mismatch. Ensure compatibility.

- **Symmetric Matrix Counterexample:**

  - Show an example where \( AB \neq (AB)^T \) even if \( A \) and \( B \) are symmetric.

```

---

```markdown
# Introduction to Matrices: Matrix Operations

## Exercise

### Consider the Matrix \( A \in \mathcal{M}_{4 \times 5} \)

This matrix represents Amazon’s net quarterly sales in billions of USD:

| Year | Q1   | Q2   | Q3   | Q4   |
|------|------|------|------|------|
| 2020 | 75.5 | 88.9 | 96.2 | 125.6 |
| 2021 | 108.5 | 113.1 | 110.8 | 137.4 |
| 2022 | 116.4 | 121.2 | 127.1 | 149.2 |
| 2023 | 127.4 | 134.4 | 143.1 | 170.0 |
| 2024 | 143.3 | 148.0 | 158.9 | 187.8 |

This sales matrix \( A \) is structured as follows:

\[
A = \begin{pmatrix}
75.5 & 108.5 & 116.4 & 127.4 & 143.3 \\
88.9 & 113.1 & 121.2 & 134.4 & 148.0 \\
96.2 & 110.8 & 127.1 & 143.1 & 158.9 \\
125.6 & 137.4 & 149.2 & 170.0 & 187.8 \\
\end{pmatrix}
\]

### Matrix Product Representation

The product \((1 \ 1 \ 1 \ 1)A \begin{pmatrix}0 \\ 0 \\ 1 \\ 0\end{pmatrix}\) represents:

- The selection of the third row in the matrix \( A \) (corresponding to Q3 sales) for each year. This results in a new row vector containing:

  \[ 
  \begin{pmatrix} 
  96.2 & 110.8 & 127.1 & 143.1 & 158.9 
  \end{pmatrix} 
  \]

### Calculating Average Q4 Net Sales

To find the average Q4 net sales in billions of USD between 2020 and 2024, perform the following steps:

1. Extract the Q4 sales from each year: 
   \[ 
   \begin{pmatrix} 
   125.6, 137.4, 149.2, 170.0, 187.8 
   \end{pmatrix} 
   \]

2. Calculate the average by summing these values and dividing by the number of years (5).

3. \( \text{Average} = \frac{125.6 + 137.4 + 149.2 + 170.0 + 187.8}{5} \)

Using matrix operations, identify the average by summing entries of the last row and dividing by the number of years for Q4.

---
```

---

```markdown
# Introduction to Matrices: Matrix Operations

## Exercise

- **Matrix Definition**: For this example, matrix \( B \) is given as:

  \[
  B = \begin{pmatrix}
  20 & 30 & 30 & 40 & 40 \\
  40 & 60 & 50 & 50 & 60 
  \end{pmatrix}
  \]

  Here, \( b_{i,j} \) represents the profit made on the \( i^{th} \) product on the \( j^{th} \) day of the week.

## Objectives

Determine the matrix operations necessary to obtain the following values and calculate their numerical results:

1. **Total Profit (from both products) on Wednesday**
   - **Formula**: Sum the profits of both products for the third column.
   - **Computation**: 
     \[
     30 \, (\text{Product 1}) + 50 \, (\text{Product 2}) = 80
     \]

2. **Weekly Profit of Product 2**
   - **Formula**: Sum all profits of the second row.
   - **Computation**: 
     \[
     40 + 60 + 50 + 50 + 60 = 260
     \]

3. **Average Daily Profit of Product 2**
   - **Formula**: Sum all entries in the second row and divide by the number of days.
   - **Computation**: 
     \[
     \frac{40 + 60 + 50 + 50 + 60}{5} = 52
     \]

4. **Total Weekly Profit (from both products)**
   - **Formula**: Sum all entries in matrix \( B \).
   - **Computation**: 
     \[
     20 + 30 + 30 + 40 + 40 + 40 + 60 + 50 + 50 + 60 = 420
     \]
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Definition. Determinant of a Matrix

- **Determinant**: A characteristic number of a square matrix \( A \), denoted as \( |A| \).

### For Matrices of Dimension 1
- The determinant \( |a_{1,1}| \) is the number \( a_{1,1} \) itself.

### For Matrices of Dimension \( n > 1 \)
1. **Row Selection**: Choose one row of the matrix, for example, the \( i^{th} \) row.
2. **Initialization**: Start with determinant = 0.
3. **Calculation**: For each column \( j \) of the matrix:
   - Calculate \( dm_{i,j}(A) \) - the determinant of the matrix formed by removing the \( i^{th} \) row and the \( j^{th} \) column.
     - **Example**: If 
       \[
       A = \begin{pmatrix} -1 & -2 \\ -3 & -4 \end{pmatrix}
       \]
       then \( dm_{1,1}(A) = -4 \) and \( dm_{1,2}(A) = -3 \).
   - Add to the determinant the product \( (-1)^{i+j} \cdot a_{i,j} \cdot dm_{i,j}(A) \).

4. **Result**: \( |A| \) is the total value of the determinant.
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Example: Determinant of a 2 x 2 Matrix

### Determinant of \( A = \begin{pmatrix} -2 & 3 \\ 1 & -\frac{2}{5} \end{pmatrix} \)

- **Step-by-Step Calculation:**

  - **Select one row of the matrix (e.g., first row \( i = 1 \)).**
  - **Initialize Determinant:**
    - Determinant = 0

  - **Calculate for the first column:**

    - \[ d_{m_{1,1}} = -\frac{2}{5} \]

    - **Update Determinant:**
      \[
      \text{Determinant} = 0 + (-1)^{1+1} \cdot (-2) \cdot \left(-\frac{2}{5}\right) = \frac{4}{5}
      \]

  - **Calculate for the second column:**

    - \[ d_{m_{1,2}} = 1 \]

    - **Update Determinant:**
      \[
      \text{Determinant} = \frac{4}{5} + (-1)^{1+2} \cdot 3 \cdot 1 = \frac{4}{5} - 3 = -\frac{11}{5}
      \]

- **Final Answer:**
  \[
  |A| = -\frac{11}{5}
  \]

### General Procedure (Summarized):

- **Select one row of the matrix (let’s say, \( i^{th} \) row).**
- **Start with determinant = 0.**
- **For each column \( j \) of the matrix:**

  - Calculate \( d_{m_{i,j}}(A) \)
  - Add to the determinant the product \((−1)^{i+j} \cdot a_{i,j} \cdot d_{m_{i,j}}(A)\)

- **At the end, \( |A| \) is the total value of the determinant.**
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Example: Determinant of a 3 × 3 Matrix

### Matrix \( A \):
\[
A = \begin{pmatrix}
  -2 & 3 & 4 \\
  1 & -\frac{2}{5} & -3 \\
  1 & 0 & 1
\end{pmatrix}
\]

### Steps to Calculate the Determinant:

1. **Select one row of the matrix (let’s say, \( i^{th} \) row):**
   - Selected: Third row (\( i = 3 \)).

2. **Start with determinant = 0.**

3. **For each column \( j \) of the matrix:**
   - **Calculate \( dm_{i,j}(A) \).**

4. **Updating the Determinant:**
   - Add to the determinant the product \( (-1)^{i+j} \cdot a_{i,j} \cdot dm_{i,j}(A) \).

5. **At the end, \( |A| \) is the total value of the determinant.**

### Detailed Calculation:

- **For the first column:**
  \[
  dm_{3,1} = \begin{vmatrix}
  \frac{3}{5} & 4 \\
  -3 & 0
  \end{vmatrix} = \ldots = -\frac{37}{5}
  \]
  - Determinant = \( 0 + (-1)^{3+1} \cdot 1 \cdot \left(-\frac{37}{5}\right) = -\frac{37}{5} \)

- **Skipping the second column:**
  - Because \( a_{3,2} = 0 \).

- **For the third column:**
  \[
  dm_{3,3} = \begin{vmatrix}
  -2 & 3 \\
  1 & -\frac{2}{5}
  \end{vmatrix} = -\frac{11}{5}
  \]
  - Determinant = \( -\frac{37}{5} + (-1)^{3+3} \cdot 1 \cdot \left(-\frac{11}{5}\right) = -\frac{37}{5} - \frac{11}{5} = -\frac{48}{5} \)

### Final Answer:
\[
|A| = -\frac{48}{5}
\]

### Note:
- For \( n \geq 4 \), in general, Wolfram Alpha or other software can do the job for you.
```

---

```markdown
# 01. Introduction to matrices. Matrix operations

## Note

- **Determinant of a 2x2 Matrix**:
  - **Geometrical Interpretation**: The determinant of a 2x2 matrix represents the signed area of the parallelogram whose sides are formed by the two column vectors of the matrix.

- **Higher Dimensions**:
  - In higher dimensions, the determinant reflects the (generalized) volume.

## Diagram Explanation

The diagram illustrates a parallelogram on the xy-plane:
- The corners of the parallelogram are defined by vectors \((a, c)\) and \((b, d)\).
- **Area of the Parallelogram**:
  - Calculated using the determinant of the matrix formed by the vectors.
  - **Formula**: 
    \[
    \text{Area} = \det\begin{pmatrix}
    a & b \\
    c & d
    \end{pmatrix} = ad - bc
    \]
- The area is visually shown with shading in the diagram.

```

---

```markdown
# Introduction to Matrices. Matrix Operations

## Properties of Determinants

- The algorithm for calculating determinants works by selecting a row or column to start and then moving across.
  - The choice of row or column is irrelevant.
  - Always choose the one with the largest number of zeros for efficiency.

### Key Properties

1. **Multiplicative Property:**
   - \( \det(AB) = \det(A) \cdot \det(B) \) for any \( B \in \mathbb{M}_{n \times n} \)

2. **Addition of Determinants:**
   - In general, \( \det(A + B) \neq \det(A) + \det(B) \)

3. **Transpose:**
   - \( \det(A^T) = \det(A) \)

4. **Scalar Multiplication:**
   - \( \det(c \cdot A) = c^n \det(A) \)

5. **Diagonal Matrix:**
   - If \( A \) is diagonal, then \( |A| = \prod_{i=1}^{n} a_{i,i} \)

6. **Proportional Rows/Columns:**
   - If two columns (or two rows) from \( A \) are proportional, then \( |A| = 0 \)
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Definition: Inverse of a Matrix

- The inverse of a square matrix **A**, denoted as **A⁻¹**, is a matrix such that:
  - **A · A⁻¹ = A⁻¹ · A = Iₙ**
  - where **Iₙ** is the identity matrix of size **n**.
  
- The inverse of a square matrix may or may not exist, but if **A⁻¹** exists, then it is unique. Specifically, if **B** in **ℳₙₓₙ** satisfies **AB = Iₙ**, then **B = A⁻¹**. If **A⁻¹** exists, **A** is considered invertible.

## Note

- A matrix **A** is invertible if **|A| ≠ 0** (i.e., the determinant of **A** is not zero). 
  - In such a case, **A⁻¹ = 1/|A| ADJᴼᴸᵀ**, where **adjᵢⱼ = (-1)ⁱ⁺ʲ dₘᵢ,ⱼ(A)**.
  - **dₘᵢ,ⱼ(A)** is defined on slide 16.

## Example

- For a given matrix **A = ((a₁,₁, a₁,₂), (a₂,₁, a₂,₂))**, the inverse is:
  - **A⁻¹ = 1/|A| ((a₂,₂, -a₁,₂), (-a₂,₁, a₁,₁))**

- Example Calculation:
  - For **A = ((1, 2), (3, 4))**, then:

    \[
    A⁻¹ = 
    \begin{pmatrix}
    -2 & 1 \\
    \frac{3}{2} & -\frac{1}{2}
    \end{pmatrix}
    \]
```

---

```markdown
# 01. Introduction to Matrices. Matrix Operations

## Properties of Inverse Matrices

### Invertibility of Matrices
- A matrix \( A \in \mathcal{M}_{n \times n} \) is invertible if there exists another matrix \( A^{-1} \) such that:

  \[
  A \cdot A^{-1} = I \quad \text{and} \quad A^{-1} \cdot A = I
  \]

  where \( I \) is the identity matrix of the same size.

### Determinant of Inverse
- If \( A \) is invertible:

  \[
  \det(A^{-1}) = \frac{1}{\det(A)}
  \]

  This formula shows the relationship between the determinant of a matrix and its inverse.

### Product of Invertible Matrices
- If \( A \) and \( B \) are invertible matrices of the same size, then their product \( AB \) is also invertible, with:

  \[
  (AB)^{-1} = B^{-1}A^{-1}
  \]

  Note: The order of multiplication is reversed in the inverse.

### Properties of Transpose and Inverse
- **Inverse of Inverse:**
  - \( A^{-1} \) is invertible, and its inverse is:

    \[
    (A^{-1})^{-1} = A
    \]

- **Inverse of Transpose:**
  - The transpose of an invertible matrix \( A^T \) is invertible with the inverse:

    \[
    (A^T)^{-1} = (A^{-1})^T
    \]

These properties are fundamental in understanding how operations with inverse matrices work, especially in solving systems of equations and analyzing matrix equations.
```

---

```markdown
# Introduction to Matrices. Systems of Equations

## Matrices and Linear Equations

- The following system of **m** linear equations on **n** variables:

  \[
  \begin{cases} 
  a_{1,1}x_1 + \ldots + a_{1,n}x_n = b_1 \\
  \ldots \\
  a_{i,1}x_1 + \ldots + a_{i,n}x_n = b_i \\
  \ldots \\
  a_{m,1}x_1 + \ldots + a_{m,n}x_n = b_m 
  \end{cases}
  \]

- Can be expressed as:

  \[
  AX = B, \quad A \in \mathcal{M}_{m \times n}, \quad X \in \mathcal{M}_{n \times 1}, \quad B \in \mathcal{M}_{m \times 1}
  \]

- **Key Points**:
  - **Matrix Representation**: The system of linear equations can be succinctly represented using matrices, where:
    - \( A \) is the coefficient matrix.
    - \( X \) is the column vector of variables.
    - \( B \) is the column vector of constants.
  - **Matrix Equation**: The equation \( AX = B \) encapsulates all the individual linear equations in matrix form.
  
- **Application**:
  - We can leverage our understanding of matrices to solve systems of linear equations.
  - Conversely, insights from linear equations can aid in matrix analysis.

---
```

---

```markdown
# 01. Introduction to Matrices. Systems of Equations

## Notes

### Regarding the System of Equations \( AX = B \)

- **If \( A \in \mathcal{M}_{n \times n} \)**
  - **Non-zero Determinant**:
    - If \( |A| \neq 0 \), then there exists an inverse \( A^{-1} \).
    - The solution is given by \( X = A^{-1}AX = A^{-1}B \).
    - \( A^{-1}B \) will be the unique solution to the system of equations.
  - **Zero Determinant**:
    - If \( |A| = 0 \) and there exists \( X_0 \) such that \( AX_0 = B \), then there are infinite solutions to the system of equations.

- **If \( A \in \mathcal{M}_{m \times n} \) with \( m < n \)**
  - The set of solutions, if any, will be a plane in \( \mathbb{R}^n \) of dimension, at least, \( n - m \).

- **If \( A \in \mathcal{M}_{m \times n} \) with \( m > n \)**
  - The set of solutions, if any, will be a plane in \( \mathbb{R}^n \) of dimension, at most, \( n \).

- **Future Insights**:
  - More information on this topic will be presented in later slides.
```

---

```markdown
# 01. Introduction to Matrices. Systems of Equations

## Gaussian Elimination

### Core Concepts and Explanations

Gaussian Elimination is a method used to solve systems of linear equations. The process involves transforming a system of equations into a simpler equivalent system to find the solution more easily.

### Definitions

- **Matrix Representation**: A system of linear equations can be represented in matrix form as:

  \[
  \begin{pmatrix}
  a_{1,1} & a_{1,2} & \cdots & a_{1,n} \\
  a_{2,1} & a_{2,2} & \cdots & a_{2,n} \\
  \vdots & \vdots & \ddots & \vdots \\
  a_{m,1} & a_{m,2} & \cdots & a_{m,n}
  \end{pmatrix}
  \begin{pmatrix}
  x_1 \\
  x_2 \\
  \vdots \\
  x_n
  \end{pmatrix}
  =
  \begin{pmatrix}
  b_1 \\
  b_2 \\
  \vdots \\
  b_m
  \end{pmatrix}
  \]

### Process

1. **Assumption**: We can assume \( a_{1,1} \neq 0 \).

2. **Row Operations**: Convert the system to an upper triangular form using row operations:

   - Divide the first row by \( a_{1,1} \):
     \[
     \begin{pmatrix}
     1 & \frac{a_{1,2}}{a_{1,1}} & \cdots & \frac{a_{1,n}}{a_{1,1}} \\
     a_{2,1} & a_{2,2} & \cdots & a_{2,n} \\
     \vdots & \vdots & \ddots & \vdots \\
     a_{m,1} & a_{m,2} & \cdots & a_{m,n}
     \end{pmatrix}
     \begin{pmatrix}
     x_1 \\
     x_2 \\
     \vdots \\
     x_n
     \end{pmatrix}
     =
     \begin{pmatrix}
     \frac{b_1}{a_{1,1}} \\
     b_2 \\
     \vdots \\
     b_m
     \end{pmatrix}
     \]

   - Instead of the second row, take it minus \( a_{2,1} \) times the first one, to get:

     \[
     \begin{pmatrix}
     1 & \frac{a_{1,2}}{a_{1,1}} & \cdots & \frac{a_{1,n}}{a_{1,1}} \\
     0 & a_{2,2} - a_{2,1} \frac{a_{1,2}}{a_{1,1}} & \cdots & a_{2,n} - a_{2,1} \frac{a_{1,n}}{a_{1,1}} \\
     \vdots & \vdots & \ddots & \vdots \\
     a_{m,1} & a_{m,2} & \cdots & a_{m,n}
     \end{pmatrix}
     \begin{pmatrix}
     x_1 \\
     x_2 \\
     \vdots \\
     x_n
     \end{pmatrix}
     =
     \begin{pmatrix}
     \frac{b_1}{a_{1,1}} \\
     b_2 - a_{2,1} \frac{b_1}{a_{1,1}} \\
     \vdots \\
     b_m
     \end{pmatrix}
     \]

3. **Repeat**: Do the same for rows 3 to \( k \) to simplify further.

### Formulas and Meaning

- **Element-wise Operations**:
  - Row modification: \( a_{i,j} - a_{i,1} \frac{a_{j,1}}{a_{1,1}} \) for elements in row \( i \).
  - Updating constants: \( b_i - a_{i,1} \frac{b_1}{a_{1,1}} \).

The result is a simplified matrix form, which makes it easier to solve for the variables \( x_1, x_2, \ldots, x_n \).

### Conclusion

Gaussian elimination systematically applies row operations to make the matrix simpler. This method is efficient in solving linear equations and is foundational in linear algebra.
```

---

```markdown
# Introduction to Matrices. Systems of Equations

## Gaussian Elimination

Gaussian elimination is a method used to solve systems of linear equations. The goal is to transform the system's matrix of coefficients into a simpler form, ultimately reducing it to an identity matrix where applicable, to easily find the solutions to the system.

### Matrix Transformation

The transformation involves a sequence of operations:

1. **Forming the Augmented Matrix:**
   - The initial augmented matrix combines the system's coefficients with the constants from the equations.
   - Example matrix structure:

   ```
   [  a1,1  a1,2  ...  a1,n | b1 ]
   [  a2,1  a2,2  ...  a2,n | b2 ]
   [   ...    ...  ...  ...  | ...]
   [  am,1  am,2  ...  am,n | bm ]
   ```

2. **Row Operations:**
   - **Objective:** Transform the matrix to upper triangular form where all elements below the diagonal are zero.
   - For each coefficient `a_i,i`, ensure it is non-zero by row exchanges, if necessary.
   - Normalize each row by dividing all elements in the `i-th` row by `a_i,i`.
   - Eliminate the sub-diagonal elements in column `i` by subtracting multiples of the `i-th` row from the `j-th` rows below it.

### Repeated Process Description

- **Row Normalization and Reduction:**
  - For each row `i`, divide the entire row by the pivot element `a_i,i`.
  - Eliminate each subsequent row's `i-th` column using the formed row.

- **Row Management:**
  - If a row of coefficients becomes zero (`0^T`), move it to the bottom of the matrix and stop modifying it.

- **Iterate the Process:**
  - Continue until all rows have been processed, forming an upper triangular matrix approaching an identity structure.

### Solving the System

Once the matrix is in an upper triangular form, back substitution can be performed to find the solution set for the variables `x_1, x_2, ... x_n`.

- **Matrix Equation Form:**

  ```
  [  1         a1,2/a1,1 ... a1,n/a1,1  ] [x1] = [ b1/a1,1 ]
  [  0  a2,2-a2,1*(a1,2/a1,1) ...   ...   ] [x2] = [ b2-a2,1*(b1/a1,1) ]
  [...                  ...            ...] [..] = [ ...              ]
  [  0  am,2-am,1*(a1,2/a1,1) ... am,n-am,1*(a1,n/a1,1)] [xn] = [ bm-am,1*(b1/a1,1) ]
  ```
  - Each `x_i` is found from bottom to top once the matrix is in reduced form.

By following these steps, Gaussian elimination simplifies a complex system of equations, making it solvable through algebraic manipulation.

_This material is based on the methodology and explanation provided by the ESADE institution, adapted for effective study and understanding._
```

---

```markdown
# 01. Introduction to Matrices. Systems of Equations

## Gaussian Elimination

- **Objective**: Obtain one of the following equivalent systems of equations.
- **Notation**: \( U_i \) denotes an "upper triangular matrix of dimension \( i \times i \)".

### Systems of Equations

1. **Equation 1**: 
   \[
   (U_m \quad A_1)X = B_1
   \]
   - \( A_1 \in \mathcal{M}_{m,n-m} \)
   - \( B_1 \in \mathcal{M}_{m,1} \)

2. **Equation 2**: 
   \[
   \begin{pmatrix}
   U_n \\
   0_{m-n,n}
   \end{pmatrix}
   X = 
   \begin{pmatrix}
   B_1 \\
   B_2
   \end{pmatrix}
   \]
   - \( B_1 \in \mathcal{M}_{n,1} \)
   - \( B_2 \in \mathcal{M}_{m-n,1} \)

3. **Equation 3**: 
   \[
   \begin{pmatrix}
   U_k & A_1 \\
   0_{m-k,k} & 0_{m-k,n-k}
   \end{pmatrix}
   X = 
   \begin{pmatrix}
   B_1 \\
   B_2
   \end{pmatrix}
   \]
   - \( A_1 \in \mathcal{M}_{k,n-k} \)
   - \( B_1 \in \mathcal{M}_{k,1} \)
   - \( B_2 \in \mathcal{M}_{m-k,1} \)
   - \( k < \min(m, n) \)
```

---

```markdown
# Introduction to Matrices. Systems of Equations

## Gaussian Elimination

**Concepts and Definitions:**

- Gaussian elimination is a method used to solve systems of linear equations. It transforms a system into an upper triangular form, making it easier to solve.

### Matrix Form:

Given a system of equations in the form:

\[ (U_m \, A_1)X = (B_1) \]

Where:
- \( A_1 \in \mathcal{M}_{m,n-m} \)
- \( B_1 \in \mathcal{M}_{m,1} \)

### Scenarios:

1. **Case \( n = m \):**
   - The system has a unique solution where \( U_mX = B_1 \).

2. **Case \( n > m \):**
   - The set of solutions forms a plane (of dimension \( n - m \)) defined by:

   \[ 
   U_m \begin{pmatrix} x_1 \\ \vdots \\ x_m \end{pmatrix} + A_1 \begin{pmatrix} x_{m+1} \\ \vdots \\ x_n \end{pmatrix} = B_1 
   \]

   - Note: \( n \) cannot be less than \( m \).

### Extended System:

Given:

\[ \begin{pmatrix} U_n \\ 0_{(m-n,n)} \end{pmatrix} X = \begin{pmatrix} B_1 \\ B_2 \end{pmatrix} \]

Where:
- \( B_1 \in \mathcal{M}_{n,1} \)
- \( B_2 \in \mathcal{M}_{m-n,1} \)

**Considerations:**

1. **If \( B_2 \neq 0_{m-n,1} \):**
   - The system \( AX = B \) has no solutions.

2. **If \( B_2 = 0_{m-n,1} \):**
   - The system has a unique solution such that \( U_nX = B_1 \).

```

---

```markdown
# 01. Introduction to Matrices. Systems of Equations

## Gaussian Elimination

### Solving Systems of Equations

- **Matrix setup**:
  - \[
    \left( 
    \begin{array}{cc}
    U_k & A_1 \\
    0_{m-k,k} & 0_{m-k,n-k}
    \end{array}
    \right)
    X =
    \left( 
    \begin{array}{c}
    B_1 \\
    B_2
    \end{array}
    \right)
    \]

- **Definitions**:
  - \( A_1 \in \mathcal{M}_{k,n-k} \)
  - \( B_1 \in \mathcal{M}_{k,1} \)
  - \( B_2 \in \mathcal{M}_{m-k,1} \)

- **Conditions and Solutions**:
  - If \( B_2 \neq 0_{m-k} \), then the system \( AX = B \) has no solutions.
  - If \( B_2 = 0_{m-k,1} \):
    - The set of solutions of \( AX = B \) form a plane with dimension \( n - k \).

- **Solution Structure**:
  - Defined by the \( k \) equations:
    \[
    U_k
    \begin{pmatrix}
    x_1 \\
    \vdots \\
    x_k
    \end{pmatrix}
    + A_1
    \begin{pmatrix}
    x_{k+1} \\
    \vdots \\
    x_n
    \end{pmatrix}
    = B_1
    \]
```

---

```markdown
# 01. Introduction to Matrices. Systems of Equations

## Example

**Objective:**
- Solve, if possible, the following system of linear equations:

\[
\begin{cases}
2x - 2y + z = 0 \\
-y - t = -2 \\
x - 3z + 2t = 4
\end{cases}
\]

**Matrix Representation:**

Convert the system into matrix form:

\[
\begin{pmatrix}
2 & -2 & 1 & 0 \\
0 & -1 & 0 & -1 \\
1 & 0 & -3 & 2
\end{pmatrix}
\begin{pmatrix}
x \\
y \\
z \\
t
\end{pmatrix}
=
\begin{pmatrix}
0 \\
-2 \\
4
\end{pmatrix}
\]

**Solving with Row Reduction:**

Perform row operations to solve the matrix equation:

1. Row swap and scaling leads to:
   \[
   \begin{pmatrix}
   1 & -1 & \frac{1}{2} & 0 \\
   0 & -1 & 0 & -1 \\
   1 & 0 & -3 & 2
   \end{pmatrix}
   \begin{pmatrix}
   x \\
   y \\
   z \\
   t
   \end{pmatrix}
   =
   \begin{pmatrix}
   0 \\
   -2 \\
   4
   \end{pmatrix}
   \]

2. Second set of row operations:
   \[
   \begin{pmatrix}
   1 & -1 & \frac{1}{2} & 0 \\
   0 & 1 & 0 & 1 \\
   0 & 0 & -\frac{7}{2} & 2
   \end{pmatrix}
   \begin{pmatrix}
   x \\
   y \\
   z \\
   t
   \end{pmatrix}
   =
   \begin{pmatrix}
   0 \\
   2 \\
   2
   \end{pmatrix}
   \]

3. Final row operations yield:
   \[
   \begin{pmatrix}
   1 & -1 & \frac{1}{2} & 0 \\
   0 & 1 & 0 & 1 \\
   0 & 0 & 1 & -\frac{2}{7}
   \end{pmatrix}
   \begin{pmatrix}
   x \\
   y \\
   z \\
   t
   \end{pmatrix}
   =
   \begin{pmatrix}
   0 \\
   2 \\
   -\frac{4}{7}
   \end{pmatrix}
   \]

**Solution:**

Solving gives:
- \( x = \frac{16}{7} - \frac{8}{7} t \)
- \( y = 2 - t \)
- \( z = -\frac{4}{7} + \frac{2}{7} t \)

Expressing the solution in vector form provides:
\[
(x, y, z, t) = \left( \frac{16}{7}, 2, -\frac{4}{7}, 0 \right) + t \left( -\frac{8}{7}, -1, \frac{2}{7}, 1 \right)
\]
```

---

```markdown
# 02 Diagonalization

## What for? You will see...

---

### Key Figures in Diagonalization

- **Leonhard Euler (1707–1783)**
- **Joseph-Louis Lagrange (born Giuseppe Luigi Lagrangia, 1736–1813)**

---

## Core Concepts and Explanations

### Diagonalization

- **Definition**: Diagonalization is the process of finding a diagonal matrix that is similar to a given square matrix. This involves finding a matrix \( P \) such that \( P^{-1}AP = D \), where \( D \) is a diagonal matrix.

- **Purpose**: Diagonal matrices are much simpler to analyze and work with, especially in solving systems of linear equations, computing powers of matrices, and finding matrix exponentials.

### Importance

- **Simplifies Computations**: Easier calculations with powers and exponentials of the matrix.
- **Eigenvalues and Eigenvectors**: Diagonalization uses the eigenvalues and eigenvectors of a matrix. The diagonal elements of \( D \) are the eigenvalues of \( A \).

## Formulas and Their Meaning

- **Diagonalization Formula**:
  \[
  A = PDP^{-1}
  \]
  Where:
  - \( A \) is the original square matrix.
  - \( P \) is the matrix of eigenvectors.
  - \( D \) is the diagonal matrix of eigenvalues.
  - \( P^{-1} \) is the inverse of matrix \( P \).

### Example Explanation

1. **Find Eigenvalues**: Solve the characteristic equation \( \det(A - \lambda I) = 0 \) to find eigenvalues \( \lambda \).

2. **Find Eigenvectors**: For each eigenvalue, solve \( (A - \lambda I)x = 0 \) to find the corresponding eigenvector.

3. **Construct \( P \) and \( D \)**: 
   - \( P \) is constructed using the eigenvectors as columns.
   - \( D \) is a diagonal matrix formed using the corresponding eigenvalues.

## Key Arguments or Reasoning

- **Why Diagonalize**: Simplifies matrix-related computations by converting complex matrix operations to simple arithmetic, especially useful in large computations and theoretical proofs.

- **Conditions for Diagonalization**: A matrix can be diagonalized if it has enough linearly independent eigenvectors to form matrix \( P \).

## Visuals

### Portraits of Historical Figures

- Images showcase Leonhard Euler and Joseph-Louis Lagrange, notable mathematicians who contributed significantly to the field relevant to matrix theory and diagonalization.

---

## Conclusion

### Motivational Note

- **Do Good. Do Better.**: Aim to understand and explore the depths of mathematical concepts for improvement and excellence in academic pursuits.
```

---

```markdown
## 02. Diagonalization

### Recall from UNIT 2 (slide 29)

- **Linear Function Definition:**
  - A function \( f \) is *linear* if 
    \[
    f(x_1, \ldots, x_k) = \sum_{i=1}^{k} a_i x_i, \quad a_i \in \mathbb{R}, \quad \forall i \in \{1, \ldots, k\}
    \]
  - This pattern involves "sums of numbers multiplied by variables." Instead of variables, consider vectors \( X_i \in \mathbb{R}^n \).
  - A linear combination of vectors \( X_1, \ldots, X_k \) can be expressed as \(\sum_{i=1}^k a_i X_i, \quad a_i \in \mathbb{R}\).

### Definition: Linear Independence

- The set \(\{X_1, \ldots, X_k\}\) is *linearly independent* if the only possibility to form a linear combination equal to the null vector is by taking the linear function \( f = 0 \).
- **Equivalently:**
  - The equation \( a_1 X_1 + \cdots + a_k X_k = 0 \) implies that \( a_1 = a_2 = \cdots = a_k = 0 \).
  - In such a case, \(\{X_1, \ldots, X_k\}\) is considered linearly independent.
- If the set is not linearly independent, it is *linearly dependent*.
```

---

```markdown
## 02. Diagonalization

### Note. How to Spot Linear Dependence?

- **Linear Dependence of Two Vectors:**
  - Two vectors \( X \) and \( Y \) are linearly dependent if one is a multiple of the other. They are linearly independent if neither is a multiple of the other.
  - Consider two vectors as columns of a matrix \( n \times 2 \):
    \[
    \begin{pmatrix}
    x_1 & y_1 \\
    \vdots & \vdots \\
    x_n & y_n
    \end{pmatrix}
    \]
  - **Condition**: Vectors \( X \) and \( Y \) are linearly dependent (\( l.d. \)) if and only if all \( 2 \times 2 \) determinants
    \[
    \left| \begin{array}{cc}
    x_i & y_i \\
    x_j & y_j 
    \end{array} \right| = 0, \quad \text{for any } 1 \leq i < j \leq n.
    \]

- **Extending to Three Vectors:**
  - For three vectors \( X, Y, Z \in \mathbb{R}^n \):
  - **Condition**: Vectors \( X, Y, \) and \( Z \) are linearly dependent if and only if all \( 3 \times 3 \) determinants
    \[
    \left| \begin{array}{ccc}
    x_i & y_i & z_i \\
    x_j & y_j & z_j \\
    x_k & y_k & z_k
    \end{array} \right| = 0, \quad \text{for any } 1 \leq i < j < k \leq n.
    \]

- **Generalization:**
  - Vectors \( X_1, \ldots, X_k \in \mathbb{R}^n \) are linearly dependent if and only if all determinants of order \( k \) of the \( k \times n \) matrix (with \( X_i \) as the \( i^{th} \) column) are equal to zero.

- **Invertibility and Linear Independence:**
  - **Condition**: \( n \) vectors in \( \mathbb{R}^n \) will be linearly independent (\( l.i. \)) if and only if the corresponding matrix (with these \( n \) vectors as columns) is invertible.
```

---

```markdown
## 02. Diagonalization

### Definition. Eigenvalue and Eigenvector

- **Eigenvector** of a matrix \( A \in \mathcal{M}_{n \times n} \): A non-null vector \( X \in \mathcal{M}_{n \times 1} \) such that:

  \[
  AX = \lambda X
  \]

  where \( \lambda \) is the **eigenvalue** of the matrix.

- A given vector \( X \) could be an eigenvector of a matrix \( A \), but not of another matrix \( B \).

#### Example:

1. Let:

   \[
   A = \begin{pmatrix} 4 & 1 & 3 \\ 8 & 6 & 1 \\ -2 & -2 & 3 \end{pmatrix} \quad \text{and} \quad B = \begin{pmatrix} 4 & 1 & 2 \\ 1 & 4 & 1 \\ 2 & 0 & 3 \end{pmatrix}
   \]

2. Consider vector:

   \[
   X = \begin{pmatrix} -2 \\ 3 \\ 1 \end{pmatrix}
   \]

3. \( X \) is an eigenvector of \( A \) with eigenvalue \( 1 \):

   \[
   AX = \begin{pmatrix} -2 \\ 3 \\ 1 \end{pmatrix} = 1 \cdot X
   \]

4. For matrix \( B \):

   \[
   BX = \begin{pmatrix} -3 \\ 11 \\ -1 \end{pmatrix}
   \]

   - There isn't any value of \( \lambda \in \mathbb{R} \) such that:

     \[
     \begin{pmatrix} -3 \\ 11 \\ -1 \end{pmatrix} = \lambda \begin{pmatrix} 3 \\ 1 \\ 1 \end{pmatrix}
     \]

   - Therefore, \( X \) is not an eigenvector of \( B \).
```

---

```markdown
## 02. Diagonalization

### Applications

- **Analysis of multivariate data in statistics**
  - Principal Component Analysis (PCA) of covariance matrices.

- **Clustering of multivariate data in machine learning**
  - Identifying patterns and grouping similar data points.

- **Detection of "interest points" in computer vision**
  - For example, identifying corners.

### Diagrams

1. **Scatter Plot with Principal Components**  
   - Shows data points with overlaid principal component arrows indicating direction and importance.

2. **Clustering Diagram**
   - **Unlabelled Data**: Initial dataset shown as scattered points.
   - **Labelled Clusters**:
     - Clusters are color-coded (green, blue, red).
     - Centroids indicated by 'X'.

3. **Interest Points Detection in Images**
   - Diagrams show how to identify and analyze corners using eigenvalues and eigenvectors.

### Source
- [Towards Data Science Article on Eigenvalues and Eigenvectors](https://towardsdatascience.com/the-essence-of-eigenvalues-and-eigenvectors-in-machine-learning-{28c4727f56f})
```

---

```markdown
# 02. Diagonalization

## Properties of Eigenvectors and Eigenvalues

- **Equivalent Eigenvectors:**
  - Any non-null multiple of an eigenvector of a matrix is also an eigenvector, called an equivalent eigenvector. All equivalent eigenvectors have the same eigenvalue.
  - **Formula:** 
    - \( AX = \lambda X \)
    - \( Y = aX, \, a \neq 0 \)
    - \(\Rightarrow AY = \lambda Y\)

- **Linear Independence:**
  - Eigenvectors of the same matrix with different eigenvalues are linearly independent.
  - **Example:** 
    - \( AX = pX, \, AY = qY, \, AZ = rZ, \ldots \)
    - \(\Rightarrow \{X, Y, Z, \ldots\}\) is a linearly independent set, provided \( p \neq q \neq r \neq \ldots \)

- **Eigenvalues of a Matrix:**
  - Any \( n \times n \) matrix \( A \) can have between 0 and \( n \) linearly independent eigenvectors and between 0 and \( n \) (real) eigenvalues.

- **Matrix with Eigenvectors:**
  - Any matrix \( M \in \mathbb{M}_{n \times n} \) whose columns are eigenvectors of matrix \( A \) will be such that \( AM = MD \), where \( D \in \mathbb{M}_{n \times n} \) is a diagonal matrix. 
  - **Relationship:** \( d_{i,i} \) is the eigenvalue of the eigenvector in the \( i^{th} \) column of \( M \).
```

---

```markdown
## 02. Diagonalization

### Calculation of Eigenvalues and Eigenvectors

- The equation of eigenvectors, \(X\), and their eigenvalues, \(\lambda\), of a matrix \(A \in \mathcal{M}_{n \times n}\) is given by:

  \[
  A X = \lambda X
  \]

  - This equation is equivalent to:

  \[
  (A - \lambda I_n)X = 0_n
  \]

  - The identity matrix is necessary to calculate the difference.

- **System of Equations**:
  
  - This equation leads to a system of \(n\) equations:

  \[
  \begin{cases} 
  (a_{11} - \lambda)x_1 + a_{12}x_2 + \cdots + a_{1n}x_n = 0 \\
  a_{21}x_1 + (a_{22} - \lambda)x_2 + \cdots + a_{2n}x_n = 0 \\
  \vdots \\
  a_{n1}x_1 + a_{n2}x_2 + \cdots + (a_{nn} - \lambda)x_n = 0 
  \end{cases}
  \]

- **Solution and Eigenvalues**:

  - The equation will always have a solution (i.e., \(X = 0_n\)), so we need the equation to have more than one solution, which is equivalent to imposing that:

  \[
  |A - \lambda I_n| = 0_n
  \]

  - The values of \(\lambda\) that satisfy this condition are the eigenvalues of matrix \(A\).

  - For each \(\lambda\) found, a corresponding eigenvector will be a solution of:

  \[
  (A - \lambda I_n)X = 0_n
  \]
```

---

```markdown
# 02. Diagonalization

## Note

- **Characteristic Polynomial**: When solving \( |A - \lambda I_n| = 0_n \) for \( \lambda \), the resulting determinant will be a polynomial of degree \( n \) on \( \lambda \), namely **the characteristic polynomial of \( A \)**, \( p_A(\lambda) \).

- **Eigenvalues**: Finding the eigenvalues of matrix \( A \in \mathcal{M}_{n \times n} \) is equivalent to finding the roots of \( p_A(\lambda) \).
  - Using the same terminology for eigenvalues as for roots of polynomials, we can say
    - **Example**: 1 is an eigenvalue of 
      \[
      A = 
      \begin{pmatrix}
      1 & 0 & -1 \\
      3 & 1 & 2 \\
      0 & 0 & 1
      \end{pmatrix}
      \]
      of multiplicity 3, because 
      \[
      p_A(\lambda) = (\lambda - 1)^3
      \]
      thus 1 is a root of \( p_A(\lambda) \) of multiplicity 3.

## Exercise

- **Task**: Find all the eigenvalues and eigenvectors of 
  \[
  M = 
  \begin{pmatrix}
  -2 & 6 \\
  1 & 3
  \end{pmatrix}
  \]
  ; are the eigenvectors linearly independent?
```

---

```markdown
# 02. Diagonalization

## The Key Idea

- **Eigenvectors and Eigenvalues**: We can have as many eigenvectors as desired, provided that at least one eigenvalue is found.
  
  - Example: 
    \[
    A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}
    \]
    This matrix has no eigenvalues since:
    \[
    p_A(\lambda) = |A - \lambda I_2| = \begin{vmatrix} -\lambda & 1 \\ -1 & -\lambda \end{vmatrix} = \lambda^2 + 1
    \]

- **Matrix Representation**:
  - If there is at least one eigenvalue, we can construct a matrix \( M \in \mathcal{M}_{n \times n} \) such that \( AM = MD \).

    - Note: \( AM = MD \) is discussed on a different slide.
    - If \( M \) is invertible:
      - We can compute \( M^{-1} \) and establish that \( M^{-1}AM = D \).

- **Diagonalization Theorem**:
  - Whenever you find \( n \) linearly independent eigenvectors, the corresponding matrix \( M \) will be invertible.

- **After Diagonalizing**:
  \[
  A^{1351} = (MDM^{-1})^{1351} = MD^{1351}M^{-1}
  \]
  - This expression is simpler to calculate.

```

---

```markdown
# 02. Diagonalization

## How to Know if \( A \in \mathbb{M}_{n \times n} \) is Diagonalizable

### Flowchart for Checking Diagonalizability:

1. **Is \( A \) symmetric?**
   - **Yes**: \( A \) is diagonalizable.
   - **No**: Proceed to the next step.

2. **Does \( p_A (\lambda) \) have \( n \) real solutions?**
   - **Yes**: Proceed to the next step.
   - **No**: \( A \) is not diagonalizable.

3. **Does \( p_A (\lambda) \) have \( n \) distinct solutions?**
   - **Yes**: \( A \) is diagonalizable.
   - **No**: Proceed to the next step.

4. **Can we find \( n \) linearly independent eigenvectors?**
   - **Yes**: \( A \) is diagonalizable.
   - **No**: \( A \) is not diagonalizable.
```

---

```markdown
# 02. Diagonalization

## Exercise

- **Matrix Definitions:**
  - Let \( A = (a_{ij}) \) be the **transition matrix** of 4 different brands.
    - **\(a_{ij}\)** represents the percentage of people who have changed to brand \( i \) out of consumers of brand \( j \) in one month.
  - Let \( B_0 \) be the vector representing the initial distribution of consumers of each brand in the first month.

### Given Matrices:

\[ 
A = 
\begin{pmatrix}
0.88 & 0.02 & 0.01 & 0.02 \\
0.01 & 0.92 & 0.01 & 0.01 \\
0.05 & 0.01 & 0.96 & 0.03 \\
0.06 & 0.05 & 0.02 & 0.94 \\
\end{pmatrix}
\]

\[
B_0 =
\begin{pmatrix}
23.75\% \\
27.50\% \\
24.25\% \\
24.50\% \\
\end{pmatrix}
\]

### Tasks:

1. **Meaning of the Main Diagonal:**

   - The values on the main diagonal of \( A \) (i.e., \( a_{ii} \)) represent the percentage of consumers who remain loyal to the same brand.

2. **Distribution After 10 Months:**

   - **Matrix Notation:** Express the distribution after 10 months using matrix multiplication:  
     \[
     B_{10} = A^{10} \cdot B_0
     \]
   - **Note:** You are not required to calculate this manually.

3. **Diagonalizability:**

   - Use mathematical software to find the characteristic polynomial \( p_A(\lambda) \) of \( A \).
   - Check if \( A \) is diagonalizable.

4. **Explanation to a Non-Specialist:**

   - **Why Diagonalize a Matrix?**
     - Diagonalizing a matrix simplifies the process of raising it to a power, which is useful for predicting long-term trends in consumer behavior.

```

---

```markdown
# 03 Inner Products

## Core Concepts

- **Inner Products**: Also known as **Dot Products**. This is a fundamental concept in linear algebra and vector calculus.

### Definitions

- **Inner Product**: An algebraic operation that takes two equal-length sequences of numbers (usually coordinate vectors), and returns a single number. It is often used to find the angle between two vectors or to determine orthogonal vectors.

### Formula

- For two vectors **a** and **b**: 
  \[
  \text{a} \cdot \text{b} = \sum_{i=1}^{n} a_i \cdot b_i
  \]
  where \( a_i \) and \( b_i \) are components of vectors **a** and **b** respectively.

### Example

- Given vectors **a** = \( \langle 1, 3, -5 \rangle \) and **b** = \( \langle 4, -2, -1 \rangle \):
  \[
  \text{a} \cdot \text{b} = (1 \cdot 4) + (3 \cdot -2) + (-5 \cdot -1) = 4 - 6 + 5 = 3
  \]

## Additional Notes

- **Euclid (c. 300 BCE)**: Often regarded as the "father of geometry," Euclid's work forms the basis for many mathematical concepts, including those related to geometry and vector spaces.

## Key Argument

- The dot product is a scalar quantity and provides critical information about the relationship between two vectors, including their directional alignment and potential orthogonality (perpendicularity).

## Diagram Description

- The adjacent illustration represents a historical depiction related to Euclid, symbolizing the foundational mathematical concepts that underpin studies of vector algebra and inner products.

---

### Encouragement

**Do Good. Do Better.**
```

---

```markdown
## 03. Inner products

### Definition: Inner Product. It all started in Greece (again)

- **The Length of X**:
  - For vector \( X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \), the length \(\|X\|\) is calculated using Pythagoras’ theorem:
    \[
    \|X\| = \sqrt{x_1^2 + x_2^2}
    \]

- **Area of a Square**:
  - The area of a square where the side is \( X \):
    \[
    \|X\|^2 = x_1^2 + x_2^2 = X^T X = X^T I_2 X
    \]
  - **Note**: Lengths and areas are always positive, unless \( X = 0_2 \).

- **Euclid’s Contribution**:
  - Euclid used rulers and compasses to generalize Pythagoras' work to rectangles. The area of a rectangle from vectors \( X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \) and \( Y = \begin{pmatrix} y_1 \\ y_2 \end{pmatrix} \) is defined as:
    \[
    \text{Area}: x_1y_1 + x_2y_2 = X^T Y = X^T I_2 Y
    \]

- **Concepts of Dot Product**:
  - \( X \cdot X = \|X\|^2 \)
  - \( X \cdot Y = Y \cdot X \)

- **Diagram Explanation**:
  - Visualizes vectors \( X \) and \( Y \) forming a rectangle with area calculated from their dot product.
```

---

```markdown
# 03. Inner Products

## Definition: Inner Product

- **Generalization to n Dimensions:**  
  - Why not generalize to allow for n dimensions?  
  - Why not add a matrix between X and Y, different from $I_n$?
  - It's possible as long as the basic rules are met.

- **Inner Product (aka "dot product" or "scalar product"):**  
  - For vectors $X$ and $Y$ in $\mathbb{R}^n$, with respect to a matrix $A \in \mathcal{M}_{n \times n}$,
  - The inner product $X \cdot_A Y$ is computed as the number $X^T A Y$, with properties:
    - $X \cdot_A X \geq 0$ and $X \cdot_A X = 0 \Leftrightarrow X = 0_n$ (measuring surfaces).
    - $X \cdot_A Y = Y \cdot_A X$

- **Euclidean Dot Product:**  
  - For $X, Y \in \mathbb{R}^n$:  
  - $X \cdot_{I_n} Y = X^T I_n Y = X^T Y$

- **Notation:**  
  - If $A$ is clear from context, we write $X \cdot Y$ instead of $X \cdot_A Y$

- **Matrix Selection:**  
  - Is any matrix $A \in \mathcal{M}_{n \times n}$ a good one? (Spoiler: NO)
```

---

```markdown
# 03. Inner Products

**Note:** You should prove the following statements.

### Defining a Dot Product in \( \mathbb{R}^n \)

A matrix \( A \in \mathbb{M}_{n \times n} \) will define a dot product in \( \mathbb{R}^n \) if the following conditions are met:

1. **Symmetric Matrix**:  
   \[
   A = A^T
   \]

2. **Positive Definite Matrix**:  
   \[
   A \text{ is positive definite, i.e., } X^T A X > 0, \, \forall X \neq 0_n
   \]

   - **Equivalences**:
     - All eigenvalues of \( A \) are positive.
     - All determinants of the matrices that can be formed by taking the first \( i \) rows and \( i \) columns of \( A \) are positive, \( 1 \leq i \leq n \).
     - All leading principal minors of \( A \) are positive.

### Dot Product Expressions

- **Matrix Form**:  
  \[
  X^T A Y
  \]

- **Polynomial Form**:  
  \[
  \sum_{i=1}^{n} \sum_{j=1}^{n} a_{i,j} x_i y_j = a_{1,1} x_1 y_1 + a_{1,2} x_1 y_2 + \cdots + a_{n,n} x_n y_n
  \]

- **Example**:  
  If matrix  \( \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix} \) defines a dot product, then  
  \[
  X^T \cdot Y = 2x_1y_1 + x_1y_2 + x_2y_1 + 3x_2y_2
  \]

### Properties of Dot Products

- For all \( X_1, X_2, Y_1, Y_2 \in \mathbb{R}^n \) and scalars \( a, b, c, d \in \mathbb{R} \):  
  \[
  (aX_1 + bX_2) \cdot (cY_1 + dY_2) = acX_1 \cdot Y_1 + adX_1 \cdot Y_2 + bcX_2 \cdot Y_1 + bdX_2 \cdot Y_2
  \]
  - This illustrates that the dot product is a bi-linear function.
```

---

```markdown
# 03. Inner Products

## Definitions

- **Orthogonality with Inner Products**: Two non-null vectors \( X \) and \( Y \) in \(\mathbb{R}^n\) are orthogonal with respect to a dot product defined by a matrix \( M \in \mathcal{M}_{n \times n} \) if \( X \cdot_M Y = 0 \).

- **Example of Orthogonality Variance**:
  - Vectors \( (1 \ 0) \) and \( \begin{pmatrix} 0 \\ 1 \end{pmatrix} \) are orthogonal with respect to the identity matrix:
    \[
    (1 \ 0) \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0 \\ 1 \end{pmatrix} = 0
    \]
  - They are not orthogonal with respect to another matrix:
    \[
    (1 \ 0) \begin{pmatrix} 1 & 0.5 \\ 0.5 & 1 \end{pmatrix} \begin{pmatrix} 0 \\ 1 \end{pmatrix} = 0.5 \neq 0
    \]

- **Simplification Note**: If the matrix defining the inner product is known or irrelevant to the problem, simplify expressions by writing \( X \cdot Y \).

- **Norm with respect to a Matrix**:
  - Given a matrix \( A \in \mathcal{M}_{n \times n} \), the norm of a vector \( X \in \mathbb{R}^n \) is defined by:
    \[
    \|X\| = \sqrt{X \cdot_A X} = \sqrt{X^T A X}
    \]
  - **Special Case**: If \( A = I_n \), then \(\|X\|\) is the standard length (Euclidean norm) of \( X \).
```

---

```markdown
# 03. Inner Products

## Exercises

### Dot Product Definition

- **Matrices**:
  - \( M = \begin{pmatrix} 1 & 2 & 3 & 4 \\ 2 & 3 & -4 & 5 \\ -3 & -4 & 4 & 2 \\ 4 & 5 & 2 & 1 \end{pmatrix} \)
  - \( F = \begin{pmatrix} 3 & -2 \\ -2 & 4 \end{pmatrix} \)
  - \( T = \begin{pmatrix} 3 & -2 & 2 \\ -2 & 4 & -3 \\ 2 & -3 & 2 \end{pmatrix} \)

- **Question**: Do \( M \), \( F \), and/or \( T \) define a dot product?

### Given the Vectors \( X, Y, Z \in \mathbb{R}^n \)

- Conditions:
  - \( X \cdot Y = 1 \)
  - \( X \cdot Z = 4 \)

- **Calculate**:
  - \( X \cdot (3Y - Z) \)

- **Find a vector**:
  - \( W = aY + bZ \neq 0 \)
  - Orthogonal to \( X \)

### Calculate Norms

- **Vectors**:
  - \( \begin{pmatrix} 1 \\ 1 \end{pmatrix} \)
  - \( \begin{pmatrix} 1 \\ 0 \end{pmatrix} \)

- **Dot Product Definitions**:
  - According to the Euclidean dot product
  - According to the dot product defined by \( A = \begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix} \)
```

---

```markdown
## 03. From Inner Products to Quadratic Forms

### Let's go beyond inner products

- Consider the products \( X^TAX \) for any given \( (n \times n) \) matrix.
  - In general, \( X^TAX \) will not be positive for all \( X \neq 0_n \).
  - If profits can be represented as \( X^TAX \), focus on finding values of \( X \) such that \( X^TAX > 0 \).
  - Check if matrix \( A \) has eigenvectors with positive eigenvalues.

### Definition

- **Quadratic Form**: On \( \mathbb{R}^n \), it is a function \( f : \mathbb{R}^n \to \mathbb{R} \) defined as:
  
  \[
  f(X) = X^TAX
  \]

  where \( A \in \mathcal{M}_{n \times n} \).

  - **Note**: A quadratic form is a dot product if \( A \) is symmetric and positive definite.

- **Example in \( \mathbb{R}^2 \)**: 

  \[
  f(x, y) = a_{1,1}x^2 + (a_{1,2} + a_{2,1})xy + a_{2,2}y^2
  \]

  where 

  \[
  A = \begin{pmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{pmatrix}
  \]
```

---

```markdown
# 03. From Inner Products to Quadratic Forms

## Core Concepts

### Shape of Sets
- **Problem:** Determine the shape of the sets \( D = \{ (x, y, f(x, y)) \in \mathbb{R}^3 \} \).

### Corresponding Matrices
- Matrix representation of quadratic forms is crucial to understanding their shapes.
- The function \( f(x, y) \) can be expressed in terms of matrices:
  \[
  A = \begin{pmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{pmatrix}
  \]

### Symmetric Matrices
- **Symmetry Consideration:** For quadratic forms, the specific values of \( a_{1,2} \) and \( a_{2,1} \) are less important than their sum. Thus, \( A \) can be considered symmetric.

### Matrix for Function \( f(x, y) \)
- The quadratic form \( f(x, y) = ax^2 + bxy + cy^2 \) is represented by the symmetric matrix:
  \[
  A = \begin{pmatrix} a & \frac{b}{2} \\ \frac{b}{2} & c \end{pmatrix}
  \]

## Key Argument
- **Symmetric Matrix Use:** Simplifying to symmetric matrices helps in studying the essential properties of quadratic forms. It minimizes computation and provides insights into the geometric nature of the surfaces.

## Applications
- **3D Surface Plotter:** Visualize the shapes defined by \( f(x, y) \) using tools such as [3D Surface Plotter](https://academo.org/demos/3d-surface-plotter/).

---
```

---

```markdown
## 03. From Inner Products to Quadratic Forms

### Matrix Definition
- **Matrix A**:
  \[
  A = \begin{pmatrix} -1 & -\frac{1}{2} \\ -\frac{1}{2} & c \end{pmatrix}
  \]

### Quadratic Forms
- **Quadratic Form Equation**:
  \[
  z = -x^2 - xy - y^2
  \]

### Cases
- **\(c = -1\):** 
  \[
  z = -x^2 - xy - y^2 \rightarrow \text{Elliptic Paraboloid}
  \]
  - **Description**: An elliptic paraboloid looks like an upward dish; every cross-section parallel to the xy-plane is an ellipse.

- **\(c = 0\):** 
  \[
  z = -x^2 - xy \rightarrow \text{Hyperbolic Paraboloid}
  \]
  - **Description**: A hyperbolic paraboloid resembles a saddle surface. It has a unique property that sections through one axis are parabolas while sections through another are hyperbolas.

- **\(c = 1\):** 
  \[
  z = -x^2 - xy + y^2 \rightarrow \text{Hyperbolic Paraboloid}
  \]
  - **Description**: Similar to the case where \(c = 0\), this also forms a saddle shape due to the increasing curvature along y-axis.

### Graphs and Visuals
- **Elliptic Paraboloid (for \(c=-1\))**:
  - Visual representation shows a dish-like surface, smoothly curving in two directions.
  
- **Hyperbolic Paraboloids (for \(c=0, 1\))**:
  - The visuals display a saddle shape, characteristic for having opposite curvatures.

### Plots
- Showcases how the values of \(c\) affect the surface formed by the quadratic form, transitioning between different types of paraboloids.
- Includes contour plots illustrating the elevation and valley points across the surface.

```

---

```markdown
# 03. From Inner Products to Quadratic Forms

## Matrix and Quadratic Forms

Given the matrix:
\[ A = \begin{pmatrix} -1 & 0 \\ 0 & c \end{pmatrix} \]

### Cases and Corresponding Forms

1. **\( c = -1 \): Infinite Paraboloid**
   - Equation: \( z = -x^2 - y^2 \)
   - Describes an infinite paraboloid that opens downwards.

2. **\( c = 0 \): Parabola**
   - Equation: \( z = -x^2 \)
   - Represents a parabolic shape.

3. **\( c = 1 \): Hyperbolic Paraboloid**
   - Equation: \( z = -x^2 + y^2 \)
   - This is a saddle-shaped surface known as a hyperbolic paraboloid.

## Diagrams and Graphs

### Graphical Representations

- **Left Diagram**: Shows circles of different radii for various values.
- **Middle Diagram**: Illustrates a straight line; \( x^2 = -1 \) and similar linear graphs.
- **Right Diagram**: Displays hyperbolas and parabolas; \( x^2 - y^2 = \) different constants.

### 3D Surface Plots

- **Infinite Paraboloid**: 
  - Depicted with a downward-opening bowl-shaped surface.
  
- **Parabola**: 
  - Shown as a curve extending along the x-axis.
  
- **Hyperbolic Paraboloid**: 
  - Features a saddle surface, demonstrating the saddle point geometry.

> **Note**: These 3D plots are often used in understanding how changing parameters affect the shape and geometry of surfaces described by quadratic forms.
```

---

```markdown
# 03. From Inner Products to Quadratic Forms

## Matrix Representation

\[ A = \begin{pmatrix} -1 & \frac{1}{2} \\ \frac{1}{2} & c \end{pmatrix} \]

### Quadratic Forms and Surfaces

- **Quadratic Form** equations with variable `c` determine different types of surfaces:
  
  1. **For \( c = -1 \):**
     - Equation: \( z = -x^2 + xy - y^2 \)
     - Surface Type: Elliptic Paraboloid

  2. **For \( c = 0 \):**
     - Equation: \( z = -x^2 + xy \)
     - Surface Type: Hyperbolic Paraboloid

  3. **For \( c = 1 \):**
     - Equation: \( z = -x^2 + xy + y^2 \)
     - Surface Type: Hyperbolic Paraboloid

## Graphical Representations

- **Graphical Analysis**:
  - **Left Diagram**:
    - Shows elliptic and hyperbolic contours for values \( x^2 + xy + y^2 \) at different constants.
  
  - **Middle and Right Diagrams**:
    - Depict hyperbolic paraboloids under varying conditions (given by the values of \( c \)).
  
- **3D Surface Plots:**
  - **Left Plot**: Represents the elliptic paraboloid for \( c = -1 \).
  - **Middle Plot**: Represents the hyperbolic paraboloid for \( c = 0 \).
  - **Right Plot**: Represents the hyperbolic paraboloid for \( c = 1 \).

## Understanding Matrix A

- The matrix \( A \) is a representation of the quadratic form.
- The variable \( c \) alters the nature of the surface described by the quadratic equation in variables \( x \) and \( y \).

These concepts link inner products with quadratic forms and their geometric interpretations.
```

---

```markdown
# 03. From Inner Products to Quadratic Forms

## Definition and Matrix Representation

- **Matrix \( A \):**
  \[
  A = \begin{pmatrix}
  0 & -\frac{1}{2} \\
  -\frac{1}{2} & c
  \end{pmatrix}
  \]

## Quadratic Forms and Surfaces

- **For different values of \( c \):**

  - \( c = -1 \):
    - Formula: \( z = -xy - y^2 \)
    - Surface: Hyperbolic Paraboloid

  - \( c = 0 \):
    - Formula: \( z = -xy \)
    - Surface: Hyperbolic Paraboloid

  - \( c = 1 \):
    - Formula: \( z = -xy + y^2 \)
    - Surface: Hyperbolic Paraboloid

## Graphs and Visual Analysis

1. **Graphical Representations:**

   - **Top Section:**
     - Graphs illustrating conic sections in planes for different quadratic equations.
     - Notable Equations:
       - \( -xy - y^2 = -1 \)
       - \( xy = 0 \)
       - \( -xy + y^2 = 1 \)

   - **Bottom Section:**
     - 3D plots showing the hyperbolic paraboloid surfaces for each value of \( c \).
     - Visualization demonstrates curvature and shape variations with changes in \( c \).

```

---

```markdown
## 03. From Inner products to Quadratic forms

### Matrix Definition
- **Matrix A**:
  \[
  A = \begin{pmatrix} 
  0 & 0 \\ 
  0 & c 
  \end{pmatrix}
  \]

### Cases and Graphs
- **\( c = -1 \):**
  - Equation: \( z = -y^2 \)
  - Shape: Parabola
  - Graph Description: A downward-opening parabolic surface in 3D.
  
- **\( c = 0 \):**
  - Equation: \( z = 0 \)
  - Shape: Plane
  - Graph Description: A flat plane parallel to the xy-plane.
  
- **\( c = 1 \):**
  - Equation: \( z = y^2 \)
  - Shape: Parabola
  - Graph Description: An upward-opening parabolic surface in 3D.

### Graphical Representation
- The top right section of the page displays plots showing the effect of different values of \( c \).

#### Specific Graphs:
1. **\( c = -1 \):** 
   - The graph shows a parabolic curve opening downwards, plotted on a grid.
2. **\( c = 0 \):**
   - The graph features a flat plane.
3. **\( c = 1 \):**
   - The graph depicts a parabolic curve opening upwards.

### Visual Explanation
- The bottom row contains 3D plots corresponding to each scenario:
  - **Left Plot**: Downward-opening parabola when \( c = -1 \).
  - **Middle Plot**: Flat plane when \( c = 0 \).
  - **Right Plot**: Upward-opening parabola when \( c = 1 \).

### Conclusion
These visual representations help understand how changing the parameter \( c \) in matrix \( A \) transforms the quadratic form into different geometric shapes.
```

---

```markdown
## 03. From Inner Products to Quadratic Forms

### Matrix Definition
- **Matrix A**:
  \[
  A = \begin{pmatrix} 
  0 & \frac{1}{2} \\ 
  \frac{1}{2} & c 
  \end{pmatrix}
  \]

### Quadric Surfaces
- **For \( c = -1 \)**: 
  \[
  z = xy - y^2 \rightarrow \text{Hyperbolic Paraboloid}
  \]
  
- **For \( c = 0 \)**: 
  \[
  z = xy \rightarrow \text{Hyperbolic Paraboloid}
  \]
  
- **For \( c = 1 \)**: 
  \[
  z = xy + y^2 \rightarrow \text{Hyperbolic Paraboloid}
  \]

### Graphical Representations

1. **Graph and Diagram Analysis**:
   - **Plots** are shown at the top right, displaying the transformations of the quadratic forms as \( c \) changes.
   - Each plot represents the intersection curves for \( z = xy - y^2 \), \( z = xy \), and \( z = xy + y^2 \).

2. **3D Surface Plots**:
   - **Left Plot**: Displays the surface for \( z = xy - y^2 \).
   - **Middle Plot**: Displays the surface for \( z = xy \).
   - **Right Plot**: Displays the surface for \( z = xy + y^2 \).
   - These surfaces illustrate how changes in \( c \) affect the curvature.

### Key Concepts
- The form of the quadratic expression \( z = xy + ay^2 \) with varying \( a \) helps to visualize hyperbolic paraboloids.
- Understanding the effect of parameter \( c \) is crucial for determining the surface shapes and interrelationships.

### Visual Analysis
- Hyperbolic paraboloids are a type of surface that have parabolic sections in at least one direction.
- The changes in the parameter \( c \) result in different types of surface curvatures, all classified as hyperbolic paraboloids.

```

---

```markdown
## 03. From Inner Products to Quadratic Forms

### Core Concepts and Definitions

- **Matrix Representation:**
  \[
  A = \begin{pmatrix} 
  1 & -\frac{1}{2} \\ 
  -\frac{1}{2} & c 
  \end{pmatrix}
  \]

- **Quadratic Forms:**
  Describes equations of the form \( z = ax^2 + bxy + cy^2 \).

### Case Studies

- **\( c = -1 \):**
  \[
  z = x^2 - xy - y^2 \quad \rightarrow \quad \text{Hyperbolic Paraboloid}
  \]

- **\( c = 0 \):**
  \[
  z = x^2 - xy \quad \rightarrow \quad \text{Hyperbolic Paraboloid}
  \]

- **\( c = 1 \):**
  \[
  z = x^2 - xy + y^2 \quad \rightarrow \quad \text{Elliptic Paraboloid}
  \]

### Graphs and Diagrams

- **Graphical Analysis:**

  Above images depict:
  
  - Contours and 3D shapes of quadratic forms.
  - Transformation from one quadratic form to another by adjusting the parameter \( c \).

- **3D Surfaces:**

  - **Hyperbolic Paraboloid**: Saddle shape, occurs for \( c = -1 \) and \( c = 0 \).
  - **Elliptic Paraboloid**: Bowl shape, occurs for \( c = 1 \).

### Understanding Quadratic Forms

- Quadratic forms are determined by the coefficients \( a, b, c \) in the equation.
- The matrix \( A \), associated with these coefficients, influences the curvature and type of the paraboloid.
- Adjusting \( c \) alters the nature of the surface, providing insight into the geometry and properties of the surfaces represented.

### Analysis

- **Why Different Shapes?**

  The shape depends on the determinant and trace of the matrix \( A \).
  
  - **Determinant (\(\Delta\))**: Determines concavity and type (hyperbolic or elliptic).
  - **Trace**: Refers to the sum of the diagonal elements affecting stretching or compressing along axes.

```

---

```markdown
### 03. From Inner Products to Quadratic Forms

#### Matrix Representation
- **Matrix \( A \):**
  \[
  A = \begin{pmatrix} 1 & 0 \\ 0 & c \end{pmatrix}
  \]

#### Quadratic Forms Based on the Value of \( c \)
- **\( c = -1 \):** 
  \[
  z = x^2 - y^2 \quad \rightarrow \quad \text{Hyperbolic Paraboloid}
  \]

- **\( c = 0 \):** 
  \[
  z = x^2 \quad \rightarrow \quad \text{Parabola}
  \]

- **\( c = 1 \):** 
  \[
  z = x^2 + y^2 \quad \rightarrow \quad \text{Infinite Paraboloid}
  \]

#### Diagrams and Graphs

- **Upper Graphs (2D Plots):**
  - Show different level curves of quadratic forms.
  - **Left:** Hyperbolic paraboloid with hyperbolas.
  - **Center:** Parabola (straight lines).
  - **Right:** Infinite paraboloid with circular contours.

- **Lower 3D Graphs:**
  - **Left 3D Plot:** Depiction of a hyperbolic paraboloid.
  - **Center 3D Plot:** Shows a parabolic shape.
  - **Right 3D Plot:** Illustrates an infinite paraboloid.

These visuals and equations show how changing the constant \( c \) in the quadratic form affects the geometric shape of the surface represented by the equation.
```

---

```markdown
# 03. From Inner Products to Quadratic Forms

## Key Concepts

### Matrix Representation

- **Matrix A**:
  \[
  A = \begin{pmatrix} 
  1 & \frac{1}{2} \\ 
  \frac{1}{2} & c 
  \end{pmatrix}
  \]

### Quadratic Forms

- **General Form**: 
  \[ 
  z = x^2 + xy + cy^2 
  \]

### Types of Paraboloids

- **For different values of c**:
  - \( c = -1 \): 
    \[
    z = x^2 + xy - y^2 \rightarrow \text{Hyperbolic Paraboloid}
    \]
  - \( c = 0 \): 
    \[
    z = x^2 + xy \rightarrow \text{Hyperbolic Paraboloid}
    \]
  - \( c = 1 \): 
    \[
    z = x^2 + xy + y^2 \rightarrow \text{Elliptic Paraboloid}
    \]

## Graphical Representations

### Contour Plots

- **Contour plots illustrate the cross-sections of the surfaces for different values of c**:
  - Shown on a grid, each line or curve represents a constant value of \( z \).

### 3D Plots

- **3D Representations**:
  - Visual representation of each type of paraboloid depending on c.
  - Helps to understand the differences in curvature and structure.

The diagrams and 3D plots illustrate how the quadratic surface's nature changes with different values of \( c \). This understanding aids in comprehending how changes in the matrix affect the geometry of the output surface.
```

---

```markdown
# 04 Vector Spaces

## The Definitions You Didn't Know You Need

### Key Mathematicians in the Field:

- **Hermann Grassmann (1809 – 1877)**
- **David Hilbert (1862 – 1943)**
- **Stefan Banach (1892 – 1945)**

---

### Core Concepts:

- **Vector Spaces**: A fundamental concept in linear algebra, vector spaces are collections of vectors that can be scaled and added together under certain rules.

### Definitions:

1. **Vector**: An element of a vector space, often represented as a coordinate (e.g., in 2D or 3D).
   
2. **Field**: A set with two operations (addition and multiplication) satisfying arithmetic rules. Typically, real numbers or complex numbers.
   
3. **Linear Combination**: An expression made up of sums and scalar multiples of vectors.

### Core Properties of Vector Spaces:

- **Closure under Addition**: For any two vectors in the space, their sum is also in the space.
  
- **Closure under Scalar Multiplication**: For any vector in the space and any scalar, their product is also in the space.
  
- **Associativity and Commutativity of Addition**: Vector addition is both associative and commutative.
  
- **Existence of Additive Identity**: There exists a zero vector that, when added to any vector, returns the original vector.
  
- **Existence of Additive Inverses**: For every vector, there exists an inverse vector that sums to the zero vector.
  
- **Compatibility of Scalar Multiplication**: Scalar multiplication is compatible with field multiplication.
  
- **Identity Element of Scalar Multiplication**: Multiplying a vector by 1 does not change it.
  
- **Distributive Properties**: Scalar multiplication distributes over vector addition and over field addition.

### Examples:

1. **R² and R³**: Standard 2D and 3D vector spaces containing all ordered pairs/triples of real numbers.
   
2. **Polynomials**: The set of all polynomials with real coefficients can form a vector space.

### Key Concepts by Featured Mathematicians:

- **Hermann Grassmann**: Known for his work in abstract algebra and vector spaces.
  
- **David Hilbert**: Contributed to the foundations of functional analysis and spaces named after him (Hilbert spaces).
  
- **Stefan Banach**: Instrumental in developing the theory of Banach spaces, a type of vector space.

---

### Unifying Principle:

"Vector spaces allow for a systematic and abstract approach to problems in geometry and algebra by using linear combinations and fields to form coherent structures."

--- 

### Philosophical Insights:

"Do Good. Do Better." - Implies continuous learning and improvement through the exploration of mathematical structures such as vector spaces.
```

---

```markdown
# Mathematical Operations and Patterns

## Real Numbers

- **Addition Example:**
  - \(3.3 + 2.1 = 5.4\)
  - **Concept:** Adding two real numbers results in another real number.

- **Multiplication Example:**
  - \(0.5 \times (-3) = -1.5\)
  - **Concept:** Multiplying two real numbers results in another real number.

## Vectors

- **Addition Example:**
  - \(\begin{pmatrix} 3 \\ 2.4 \end{pmatrix} + \begin{pmatrix} 7.3 \\ -1 \end{pmatrix} = \begin{pmatrix} 10.3 \\ 1.4 \end{pmatrix}\)
  - **Condition:** Vectors must be of the same size.
  - **Concept:** Adding vectors of the same size results in another vector of the same size.

- **Multiplication Example:**
  - \(-2 \times \begin{pmatrix} -1 \\ 0.5 \end{pmatrix} = \begin{pmatrix} 2 \\ -1 \end{pmatrix}\)
  - **Concept:** Multiplying a vector by a scalar results in another vector of the same size.

## Matrices

- **Addition Example:**
  - \(\begin{pmatrix} 1 & 0 \\ 0 & 0 \\ 0 & -1 \end{pmatrix} + \begin{pmatrix} 0 & -1 \\ 0 & 1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ 0 & 1 \\ -1 & 0 \end{pmatrix}\)
  - **Condition:** Matrices must be of the same size.
  - **Concept:** Adding matrices of the same size results in another matrix of the same size.

- **Multiplication Example:**
  - \(\sqrt{3} \times \begin{pmatrix} 1 & 0 \\ -1 & 0 \\ 0 & 2 \end{pmatrix} = \begin{pmatrix} \sqrt{3} & 0 \\ -\sqrt{3} & 1 \\ 0 & 2\sqrt{3} \end{pmatrix}\)
  - **Concept:** Multiplying a matrix by a scalar results in another matrix of the same size.

## Functions

- **Addition Example:**
  - \(x^2 + 3x = x^2 + 3x\)
  - **Concept:** Adding two functions with the same domain results in another function with the same domain.

- **Multiplication Example:**
  - \(\pi \times e^{\sqrt{x}} = \pi e^{\sqrt{x}}\)
  - **Concept:** Multiplying a function by a scalar results in another function with the same domain.

## Generalization

- **Pattern Recognition:** 
  - Operations like addition and multiplication follow similar structural patterns across different mathematical objects (real numbers, vectors, matrices, functions).
  - Each operation yields a result of the same kind as the inputs, maintaining structural consistency.
```

---

```markdown
# 04. Vector Spaces

## Definition

A given set **V** is a vector space over a number set **K**, together with:

- An operation between two elements of **V**, denoted as ⊕.
- An operation between one element in **V** and a number in **K**, denoted as ⊗.

These operations must satisfy the following 9 axioms for all **X, Y, Z** in **V** and all **k, l** in **K**:

### The 5 Axioms for ⊕

1. **Closure**: \( X \oplus Y \in V \)
2. **Commutativity**: \( X \oplus Y = Y \oplus X \)
3. **Associativity**: \( (X \oplus Y) \oplus Z = X \oplus (Y \oplus Z) \)
4. **Identity Element**: There exists a \(0_V \in V\), called the null vector, such that \( X \oplus 0_V = X \)
5. **Inverse Element**: There exists an \((-X) \in V\), called an additive inverse, such that \( X \oplus (-X) = 0_V \)

### The 3 Axioms for ⊗

6. **Multiplicative Identity**: \( 1 \otimes X = X \)
7. **Distributivity over Scalars**: \( k \otimes X \in V \)
8. **Associativity of Scalar Multiplication**: \( (k \cdot l) \otimes X = k \otimes (l \otimes X) \)

### The Axiom Combining ⊕ and ⊗

9. **Distributivity over Vector Addition**: \( (k + l) \otimes (X \oplus Y) = (k \otimes X) \oplus (k \otimes Y) = (l \otimes X) \oplus (l \otimes Y) \)

### Notes

- The elements in **V** are called *vectors*.
```

---

```markdown
# Vector Spaces

## Examples

- **V** = *M<sub>n×n</sub>*, **K** = ℝ  
  **⊕** is the sum of matrices as defined, and **⊗** is the product of a matrix by a number.
  
  We need to prove the 9 axioms are true for all **A**, **B**, **C** ∈ *M<sub>n×n</sub>* and for all *x, y* ∈ ℝ:

  1. **A + B** ∈ *M<sub>n×n</sub>*, by definition.

  2. **A + B = B + A**, by definition: 
     - \((A + B)_{i,j} = a_{i,j} + b_{i,j} = b_{i,j} + a_{i,j} = (B + A)_{i,j}\)

  3. **(A + B) + C = A + (B + C)**, by definition.

  4. **0<sub>n×n</sub>** is the neutral element of the matrix sum.

  5. The matrix **M** such that *m<sub>i,j</sub> = -a<sub>i,j</sub>* is the additive inverse of **A**.

  6. **1A = A**, by definition.

  7. **xA** ∈ *M<sub>n×n</sub>*, by definition.

  8. **(xy)A = x(yA)**, by definition.

  9. **(x + y)(A + B) = xA + xB + yA + yB**, by definition.

- So, when it comes to vector spaces, matrices can be called vectors.
```

---

```markdown
# 04. Vector Spaces

### Notes

- **Assumption of Number Set**:
  - If the number set ℝ or ℂ is not specified, it will be assumed to be ℝ (the real numbers).

- **Practical Applications**:
  - Most applications in science and engineering use vector spaces over ℝ.
    - **Examples**: 
      - Vectors for spatial position in classical mechanics.
      - Functions for numerical approximation methods.

- **Applications over ℂ**:
  - Some fields use vector spaces over ℂ (complex numbers), beyond the scope of this course.
    - **Fields**: Quantum physics, electrical engineering.

- **General Definition**:
  - Vector spaces can be defined over other sets, like rational numbers (ℚ).
    - **Applications**: Computer science, cryptography.
  - These are less common but valid.

- **Practice and Conceptual Understanding**:
  - It's beneficial to explore operations like ⊕ and ⊗.
  - Determine if a set is a vector space (e.g., matrices in Mₘₓₙ).
  - Exercises may include these concepts, potentially appearing in exams.
```

---

```markdown
# 04 Vector Spaces

## Definition of a Subspace

- A non-empty subset **S** of a vector space **V** over a number set **K** is called a subspace of **V** if **S** is also a vector space over **K**. This requires using the same operations of addition (⊕) and scalar multiplication (⊗) as **V**.

## Theorem (The one that will save you time, so you must prove it)

- **S** is a subspace of **V** if and only if:

  \[
  (k \otimes X) \oplus (l \otimes Y) \in \mathbb{S}, \quad \forall X, Y \in \mathbb{S}, \forall k, l \in \mathbb{K}
  \]

## Note

- From now on, if the definitions and the context are clear, we will use `+` instead of ⊕, and `·` (or nothing) instead of ⊗.
```

---

```markdown
# 04. Vector Spaces

## Exercises

- **Vector Subspace Check**  
  Verify if the set \(\{ (a, b, 0, 0) \in \mathbb{R}^4, a, b \in \mathbb{R} \}\) is a vector subspace of \(\mathbb{R}^4\).

- **Symmetric Matrices**  
  Determine if the set of symmetric \((n \times n)\) matrices is a vector subspace of \(\mathcal{M}_{n \times n}\).

- **Positive Definite Matrices**  
  Determine if the set of positive definite \((n \times n)\) matrices is a vector subspace of \(\mathcal{M}_{n \times n}\).

- **Real Functions as Vector Space**  
  Prove that the set of real functions \(f: \mathbb{R} \to \mathbb{R}\), with the natural definitions of sum \((f + g)(x) = f(x) + g(x)\), and of product by a number \((kf)(x) = k(f(x))\), forms a vector space.

- **Polynomials of Degree Less Than 6**  
  Determine if the set of polynomials of degree less than 6 is a vector subspace of the space of real functions.

- **Polynomials of Degree Equal to 6**  
  Determine if the set of polynomials of degree equal to 6 is a vector subspace of the space of real functions.
```

---

```markdown
# 04. Vector Spaces

## Key Concepts

### Periodic Table of Elements

The periodic table is a systematic arrangement of elements in a tabular format, illustrating recurring ("periodic") trends in the properties of elements.

#### Categories of Elements

1. **Alkali Metal**: Highly reactive metals found in Group 1 of the periodic table (e.g., Hydrogen, Lithium, Sodium, Potassium).
2. **Alkaline Earth Metal**: Found in Group 2; less reactive than alkali metals (e.g., Beryllium, Magnesium, Calcium).
3. **Transition Metal**: Found in Groups 3-12; these metals can form multiple oxidation states (e.g., Iron, Copper, Gold).
4. **Lanthanide**: Found in the series from Lanthanum to Lutetium (e.g., Lanthanum, Cerium).
5. **Actinide**: A series of radioactive elements from Actinium to Lawrencium (e.g., Uranium, Thorium).
6. **Metal**: A broad category that includes alkali metals, alkaline earth metals, transition metals, lanthanides, and actinides.
7. **Metalloid**: Elements with properties intermediate between metals and nonmetals (e.g., Boron, Silicon).
8. **Nonmetal**: Elements primarily found in groups 14-16 that are not metals (e.g., Oxygen, Nitrogen).
9. **Halogen**: Highly reactive elements found in Group 17 (e.g., Fluorine, Chlorine).
10. **Noble Gas**: Inert gases in Group 18, very low reactivity (e.g., Helium, Neon, Argon).
11. **Transactinide and Unknowns**: Elements beyond actinides, many of which are synthetic and not well understood.

## Diagram Explanation

The periodic table visual presented categorizes elements using different colors to indicate their elemental group as described above. The columns are labeled by groups, and rows are labeled by periods which reflect the electron configuration and recurring chemical properties. 

- **Groups**: Columns of the table that contain elements with similar valence electron configuration and properties.
- **Periods**: Rows of the table; the period number is the highest energy level that is occupied by electrons.

## Vector Spaces (General Concept)

While not directly related to the periodic table, vector spaces are a fundamental concept in linear algebra:
- A vector space is a collection of vectors, which may be added together and multiplied by numbers, called scalars.
- Scalars are usually real numbers, but this can vary depending on the field of study.

### Vector Space Properties

1. **Addition**: The sum of any two vectors is a vector in the space.
2. **Scalar Multiplication**: The product of any vector and scalar is a vector in the space.
3. **Zero Vector**: There exists a vector in the space that, when added to any vector, returns the same vector.
4. **Inverse Elements**: For any vector, there is another vector such that their sum is the zero vector.

This outline should provide the necessary study material to understand the classification and organization of elements in the periodic table, as well as introduce the basic properties of vector spaces.
```

---

```markdown
# 04. Vector Spaces

---

## Key Concepts

- **Elements and Matter**: 
  - The elements are the basis of matter.
  - This implies that elements are the building blocks of matter, meaning all matter consists of different combinations of elements.

  ![Periodic Table](image-of-periodic-table-described-visually) ![Molecular Structure](image-of-molecular-structure-described-visually)

## Basis of Vector Spaces

- **Vectors as Building Blocks of \( \mathbb{R}^3 \)**:
  - The set of vectors: 
    \[
    \left\{
    \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, 
    \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, 
    \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} 
    \right\}
    \]
    is a basis of \( \mathbb{R}^3 \).

- **Meaning**:
  - These three vectors are the building blocks of \( \mathbb{R}^3 \).
  - \( \mathbb{R}^3 \) consists of different combinations (specifically linear combinations) of these three vectors.

  ![Basis of R3](image-of-matrix-vectors-described-visually)

## Formula and Explanation

- **Basis Definition**:
  - A basis of a vector space is a set of vectors that are linearly independent and span the entire space.

- **Example**:
  - For \( \mathbb{R}^3 \), the vectors
    \[
    \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, 
    \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, 
    \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}
    \]
    form a standard basis.
```

---

```markdown
# 04. Vector Spaces

## Definition: Span and Spanning Sets

- **Span of a Set**: For a given set \( \mathcal{S} = \{V_1, \ldots, V_m\} \subseteq \mathbb{V} \), the span of \( \mathcal{S} \) is the set of all linear combinations of vectors in \( \mathcal{S} \):
  \[
  \text{span}(\mathcal{S}) = \left\{ \sum_{i=1}^{m} a_i V_i = a_1 V_1 + a_2 V_2 + \cdots + a_m V_m \mid a_i \in \mathbb{K} \right\}
  \]
- **Spanning Set**: If a set \( \mathcal{S} \subseteq \mathbb{V} \) is equal to the span of a set \( \mathcal{S} \), i.e., \( \mathcal{S} = \text{span}(\mathcal{S}) \), then \( \mathcal{S} \) is the spanning set, and \( \mathcal{S} \) is said to be spanned by \( \mathcal{S} \).

## Notes

- While \( \mathcal{S} = \{V_1, \ldots, V_m\} \subseteq \mathbb{V} \) is a finite set (only \( m \) elements), \(\text{span}(\mathcal{S})\) is an infinite set.
- **Span may not be the whole vector space**: As an example, \(\text{span}(\{(1, 2, 0), (0, 1, -1)\}) \neq \mathbb{R}^3\), but \(\text{span}(\mathcal{S})\) is always a vector subspace.
- **Prove it**: Demonstrate that \(\text{span}(\mathcal{S})\) is a vector subspace.

```

---

```markdown
## 04. Vector Spaces. Basis

### Definition. Basis and Dimension of a Vector Space

- **Basis**: A set of vectors in a vector space \( \mathbb{V} \) over \( \mathbb{K} \), \( \mathcal{B} = \{V_1, ..., V_m\} \), is called a basis of \( \mathbb{V} \) if the following two conditions are met:
  - \( \mathcal{B} \) is a linearly independent set.
  - \( \text{span}(\mathcal{B}) = \mathbb{V} \)

- **Dimension**: The dimension of a vector space \( \mathbb{V} \) is the number of vectors that form any basis of \( \mathbb{V} \).
  - All bases of \( \mathbb{V} \) have the same number of vectors. You can prove this using **reductio ad absurdum**.
```

---

```markdown
# 04. Vector spaces. Basis

## Exercise

**Task:** Let \( \mathcal{B} = \left\{ \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix}, \begin{pmatrix} 0 & -4 \\ 0 & 0 \end{pmatrix}, \begin{pmatrix} 0 & 0 \\ 7 & 0 \end{pmatrix}, \begin{pmatrix} 0 & 0 \\ 0 & 0.5 \end{pmatrix} \right\} \); prove that \( \mathcal{B} \) is a basis of \( \mathcal{M}_{2 \times 2} \).

### Key Concepts:

- **Basis:** A set of vectors that are linearly independent and span the vector space.

- **Linearly Independent:** 

  \[
  a_1 \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix} + a_2 \begin{pmatrix} 0 & -4 \\ 0 & 0 \end{pmatrix} + a_3 \begin{pmatrix} 0 & 0 \\ 7 & 0 \end{pmatrix} + a_4 \begin{pmatrix} 0 & 0 \\ 0 & 0.5 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}
  \]

  \[
  \Leftrightarrow 
  \begin{pmatrix} 2a_1 & -4a_2 \\ 7a_3 & 0.5a_4 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \Rightarrow a_1 = a_2 = a_3 = a_4 = 0
  \]

- **Span:**

  \[
  \text{span}(\mathcal{B}) = \mathcal{M}_{2\times 2}
  \]

  Since it is obvious that \( \text{span}(\mathcal{B}) \subseteq \mathcal{M}_{2 \times 2} \), we only need to prove that \( \mathcal{M}_{2 \times 2} \subseteq \text{span}(\mathcal{B}) \), i.e., any \( M \in \mathcal{M}_{2 \times 2} \) can be written as a linear combination of the vectors of \( \mathcal{B} \).

### Example:

- **Matrix Representation:**

  \[
  M = \begin{pmatrix} m_{1,1} & m_{1,2} \\ m_{2,1} & m_{2,2} \end{pmatrix} = \begin{pmatrix} 2\frac{m_{1,1}}{2} & -4\frac{m_{1,2}}{-4} \\ 7\frac{m_{2,1}}{7} & 0.5\frac{m_{2,2}}{0.5} \end{pmatrix}
  \]

  \[
  = \frac{m_{1,1}}{2}\begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix} + \frac{m_{1,2}}{-4} \begin{pmatrix} 0 & -4 \\ 0 & 0 \end{pmatrix} + \frac{m_{2,1}}{7} \begin{pmatrix} 0 & 0 \\ 7 & 0 \end{pmatrix} + \frac{m_{2,2}}{0.5} \begin{pmatrix} 0 & 0 \\ 0 & 0.5 \end{pmatrix}
  \]
```

---

```markdown
# 04. Vector Spaces. Basis

## Examples

- The standard (aka **canonical**) basis of \( \mathbb{R}^n \) is 

  \[
  \left\{
  \begin{pmatrix}
  1 \\
  0 \\
  0 \\
  \vdots \\
  0
  \end{pmatrix},
  \begin{pmatrix}
  0 \\
  1 \\
  0 \\
  \vdots \\
  0
  \end{pmatrix},
  \ldots,
  \begin{pmatrix}
  0 \\
  0 \\
  0 \\
  \vdots \\
  1
  \end{pmatrix}
  \right\}
  \]

- The standard (aka **canonical**) basis of \( \mathbb{M}_{m \times n} \) is 

  \[
  \left\{
  \begin{pmatrix}
  1 & 0 & \cdots & 0 \\
  0 & 0 & \cdots & 0 \\
  \vdots & \vdots & \ddots & \vdots \\
  0 & 0 & \cdots & 0
  \end{pmatrix},
  \begin{pmatrix}
  0 & 1 & \cdots & 0 \\
  0 & 0 & \cdots & 0 \\
  \vdots & \vdots & \ddots & \vdots \\
  0 & 0 & \cdots & 0
  \end{pmatrix},
  \ldots,
  \begin{pmatrix}
  0 & 0 & \cdots & 0 \\
  0 & 0 & \cdots & 0 \\
  \vdots & \vdots & \ddots & \vdots \\
  0 & 0 & \cdots & 1
  \end{pmatrix}
  \right\}
  \]
```

---

```markdown
# 04. Vector Spaces. Basis

## Theorem (Basis Theorem)

If **V** is an *n*-dimensional vector space, then the following statements are true:

- **Linearly Dependent Vectors:**
  - Any set of more than *n* vectors in **V** must be linearly dependent.
  
- **Spanning V:** 
  - Any set of less than *n* vectors cannot span **V**.

- **Basis Conditions:**
  - If a set **S** contains *n* elements of **V** and `span(S) = V`, then **S** is a basis for **V**.
  - If a set **S** contains *n* elements of **V** and **S** is linearly independent, then **S** is a basis for **V**.

## Hint for the Proof

Since the dimension of **V** is *n*, there exists at least a basis **B** of **V** that consists of *n* linearly independent vectors. Then prove the statements by contradiction.
```

---

```markdown
## 04. Vector Spaces. Basis

### Theorem: Unique Representation Theorem

- A set of **n** vectors **B** = {X₁, X₂, ..., Xₙ} in a vector space **V** over **K** is a basis for **V** if and only if any vector in **V** can be expressed as a unique linear combination of the vectors in **B**.

- **Mathematically**, for any **Y** ∈ **V**, there exist unique numbers a₁, a₂, ..., aₙ ∈ **K** such that:

  \[
  Y = a₁X₁ + a₂X₂ + \cdots + aₙXₙ
  \]

- **Proof Strategy**: This can be proven by contradiction, similar to many other theorems.

### Notes

- In many applications, **B** = {X₁, X₂, ..., Xₙ} is said to define a **coordinate system**. 

- The unique values a₁, a₂, ..., aₙ are called the **coordinates** of **Y** in the basis **B**.
```

---

```markdown
## 04. Vector Spaces. Basis

### Fun Facts

- **Vector Space of Dimension n**:
  - A vector space of dimension \( n \) is like an alphabet of just \( n \) letters.
  - Words and sentences are just linear combinations of those letters.

- **Translation**:
  - Translation is not an issue: you only need to know how to translate every letter from one alphabet to the other, _et voilà_! You are fluent in a new language.

- **Languages and Vector Spaces**:
  - Therefore, all languages are pretty much the same, believe it or not (in the Math world ruled by vector spaces, of course).

- **Speaking Any Language**:
  - You can speak the language you want if the number of letters is the right one.

### Example

- **Vector Spaces of Dimension 4**:
  - All vector spaces of dimension 4 are like \(\mathbb{R}^4\).

- **Polynomials**:
  - The polynomials of degree up to 3, \( a_0 + a_1 x + a_2 x^2 + a_3 x^3 \), form a subspace of the space of real functions, of dimension 4. Therefore, you can imagine each polynomial of degree up to 3 as a vector in \(\mathbb{R}^4\): \((a_0, a_1, a_2, a_3)\).
```

---

```markdown
# 04. Vector Spaces. Let's Stick to \(\mathbb{R}^n\)

## What Bases Are For

- **Basis Definition**: Let \(\{E_1, \ldots, E_n\}\) be a basis of \(\mathbb{R}^n\). By the Unique Representation Theorem (URT), any vector \(X \in \mathbb{R}^n\) can be expressed as:
  \[
  X = x_1E_1 + \cdots + x_nE_n
  \]

- **Linear Function**: If we take a linear function \(f: \mathbb{R}^n \to \mathbb{R}^n\), we know that:
  \[
  f(X) = f(x_1E_1 + \cdots + x_nE_n) = x_1f(E_1) + \cdots + x_nf(E_n)
  \]
  - To calculate \(f(X)\), we only need to know \(f(E_i), i = 1 \ldots n\).

- **Transformation Matrix**: 
  - Define \(F_1 = f(E_1), F_2 = f(E_2), \ldots, F_n = f(E_n)\).
  - Let \(F \in \mathbb{M}_{n \times n}\) be the matrix whose \(i^{th}\) column is \(F_i\).

## Theorem

- **Result**: Using the previous notation, \(f(X) = FX\).
```

---

```markdown
## 04. Vector Spaces. Matrices Again

### An Example

**Defining a Function:**

- **Function \( f \):**

  \[
  f \begin{pmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{pmatrix} = \begin{pmatrix} x_1 - x_2 + x_3 \\ -2x_2 + \frac{x_3}{5} \\ -3x_4 \\ 0 \end{pmatrix}
  \]

- Consider the standard basis, and calculate \( f \) on them:

  \[
  f \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}, \quad f \begin{pmatrix} 0 \\ 1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} -1 \\ -2 \\ 0 \\ 0 \end{pmatrix}, \quad f \begin{pmatrix} 0 \\ 0 \\ 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ \frac{1}{5} \\ 0 \\ 0 \end{pmatrix}, 
  \]
  \[
  f \begin{pmatrix} 0 \\ 0 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ -3 \\ 0 \end{pmatrix}
  \]

- **Matrix Representation \( F \):**

  \[
  F = \begin{pmatrix} 1 & -1 & 1 & 0 \\ 0 & -2 & \frac{1}{5} & 0 \\ 0 & 0 & 0 & -3 \\ 0 & 0 & 0 & 0 \end{pmatrix}
  \]

**Linear Function Exploration:**

- **Key Investigations:**
  - How much is \( f((-1 \quad 2 \quad 0 \quad 4)^T)? \)
  - How do \( X \), such that \( f(X) = 0_n \), look like?

- **Benefits:**
  - Enables focus on the study of matrices.
  - Provides insight into linear functions.
```

---

```markdown
# 04. Vector Spaces. Matrices Again

## A Geometrical Example

### Matrix Transformation

- Let \( F = \begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix} \).
  - This transformation demonstrates the following effects:
    - \( f \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} -1 \\ 0 \end{pmatrix} \)
    - \( f \begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \)

### Effects of Matrix \( F \)

- **Horizontal Lines**: Change their sign.
- **Vertical Lines**: Remain unchanged.

### Application Question

- **Question**: What would be the result of applying \( F \) to a house like this?
  - A house construct, represented on a graph.

### Exploring Other Matrix Transformations

#### Transformation by \( G \)

- Define the linear function by \( G = \begin{pmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{pmatrix} \).

  - **Hint**:
    - \( \cos \left( \frac{\pi}{6} \right) = \frac{\sqrt{3}}{2} \)
    - \( \sin \left( \frac{\pi}{6} \right) = \frac{1}{2} \)

#### Transformation by \( H \)

- Define the linear function by \( H = \begin{pmatrix} \frac{\sqrt{3}}{2} & \frac{\sqrt{3}}{2} \\ \frac{1}{2} & \frac{1}{2} \end{pmatrix} \).

### Graph Explanation

- **Vertices**:
  - \((0, 0)\), \((4, 0)\), \((7, 1)\), \((7, 4)\), \((5, 5)\), \((2, 4)\), \((0, 3)\), \((4, 3)\)
- A graphical representation shows the house shape with points labeled.

This slide outlines the concepts of vector spaces and transformations using matrices, particularly focusing on the geometric effects these transformations have on shapes.
```

---

```markdown
# 04. Vector Spaces. Bases and Matrices

## Coordinates of a Vector in a Basis

- **Objective:** Find the coordinates of a vector in a basis \( \mathcal{B} = \{B_1, B_2, \ldots, B_n\} \subset \mathbb{R}^n \).

- **Problem:** Given \( Y \in \mathbb{R}^n \), determine the values \( x_1, \ldots, x_n \) such that \( Y = x_1B_1 + \cdots + x_nB_n \).

- **Approach:** 
  - Recognize this as a linear function.
  - Use matrices to solve the problem.
  - Construct the matrix \( M \in \mathcal{M}_{n \times n} \) such that:
    \[
    MY = 
    \begin{pmatrix}
    x_1 \\
    \vdots \\
    x_n
    \end{pmatrix}
    \]

- **Explanation:**
  - Coordinates of \( B_i \) under \( \mathcal{B} \) will be zero everywhere except the \( i^{th} \) position.
  - With \( \mathcal{B} \) as the matrix whose \( i^{th} \) column is \( B_i \), we know that:
    \[
    MB = I_n \quad \text{or} \quad M = B^{-1}
    \]

- **Conclusion:** 
  - Finding \( X = 
  \begin{pmatrix}
  x_1 \\
  \vdots \\
  x_n
  \end{pmatrix}
  \) is equivalent to solving the system of equations:
  \[
  BX = Y
  \]

- **Need an example?**
```

---

```markdown
# 04. Vector Spaces. Matrices Again

## Going Beyond

- **Linear Function and Matrix Dimension**
  - Consider a linear function \( f : \mathbb{R}^n \rightarrow \mathbb{R}^m \).
  - The dimension of the corresponding matrix, \( F \), will be \( (m \times n) \).
  - \( n \) columns (the \( i^{th} \) column of \( F \), \( F_i \), is \( f(E_i) \), where \( E_i \) is the \( i^{th} \) vector of a basis of \( \mathbb{R}^n \)).

- **Matrix Representation**
  - \( FX = f(X) = f(\sum_{i=1}^n x_i E_i) = \sum_{i=1}^n x_i f(E_i) = \sum_{i=1}^n x_i F_i \)

- **Vector Space Definition**
  - \( \{ FX : X \in \mathbb{R}^n \} = span(\{ F_1, ..., F_n \}) \)
  - Therefore, any matrix \( F \) defines a vector space: the spanning set of its columns.

- **Key Insight**
  - Any composition of linear functions, combined with any basis change, can be expressed as just matrix products!
```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

## Definitions: Two Fundamental Spaces of a Matrix

- **Column Space**:
  - The column space of a matrix \( F \in \mathbb{M}_{m \times n} \), denoted as \( \text{Col}(F) \), is the spanning set of its column vectors.
  - \( \text{Col}(F) \subseteq \mathbb{R}^m \)

- **Row Space**:
  - The row space of a matrix \( F \in \mathbb{M}_{m \times n} \), denoted as \( \text{Row}(F) \), is the column space of the transpose of \( F \), \( \text{Col}(F^T) \).
  - It is the spanning set of the row vectors of \( F \).
  - \( \text{Row}(F) \subseteq \mathbb{R}^n \)

## Examples

- Let 
  \[
  A = \begin{pmatrix}
  1 & 2 & -1 & 2 \\
  2 & -1 & 8 & 9 \\
  -3 & -5 & 1 & -7 
  \end{pmatrix}
  \]

  - **Tasks**:
    - Find the equations defining \( \text{Col}(A) \) and \( \text{Row}(A) \).
    - Find a basis for \( \text{Col}(A) \) and for \( \text{Row}(A) \).
    - Determine the dimensions of these vector spaces.
```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

### Matrix Transformation and Vector Spaces

- **Matrix \( H = \begin{pmatrix} \frac{\sqrt{3}}{2} & \frac{\sqrt{3}}{2} \\ \frac{1}{2} & \frac{1}{2} \end{pmatrix} \):** 
  - Recognize the given matrix \( H \).
  - **Column Space \( \text{Col}(H) \)** and **Row Space \( \text{Row}(H) \):** 
    - Understand and determine the column and row spaces of matrix \( H \).

### Transformation Effects

- **What happened to the house?**
  - Analyze the transformation effect of matrix \( H \) on the given shape (house).

- **Vector Transformation with \( V = \begin{pmatrix} 1 \\ -1 \end{pmatrix} \):**
  - Determine where this vector \( V \) will lie after being transformed by matrix \( H \).

- **Analysis of Directions:**
  - Consider if other directions will undergo similar transformations.

- **Row Space Vector Comparison:**
  - Compare a vector in \( \text{Row}(H) \) with \( V \).
  - Identify and observe any key differences or similarities.

### Graph/Diagram Analysis

- The graph shows a transformation:
  - **Initial Coordinates:** (0, 0), (4, 0), (7, 1), (7, 4)
  - **Transformed Coordinates:** (0, 3), (2, 4), (4, 3), (5, 5)

- **Observation:**
  - Notice how the shape's vertices have moved. 
  - The transformation applied reflects a matrix operation's typical morphing effect on geometric shapes.

```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

## Definitions. Two More Fundamental Spaces of a Matrix

- **The Null Space (or the Kernel) of a Matrix**  
  For a matrix \( F \in \mathcal{M}_{m \times n} \), the Null space, denoted \( \text{Null}(F) \), is defined as:
  \[
  \{ X \in \mathbb{R}^n \mid FX = 0_m \}
  \]
  - \( \text{Null}(F) \) is a vector subspace of \( \mathbb{R}^n \).

- **The Left Null Space of a Matrix**  
  For a matrix \( F \in \mathcal{M}_{m \times n} \), the Left Null space is denoted \( \text{Null}(F^T) \).
  - \( \text{Null}(F^T) \) is a vector subspace of \( \mathbb{R}^m \).

## Example

- **Determine the 4 fundamental spaces of** 
  \[
  A = \begin{pmatrix} 1 & 1 \\ 2 & 1 \\ 1 & 3 \end{pmatrix}
  \]

```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

## The Fundamental Theorem of Linear Algebra

### Definitions

- **Let \( A \in M_{m \times n} \):**
  - **Null Space of \( A \):**
    - The set of all vectors in \( \mathbb{R}^n \) that are orthogonal to every vector in its row space.
  - **Left Null Space of \( A \):**
    - The set of all vectors in \( \mathbb{R}^m \) that are orthogonal to every vector in its column space.

### Decompositions

- **For any \( X \in \mathbb{R}^n \):** 
  - There exist vectors \( X_R \in \text{Row}(A) \) and \( X_N \in \text{Null}(A) \) such that:
    \[
    X = X_R + X_N
    \]

- **For any \( Y \in \mathbb{R}^m \):**
  - There exist vectors \( Y_C \in \text{Col}(A) \) and \( Y_L \in \text{Null}(A^T) \) such that:
    \[
    Y = Y_C + Y_L
    \]

## Another Useful Theorem

- **Dimensions and Ranks:**
  - \[
  \text{dim(Col}(A)) = \text{dim(Row}(A)) \quad (\text{aka the rank of } A)
  \]
  - \[
  \text{dim(Null}(A)) + \text{dim(Row}(A)) = n
  \]
  - \[
  \text{dim(Null}(A^T)) + \text{dim(Col}(A)) = m
  \]
```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

## A Schematic Representation of the Theorems

### Key Concepts:

- **Vector Spaces**: A set of vectors where vector addition and scalar multiplication are defined.
- **Fundamental Spaces of a Matrix**: 

  1. **Row Space (Row(A))**: The set of all linear combinations of the row vectors of a matrix.
     - **Dimension**: `dim k`
  
  2. **Column Space (Col(A))**: The set of all linear combinations of the column vectors of a matrix.
     - **Dimension**: `dim k`
  
  3. **Null Space (Null(A))**: The set of all solutions to the homogeneous equation `Ax = 0`.
     - **Dimension**: `dim n - k`
  
  4. **Left Null Space (Null(A^T))**: The set of all solutions to the homogeneous equation `A^T y = 0`.
     - **Dimension**: `dim m - k`

### Diagram Explanation:

- **Left Diagram**:
  - **Space**: `ℝ^n`
  - **Vectors**: 
    - **X** is represented as a sum: `X = X_R + X_N`
      - **X_R**: Component in Row(A)
      - **X_N**: Component in Null(A)
  - **Dimensions**:
    - **Row(A)**: `dim k`
    - **Null(A)**: `dim n - k`

- **Right Diagram**:
  - **Space**: `ℝ^m`
  - **Vectors**:
    - **Y** is represented as a sum: `Y = Y_C + Y_L`
      - **Y_C**: Component in Col(A)
      - **Y_L**: Component in Null(A^T)
  - **Dimensions**:
    - **Col(A)**: `dim k`
    - **Null(A^T)**: `dim m - k`

### Theorems Represented:

- The diagrams provide a schematic representation of the relationships and decompositions of vector spaces associated with matrices. This illustrates how any vector can be decomposed into components within the row space, null space, column space, and left null space of a matrix.

### Additional Information:

- **Orthogonality**:
  - Components in Null(A) are orthogonal to Row(A).
  - Components in Null(A^T) are orthogonal to Col(A).

- **Applications**:
  - These fundamental spaces are essential in solving linear equations, understanding the rank-nullity theorem, and analyzing the properties of linear transformations.

```

---

```markdown
# 04. Vector Spaces. Fundamental Spaces

## (Part of the) Proof

To show that the Null space of \( A \) (Null(\( A \))) is equal to the set:

\[
\{ X \in \mathbb{R}^n | B \cdot X = 0, \forall B \in \text{Row}(A) \}
\]

we aim to prove that the first set is part of the second one, and vice versa.

- **First Direction:**
  - If \( N \in \text{Null}(A) \):
    - \( AN = 0_m \Rightarrow Y^T AN = 0, \forall Y \in \mathbb{R}^m \Rightarrow (A^T Y)^T N = 0, \forall Y \in \mathbb{R}^m \)
    - \((A^T Y) \cdot N = 0, \forall Y \in \mathbb{R}^m \Rightarrow B \cdot N = 0, \forall B \in \text{Row}(A)\)
    - Therefore, \( N \in \{ X \in \mathbb{R}^n | B \cdot X = 0, \forall B \in \text{Row}(A) \} \)

- **Second Direction:**
  - If \( N \in \{ X \in \mathbb{R}^n | B \cdot X = 0, \forall B \in \text{Row}(A) \} \):
    - \( B \cdot N = 0, \forall B \in \text{Row}(A) \)
    - \((A^T Y) \cdot N = 0, \forall Y \in \mathbb{R}^m \Rightarrow Y^T AN = 0, \forall Y \in \mathbb{R}^m \)

- If \( AN \neq 0_m \), then there exists a row of \( AN \) (say the \( i^{th} \) one) different from zero (let's say, it equals \( x \)); but then, by choosing the vector \( Y \) whose rows are all zero except the \( i^{th} \) one set to 1, we have \( Y^T AN = x \neq 0 \).

- The other three parts of the Fundamental Theorem of Linear Algebra are proven similarly.
```

---

```markdown
# 04. Vector spaces. Fundamental spaces

### Key Concepts

- For any vector \( X \in \mathbb{R}^n \), there exist vectors \( X_R \in \text{Row}(A) \) and \( X_N \in \text{Null}(A) \) such that:
  \[
  X = X_R + X_N
  \]

#### Row Space Representation
- \( X_R \) can be expressed in terms of a basis of \(\text{Row}(A)\):
  \[
  X_R = \sum_{i=1}^{d} r_i R_i
  \]
  where \( d \) is the dimension of \(\text{Row}(A)\), and \(\{R_1, \ldots, R_d\}\) is a basis.

#### Null Space Representation
- \( X_N \) can be expressed in terms of a basis of \(\text{Null}(A)\):
  \[
  X_N = \sum_{i=1}^{n-d} n_i N_i
  \]
  where \(\{N_1, \ldots, N_{n-d}\}\) is a basis.

#### Orthogonality Condition
- The vectors \( R_i \) and \( N_j \) are orthogonal:
  \[
  R_i \cdot N_j = 0, \quad \forall i \in \{1, \ldots, d\}, \quad j \in \{1, \ldots, n-d\}
  \]

### Column Space and Left Null Space

- For any vector \( Y \in \mathbb{R}^m \), there exist vectors \( Y_C \in \text{Col}(A) \) and \( Y_L \in \text{Null}(A^T) \) such that:
  \[
  Y = Y_C + Y_L
  \]

- The same principles apply to the bases of \(\text{Col}(A)\) and \(\text{Null}(A^T)\).

### Question
- Could a basis of \(\mathbb{R}^n\), \( B = \{B_1, \ldots, B_n\} \), be found such that:
  \[
  B_i \cdot B_j = 0?
  \]
```

---

```markdown
# Vector Spaces: Orthonormal Bases and Projections

## Definitions

- **Orthogonal Set**:
  - A set of \( k \) vectors \(\{X_1, X_2, ..., X_k\} \subset \mathbb{R}^n\) is an orthogonal set if \( X_i \cdot X_j = 0 \) for all \( i \neq j \).
  - **Example**: 
    \[
    \left\{ \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \begin{pmatrix} 0 \\ 3 \\ 0 \end{pmatrix} \right\} \subset \mathbb{R}^3 
    \]
    is an orthogonal set.

- **Orthonormal Set**:
  - A set of \( k \) vectors \(\{\widehat{X_1}, \widehat{X_2}, ..., \widehat{X_k}\} \in \mathbb{R}^n\) is called an orthonormal set if it is an orthogonal set and \(\|\widehat{X_i}\| = 1\), for all \( i \in \{1, ..., k\} \).
  - **Note**: Any orthogonal set \(\{X_1, X_2, ..., X_k\}\) not containing the null vector can be transformed into an orthonormal set by dividing each \( X_i \) by its norm \(\|X_i\|\). This is called normalization.
    - **Formula for Normalized Vector**:
      \[
      \widehat{X_i} = \frac{1}{\|X_i\|} X_i
      \]
  - **Example**:
    \[
    \left\{ \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} \right\} \subset \mathbb{R}^3
    \]
    is an orthonormal set.
  - The **standard basis** in \(\mathbb{R}^3\), commonly referred to as \(\{\mathbf{i}, \mathbf{j}, \mathbf{k}\}\) in science and engineering, is an orthonormal set.
```

---

```markdown
# 04. Vector Spaces. Orthonormal Bases and Projections

## Theorem

- **Statement**: Any orthonormal set of vectors is linearly independent.
- **Proof Outline**: Take a linear combination of them being equal to \( \mathbf{0}_n \).

## Definition

- **Orthonormal Basis**: 
  - If \( \mathcal{B} = \{ \hat{\mathbf{X}}_1, \hat{\mathbf{X}}_2, \ldots, \hat{\mathbf{X}}_k \} \) in \( \mathbb{R}^n \) is an orthonormal set and if \( \mathcal{B} \) is a basis for a subspace \( \mathcal{S} \) of \( \mathbb{R}^n \), then \( \mathcal{B} \) is called an orthonormal basis for \( \mathcal{S} \).

### Example:
- Set \( \{ \mathbf{L}, \mathbf{M} \} = \left\{ \frac{1}{\sqrt{5}} \begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix}, \frac{1}{\sqrt{5}} \begin{pmatrix} 0 \\ -2 \\ 1 \end{pmatrix} \right\} \) 
  - This is an orthonormal basis for span \( \left\{ \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} \right\} \).
```

---

```markdown
# 04. Vector Spaces. Orthonormal Bases and Projections

## Theorem: Orthonormal Decomposition

- If **B** = {**X̂**₁, **X̂**₂, ..., **X̂**ₖ} in ℝⁿ is an orthonormal basis for a subspace **S** of ℝⁿ and **Y** ∈ **S**, then:

  \[
  Y = a₁\mathbf{X̂}_1 + a₂\mathbf{X̂}_2 + \cdots + aₖ\mathbf{X̂}_k
  \]

  where \( a_i = \mathbf{X̂}_i \cdot \mathbf{Y} \), \( i \in \{1, ..., k\} \).

- \((a₁, ..., aₖ)\) are the **coordinates** of **Y** with respect to **B**.

## Proof

- Since **B** is a basis of **S**, any vector can be written in a unique way as a linear combination of the vectors of **B**; then orthonormality ensures:

  \[
  a_i = \mathbf{X̂}_i \cdot \mathbf{Y}
  \]

## Example

- The orthonormal decomposition of:

  \[
  Y = \begin{pmatrix} 0 \\ 5 \\ -4 \end{pmatrix}
  \]

  under the standard basis is:

  \[
  5\mathbf{J} - 4\mathbf{K}
  \]
```

---

```markdown
# 04. Vector Spaces. Orthonormal Bases and Projections

## Applications

- **Orthonormal Bases in Data Analysis**
  - Utilized in the analysis of multivariate data in statistics, such as:
    - Principal Component Analysis (PCA)
    - Analysis of correlation matrices

- **Solving Problems with Orthonormal Bases**
  - Solutions to problems can be achieved more easily in a coordinate system using an orthonormal basis.
  - These bases and their methods are crucial across various fields.

- **Example: Geographic Coordinate Systems**
  - When working with Earth's surface:
    - Use of angular coordinate system (radius, latitude, longitude) is preferred over Cartesian coordinates.

## Diagrams

1. **Scatter Plot with Orthonormal Axis**
   - Represents data distribution along an axis for analysis, potentially indicating a principal component direction.

2. **Earth’s Coordinate System**
   - Illustrates the use of angular coordinates:
     - Latitude and longitude shown on a globe.
     - Convenient over Cartesian coordinates for mapping the Earth's surface.
```

---

```markdown
# Vector Spaces: Orthonormal Bases and Projections

## Example

- **Task:** Determine the orthonormal decomposition of \( V = \begin{pmatrix} 3 \\ -2 \\ -5 \end{pmatrix} \) with respect to the orthonormal basis \( \{\hat{X}, \hat{Y}, \hat{Z}\} \).

- **Orthonormal Basis:**

  \[
  \left\{ 
    \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, 
    \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}, 
    \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} 
  \right\} \subset \mathbb{R}^3
  \]

## Notes

- This example can also be solved by setting up and solving three equations with three unknowns. However, calculating \( n \) dot products is often more efficient than solving an entire system of equations. This highlights the utility of orthonormal bases.

- The **Gram-Schmidt procedure** can construct an orthonormal basis from any given basis. It's a systematic process, although it is not covered in this course.

```

---

```markdown
# 04. Vector Spaces. Orthonormal Bases and Projections

## Definitions

- A **vector** \( X \in \mathbb{R}^n \) is said to be **orthogonal** to a subspace \( \mathcal{S} \) of \( \mathbb{R}^n \) if \( X \) is orthogonal to every vector in \( \mathcal{S} \), i.e., \( X \cdot Y = 0 \) for all \( Y \in \mathcal{S} \).

- The set of all vectors orthogonal to \( \mathcal{S} \) is called the **orthogonal complement** of \( \mathcal{S} \) and is denoted by \( \mathcal{S}^\perp \), i.e., 
  \[
  \mathcal{S}^\perp = \{ X \in \mathbb{R}^n \mid X \cdot Y = 0 \text{ for all } Y \in \mathcal{S} \}
  \]

## Example

- For any \( m \times n \) matrix \( A \), **parts 1 and 2 of the Fundamental Theorem of Linear Algebra** tell us, respectively, that:
  - The **null space** of \( A \) is the orthogonal complement of the **row space** of \( A \).
  - The **left null space** of \( A \) is the orthogonal complement of the **column space** of \( A \).
```

---

```markdown
# 04. Vector Spaces. Orthonormal Bases and Projections

## Properties of the Orthogonal Complement

- **Let \( \mathbb{S} \) be a \( k \)-dimensional subspace of \( \mathbb{R}^n \); the following properties hold:**

  - \( \mathbb{S}^\perp \) is a subspace of \( \mathbb{R}^n \).
  - \( \text{dim}(\mathbb{S}^\perp) = n - k \).
  - \( \mathbb{S} \cap \mathbb{S}^\perp = \{0_n\} \).

  - **If** \( \{\hat{X}_1, \hat{X}_2, ..., \hat{X}_k\} \) **is an orthonormal basis for** \( \mathbb{S} \) **and** \( \{\hat{X}_{k+1}, \hat{X}_{k+2}, ..., \hat{X}_n\} \) **is an orthonormal basis for** \( \mathbb{S}^\perp \), **then** 
    \(\{\hat{X}_1, \hat{X}_2, ..., \hat{X}_k, \hat{X}_{k+1}, \hat{X}_{k+2}, ..., \hat{X}_n\}\) **is an orthonormal basis for** \( \mathbb{R}^n \).

- *(You can prove these properties)*
```

---

```markdown
## 04. Vector Spaces. Orthonormal Bases and Projections

### Definition

- If **B** = {**X̂₁**, **X̂₂**, ..., **X̂ₖ**} ⊂ **Rⁿ** is an orthonormal basis of **S** ⊆ **Rⁿ**, then the **projection** of **X** ∈ **Rⁿ** onto **S**, projₛ(**X**), is defined as:
  \[
  (\hat{X}_1 \cdot X)\hat{X}_1 + (\hat{X}_2 \cdot X)\hat{X}_2 + \cdots + (\hat{X}_k \cdot X)\hat{X}_k
  \]

- The **projection of X perpendicular to S**, perpₛ(**X**), is defined as:
  \[
  X - \text{proj}_S(X)
  \]
  - It can be proved that perpₛ(**X**) = projₛ⊥(**X**)

### Example

- Let **X** = 
  \[
  \begin{pmatrix} 2 \\ 3 \\ -1 \end{pmatrix}
  \]
  and **S** = span 
  \[
  \left\{
  \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},
  \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}
  \right\}
  \]

- projₛ(**X**) =
  \[
  \left(
  \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} \cdot
  \begin{pmatrix} 2 \\ 3 \\ -1 \end{pmatrix}
  \right)
  \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}
  +
  \left(
  \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} \cdot
  \begin{pmatrix} 2 \\ 3 \\ -1 \end{pmatrix}
  \right)
  \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}
  =
  3
  \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}
  + (-1)
  \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}
  =
  \begin{pmatrix} 0 \\ 3 \\ -1 \end{pmatrix}
  \]

- and projₛ⊥(**X**) =
  \[
  \begin{pmatrix} 2 \\ 0 \\ 0 \end{pmatrix}
  \]
```

---

```markdown
## 04. Vector spaces. Orthonormal bases and projections

### Theorem of Approximation (we can take it for granted)

- **Statement**: Let \( S \) be a subspace of \( \mathbb{R}^n \). If \( X \in \mathbb{R}^n \), then \(\|X - \text{proj}_S(X)\| < \|X - Y\|\) for all \(Y \in S\), \( Y \neq \text{proj}_S(X) \).
  - **Explanation**: In other words, the vector in \( S \) that is closest to \( X \) is \( \text{proj}_S(X) \).

### Example

- **Scenario**: The vector in \( S = \text{span} \left\{ \begin{pmatrix} \frac{1}{\sqrt{2}} \\ 0 \\ 0 \\ -\frac{1}{\sqrt{2}} \end{pmatrix}, \begin{pmatrix} \frac{1}{\sqrt{3}} \\ -\frac{1}{\sqrt{3}} \\ 0 \\ \frac{1}{\sqrt{3}} \end{pmatrix} \right\} \), closest to \(\begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}\) is \(\begin{pmatrix} -\frac{5}{6} \\ \frac{2}{3} \\ -\frac{2}{3} \\ \frac{3}{2} \end{pmatrix}\).
  - **Process**: This involves calculating the projection of vector \( \begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix} \) onto the subspace spanned by the given vectors.
```

---

```markdown
# 04. Vector Spaces, Orthonormal Bases, and Projections

## Exercises

- **Objective:** To apply concepts of vector spaces, orthonormal bases, and projections.

### Problem 1: Vector in Column Space
- **Task:** Find the vector in the column space of \( A \) that is closest to \( X \).
  
  \[
  A = \begin{pmatrix} 
  1 & 2 \\ 
  0 & 1 \\ 
  3 & 0 \\ 
  2 & -1 
  \end{pmatrix}
  \]

  \[
  X = \begin{pmatrix} 
  1 \\ 
  -2 \\ 
  0 \\ 
  3 
  \end{pmatrix}
  \]

### Problem 2: Projection onto Null Space
- **Task:** Find the projection of \( X \) onto \( \text{Null}(A^T) \).

---

## Key Concepts

- **Column Space of \( A \):** The collection of all possible linear combinations of the column vectors of matrix \( A \). It represents all the output vectors that can be generated by matrix \( A \).

- **Projection:** The process of projecting a vector onto a subspace (like the column space or null space of a matrix) involves finding the closest vector in that subspace to the given vector.

- **Null Space of \( A^T \):** The set of all vectors \( Y \) such that \( A^T Y = 0 \). It is orthogonal to the column space of \( A \).

- **Orthogonal Projection Formula:** 
  - When projecting a vector \( X \) onto the column space of a matrix \( A \), the projection \( P_{Col(A)} X \) can be found using: 
    \[
    P_{Col(A)} X = A (A^T A)^{-1} A^T X
    \]
  - For projection onto \( \text{Null}(A^T) \), the complementary projection is used.

---

## Why All This Matters

Understanding vector spaces, orthonormal bases, and projections is crucial for solving various problems in linear algebra, including those related to data science, machine learning, and engineering. These concepts help in simplifying complex problems, optimizing calculations, and understanding transformations in high-dimensional spaces.
```

---

```markdown
# 04. Vector Spaces. Using Algebra for Calculus

## Definitions

- **Loss Function** (\( \mathcal{L} \))
  - Also known as "error function" or "cost function."
  - A function that measures the error between a model’s predictions and true data.

- **Regression**
  - Refers to a broad collection of methods for fitting a function through a given set of points, minimizing \( \mathcal{L} \).

- **Least Squares**
  - A regression method where \( \mathcal{L} \) is the sum of the squares of the distances between the points and the fitting function.

## Diagram Explanation

- The diagram depicts a curve \( f(x) \) on a 2D plane.
- Several data points \((x_1, y_1), (x_2, y_2), (x_3, y_3)...(x_m, y_m)\) are plotted around the curve.
- The curve represents a function being fit to the data, with the goal of minimizing discrepancies between the curve and the data points.
- The discrepancies are depicted as vertical distances from the points to the curve.
```

---

```markdown
## 04. Vector Spaces. Using Algebra for Calculus

### Least Squares, Basic Setup

**Objective:**

- Obtain a polynomial of best fit \( f(x) \) of order \( n \).
  - Form: \( f(x) = a_0 + a_1x + \cdots + a_nx^n \)
  - This polynomial best approximates the \( m \) given data points \(\{(x_1, y_1), (x_2, y_2), \ldots, (x_m, y_m)\}\).

- Matrices Setup:
  - Let 
    \[
    X = 
    \begin{pmatrix}
    1 & x_1 & \cdots & x_1^n \\
    \vdots & \vdots & \ddots & \vdots \\
    1 & x_m & \cdots & x_m^n \\
    \end{pmatrix},
    \]
    \[
    Y = 
    \begin{pmatrix}
    y_1 \\
    \vdots \\
    y_m \\
    \end{pmatrix},
    \]
    \[
    A = 
    \begin{pmatrix}
    a_0 \\
    a_1 \\
    \vdots \\
    a_n \\
    \end{pmatrix}
    \]

- We want to minimize:
  \[
  \mathcal{L}(A) = \|Y - XA\| = \sqrt{\sum_{i=1}^{m}(y_i - f(x_i))^2}
  \]

### Diagram Explanation:

- The diagram includes a graph of the polynomial \( f(x) \) and data points \((x_i, y_i)\).
- The errors between the actual data points and the polynomial's estimated values \( f(x_i) \) are represented by vertical lines.
- Specific error values shown:
  - \( y_1 - f(x_1) \)
  - \( y_2 - f(x_2) \)
  - \( y_m - f(x_m) \)

- These illustrate the differences \((y_i - f(x_i))\) that are minimized in the least squares method.

```

---

```markdown
# 04. Vector spaces. Using Algebra for Calculus

## Core Concepts

- **Minimize \(\mathcal{L}(A)\):** 
  - This function represents the loss to be minimized.
  - Formula: 
    \[
    \mathcal{L}(A) = \|Y - XA\| = \left\|\begin{pmatrix} y_1 \\ y_2 \\ \vdots \\ y_m \end{pmatrix} - \begin{pmatrix} f(x_1) \\ f(x_2) \\ \vdots \\ f(x_m) \end{pmatrix}\right\| = \sqrt{\sum_{i=1}^{m}(y_i - f(x_i))^2}
    \]
  - This expression is the Euclidean norm of the difference between actual values \(Y\) and predicted values \(f(X)\).

## Key Arguments

- **Calculus Treatment**
  - The problem could be treated as a calculus problem.
  - Example: Performing an unconstrained optimization of the \( (n + 1) \) variable loss function \(\mathcal{L}(A) = \|Y - XA\|\).

- **Linear Algebra Approach**
  - Using linear algebra simplifies solving this problem without computing derivatives.
  - **Approximation Theorem:** Serves as a key method in leveraging algebraic techniques over calculus.

## Formula Explanation

- **\(\|Y - XA\|\):** 
  - Represents the magnitude (norm) of the vector difference.
  - The goal is to minimize this magnitude, indicating a reduction in the error between observed and estimated values.

## Summary

By interpreting the loss function in terms of vector spaces, it is possible to utilize algebraic techniques to efficiently solve optimization problems typically considered to be within the domain of calculus. This reflects a modern approach to problem-solving in computational mathematics and data science.

```

---

```markdown
## 04. Vector Spaces. Using Algebra for Calculus

### Note

- **Projection through Approximation Theorem:**
  - For \( X A \in \text{Col}(X) \), the Approximation Theorem states that the closest vector to \( Y \in \mathbb{R}^m \) is its projection onto \(\text{Col}(X)\).
  - We need to solve: 
    \[
    X A = \text{proj}_{\text{Col}(X)}(Y)
    \]

- **Recommendation:**
  - **Avoid Direct Solution:**
    - Solving the above system directly is complex and labor-intensive.
    - Steps involve:
      - Obtaining an orthonormal basis for \(\text{Col}(X)\).
      - Calculating the projection on the right-hand side.
      - Solving the resulting \( m \) equations.
    
  - **Alternative Approach:**
    - Transform the system using the Fundamental Theorem of Linear Algebra into the **normal system**.

### Best Approximation

- **Objective:**
  - Approximate data \(\{(x_i, y_i)\}_{i=1}^{m}\) with the function:
    \[
    f(x) = a_0 + a_1 x + a_2 x^2 + \ldots + a_n x^n
    \]

- **Matrix Representation:**
  - Let:
    \[
    X = 
    \begin{pmatrix}
    1 & x_1 & x_1^2 & \cdots & x_1^n \\
    1 & x_2 & x_2^2 & \cdots & x_2^n \\
    \vdots & \vdots & \vdots & \ddots & \vdots \\
    1 & x_m & x_m^2 & \cdots & x_m^n \\
    \end{pmatrix}
    \]
    
    \[
    Y = 
    \begin{pmatrix}
    y_1 \\
    y_2 \\
    \vdots \\
    y_m \\
    \end{pmatrix}
    \]

- **Goal:**
  - Find the vector \( A \) such that:
    \[
    A = 
    \begin{pmatrix}
    a_0 \\
    a_1 \\
    \vdots \\
    a_n \\
    \end{pmatrix}
    \]
    minimizes the expression:
    \[
    \mathcal{L}(A) = \| Y - X A \|
    \]
```

---

```markdown
# 04. Vector Spaces. Using Algebra for Calculus

## Note

- **Objective**: Find matrix \( A \) such that \( XA = \text{proj}_{\text{Col}(X)}(Y) \).

- **Equation Derivation**:
  - \( XA = \text{proj}_{\text{Col}(X)}(Y) \)
  - \( \Leftrightarrow Y - XA = Y - \text{proj}_{\text{Col}(X)}(Y) \)
  - \( = \text{perp}_{\text{Col}(X)}(Y) = \text{proj}_{\text{Col}(X)^\perp}(Y) \)

- **Fundamental Theorem of Algebra**:
  - \( \text{Col}(X)^\perp = \text{Null}(X^T) \)

- **Result**:
  - \( Y - XA \in \text{Null}(X^T) \)
  - So, \( X^T(Y - XA) = 0_{n+1} \)
  - Equivalently, \( X^TXA = X^TY \)

## Definition

- **Normal System**:
  - The system of \( (n + 1) \) equations \( X^TXA = X^TY \) is called the **normal system**
  - It corresponds to the regression problem:
    - **Find**: Coefficients \( a_0, a_1, \ldots, a_n \)
    - **Such that**: The polynomial \( f(x) = a_0 + a_1 x + a_2 x^2 + \cdots + a_n x^n \)
    - **Best approximates data**: \( \{(x_i, y_i)\}_{i=1}^m \)

### Explanation of Diagram

- **Matrix `X` and Vector `Y` Definitions**:
  - \( X \) is an \( m \times (n+1) \) matrix with columns including ones and powers of \( x \).
  - \( Y \) is a column matrix of \( y_i \) values.

- **To Solve**: Find \( A \) that minimizes \( \mathcal{L}(A) = \| Y - XA \| \)
  - Results from data fitting problem using polynomial \( f(x) \).

---
```

---

```markdown
# 04. Vector Spaces. Using Algebra for Calculus

## Notes

- **If \( n < m - 1 \)**:
  - There will be a unique solution that approximates the data.

- **If \( n = m - 1 \)**:
  - There will be a unique solution that will pass exactly through each data point.
  - *Example*: A line exactly fits any two points, a parabola exactly fits any three points, etc.

- **If \( n > m - 1 \)**:
  - There will be an infinite number of solutions that will pass exactly through each data point.
  - *Example*: There are an infinite number of parabolas that fit exactly two points.
  - This situation is one example of *"overfitting"*, which is avoided in data science practice because it may result in hallucinations.
```

---

```markdown
# 04. Vector Spaces. Using Algebra for Calculus

## Examples

### 1. Find the Line of Best Fit for the Data {(0,2), (1,1), (2,3)}

- **Matrix Setup**:
  - \( X = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{pmatrix}, \quad Y = \begin{pmatrix} 2 \\ 1 \\ 3 \end{pmatrix} \)
  - \( X^T = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{pmatrix} \)
  - \( X^T X = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix} \)
  - \( X^T Y = \begin{pmatrix} 6 \\ 7 \end{pmatrix} \)

- **Result**:
  - The line of best fit is \( f(x) = \frac{3}{2} + \frac{1}{2}x \).

### 2. Find the Parabola of Best Fit for the Same Data

- **Matrix Setup**:
  - \( X = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 4 \end{pmatrix}, \quad Y = \begin{pmatrix} 2 \\ 1 \\ 3 \end{pmatrix} \)
  - \( X^T = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ 0 & 1 & 4 \end{pmatrix} \)
  - \( X^T X = \begin{pmatrix} 3 & 3 & 5 \\ 3 & 5 & 9 \\ 5 & 9 & 17 \end{pmatrix} \)
  - \( X^T Y = \begin{pmatrix} 6 \\ 7 \\ 13 \end{pmatrix} \)

- **Result**:
  - The parabola of best fit is \( f(x) = 2 - \frac{5}{2}x + \frac{3}{2}x^2 \).

## Graphical Representation

- **Graph Description**:
  - The graph displays both the line and the parabola of best fit over the data points (0, 2), (1, 1), and (2, 3).
  - The line of best fit \( f(x) = \frac{3}{2} + \frac{1}{2}x \) is represented as a straight line.
  - The parabola of best fit \( f(x) = 2 - \frac{5}{2}x + \frac{3}{2}x^2 \) forms a curved path.
  - Each data point is clearly marked on the graph.
```

---

```markdown
## Core Concepts and Explanations

### Message
- **Thanks for your time & attention**
  - This conveys appreciation to the audience for their engagement.

### Motto
- **Do Good. Do Better.**
  - This phrase reflects a commitment to making positive impacts and constantly striving for improvement.

## Definitions and Key Ideas

- **Time & Attention**
  - The focus of an individual’s cognitive resources towards tasks or information.
  - Critical in learning environments for effective knowledge acquisition.

## Key Arguments or Reasoning

- **Value of Time and Attention**
  - Underscores the significance of being attentive and diligent in academic and professional settings.
  - Encourages individuals to appreciate and effectively utilize these limited resources.

---

This summary omits decorative elements and focuses on the core message of appreciation and motivation towards improvement.
```
