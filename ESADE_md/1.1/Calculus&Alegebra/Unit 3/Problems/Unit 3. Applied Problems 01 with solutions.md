# Unit 3. Applied Problems 01 with solutions

```markdown
# Calculus and Algebra

## UNIT 3. LINEAR ALGEBRA: APPLIED PROBLEMS

### MATRICES

1. **Matrix \( A \) Definition**: Let \( A \in \mathbb{M}_{2 \times 2} \) be such that \( a_{i,i} = a \), for a given number \( a \), and \( a_{i,j} = -a_{j,i} \) if \( i \neq j \).

    a) **Symmetric Condition**: Determine the conditions to be satisfied by the elements of \( A \) to make it symmetric.
    
    b) **Orthogonal Condition**: Determine the conditions to be satisfied by the elements of \( A \) to make it such that \( A \cdot A^T = I_2 \).

2. **Given Matrices**: Consider the matrices \( A = \begin{pmatrix} 2 & 2 \\ 1 & 5 \end{pmatrix} \) and \( B = \begin{pmatrix} 2 & 0 \\ 3 & 2 \end{pmatrix} \).

    a) **Find Matrix \( C \)**: Find a matrix \( C \) satisfying \((A - 2I_2)C = I_2\).

    b) **Existence of Matrix \( D \)**: Is there a matrix \( D \) satisfying \((B - 2I_2)D = I_2\)? Justify your answer.

3. **Non-Invertibility of Matrix \( M \)**: Calculate the values of \( k \), if any, such that matrix \( M = \begin{pmatrix} 1 & k \\ -k & -4 \end{pmatrix} \) is not invertible.

4. **Non-Invertibility of 4x4 Matrix**: Calculate the value of \( k \) such that matrix

   \[
   \begin{pmatrix}
   -1 & k & 2 & 1 \\
   1 & 2 & 0 & 2 \\
   1 & -3 & k & -3 \\
   2 & 1 & -1 & k
   \end{pmatrix}
   \]

   is not invertible.

5. **Movie Theatre Revenue Calculation**: A movie theatre with 4 rooms sells tickets at 4€ for children (less than 4 years), 6€ for students, and 8€ for adults.

   - **Attendance Matrix**: The theatre attendance is given by the matrix \( A = \begin{pmatrix} 225 & 50 & 110 \\ 20 & 180 & 100 \\ 0 & 85 & 110 \\ 200 & 250 & 0 \end{pmatrix} \), where each row corresponds to a room, and the columns correspond to the number of children, students, and adults, respectively.

   a) **Revenue Calculation**: Write the vector \( P \) of ticket prices and calculate, in matrix form, the revenue coming from each room. What matrix operation would you perform to obtain the total revenue?

   b) **New Attendance Distribution**: If a group of 50 students with two teachers arrive at the last minute to watch the movie in the second room, write the matrix operation to obtain the new attendance distribution.

6. **Properties of Matrix \( M \)**: Let \( M \) be a square matrix of order \( n \) such that \(|M| \neq 0\) and \( M^3 = I_n \).

    a) **Invertibility Justification**: Justify that \( M \) is invertible.
    
    b) **Inverse Calculation**: Calculate \( M^{-1} \).
    
    c) **Power Calculation**: Calculate \( M^{2025} \) and \( M^{2026} \).
```

---

```markdown

# Calculus and Algebra

## Matrix Multiplication and Compatibility

### Problem: Matrix Dimension Requirements

Given matrix \( C = \begin{pmatrix} 1 & 0 \\ 2 & -1 \\ 3 & 4 \end{pmatrix} \), determine the necessary dimensions of matrix \( A \) to make the following products possible:

#### a) \( I_2 \cdot A \cdot C \)

- **Solution:** 
  - \( I_2 \) is a 2x2 identity matrix. For \( I_2 \cdot A \cdot C \) to be defined, \( A \) must be a 2x3 matrix.
  
#### b) \( C^{-1} \cdot A \cdot C \)

- **Solution:**
  - Assuming \( C \) is invertible, \( C^{-1} \cdot A \cdot C \) requires \( A \) to be a 3x3 matrix.

#### c) \( C^T \cdot A \cdot (I_2)^{-1} \)

- **Solution:**
  - \( C^T \) is the transpose of matrix \( C \), which is 3x2. \( (I_2)^{-1} = I_2 \). Thus, \( A \) must be a 2x2 matrix.

## System of Linear Equations

### Problem: Gaussian Elimination

#### Solve by Gaussian elimination the following system of equations:

\[
\begin{cases} 
3x + 2y + z + 2t = 2 \\
x - y + 2t = z \\
2x + z - 2t = 3 \\
-4y - 2t = z + 4
\end{cases}
\]

- **Solution:**
  - Rewrite the system in augmented matrix form and perform row operations to achieve row-echelon form. 

- **Geometric Interpretation:**
  - Represent the solution as the intersection point(s) of the planes described by the equations.

#### Check the Solution

- **Using Wolfram Alpha:**
  - Verify the solution computed from Gaussian elimination to ensure correctness.

## Key Concepts

- **Matrix Multiplication Compatibility:**
  - A product \( AB \) is possible if the number of columns in \( A \) equals the number of rows in \( B \).

- **Gaussian Elimination:**
  - A method for solving linear systems by transforming the system matrix into upper triangular form and then performing back substitution.

- **Geometric Interpretation:**
  - Solutions to systems of equations can be viewed as intersections of geometric objects, such as planes in three-dimensional space.

```

---

```markdown
# Calculus and Algebra Study Notes

## Matrices

### Symmetric Matrix Properties

1. **Matrix A**: Given as 

   \[
   A = \begin{bmatrix} a & a_{12} \\ -a_{12} & a \end{bmatrix}
   \]

   - **Symmetric Condition**: For matrix \( A \) to be symmetric, it must be true that \( a_{12} = a_{21} \). Since \( a_{21} = -a_{12} \), the condition becomes \( a_{21} = -a_{21} \), which is true only when \( a_{21} = 0 \). Therefore, 

     \[
     A = \begin{bmatrix} a & 0 \\ 0 & a \end{bmatrix}
     \]

   - **Matrix Multiplication**: 

     \[
     A \cdot A^t = \begin{bmatrix} a & a_{12} \\ -a_{12} & a \end{bmatrix} \begin{bmatrix} a & -a_{12} \\ a_{12} & a \end{bmatrix} = \begin{bmatrix} a^2 + a_{12}^2 & 0 \\ 0 & a^2 + a_{12}^2 \end{bmatrix}
     \]

     This equals the identity matrix \( I_2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \) for any value of \( a \) and \( a_{12} \) such that \( a^2 + a_{12}^2 = 1 \).

2. **Matrix Equation (A - 2I\_2)C = I\_2**

   - Let \( C \) be 

     \[
     C = \begin{bmatrix} c_{11} & c_{12} \\ c_{21} & c_{22} \end{bmatrix}
     \]

   - Calculation: 

     \[
     (A - 2I_2)C = \left(\begin{bmatrix} 2 & 2 \\ 1 & 5 \end{bmatrix} - 2 \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\right)\begin{bmatrix} c_{11} & c_{12} \\ c_{21} & c_{22} \end{bmatrix} = \begin{bmatrix} 0 & 2 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} c_{11} & c_{12} \\ c_{21} & c_{22} \end{bmatrix} = \begin{bmatrix} 2c_{21} & 2c_{22} \\ c_{11} + 3c_{21} & c_{12} + 3c_{22} \end{bmatrix}
     \]

   - Equivalence to identity:

     - System of equations:

       \[
       \begin{cases}
       2c_{21} = 1 \\
       2c_{22} = 0 \\
       c_{11} + 3c_{21} = 0 \\
       c_{12} + 3c_{22} = 1
       \end{cases}
       \]

     - Solution: \( c_{21} = \frac{1}{2}, c_{22} = 0, c_{11} = -\frac{3}{2}, c_{12} = 1 \)

     - Therefore, \( C \) is 

       \[
       C = \begin{bmatrix} -\frac{3}{2} & 1 \\ \frac{1}{2} & 0 \end{bmatrix}
       \]

3. **Matrix \( D \) Nonexistence**
   
   - For matrix \( D \) to exist, 

     \[
     I_2 = (B - 2I_2)D = \left(\begin{bmatrix} 2 & 0 \\ 3 & 2 \end{bmatrix} - 2 \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\right)D = \begin{bmatrix} 0 & 0 \\ 3 & 0 \end{bmatrix}D
     \]

   - Leads to:

     - Equation: \( 0 \cdot d_{1,1} + 0 \cdot d_{2,1} = 1 \) is impossible. No such matrix \( D \) exists.

4. **Matrix \( M \) and Determinants**

   - Condition: \( 0 = |M| = -4 + k^2 \).

   - Solution: True when \( k = 2 \) or \( k = -2 \).

   - Conclusion: \( M \) will not be invertible when \( k = \pm 2 \).

5. **Complex Number Solutions** 

   - Additional solution found using WolframAlpha: \( k = 1 \) (two other solutions are complex numbers).
```

---

```markdown
# Calculus and Algebra

## Revenue Calculation with Matrices

### Calculating Total Revenue
- **Vector of Prices** in euros: \( P = \begin{bmatrix} 4 \\ 6 \\ 8 \end{bmatrix} \)
- **Attendance Matrix**: 
  \[
  A = \begin{bmatrix} 225 & 50 & 110 \\ 20 & 180 & 100 \\ 0 & 85 & 110 \\ 200 & 250 \end{bmatrix}
  \]
- **Matrix Multiplication**:
  - Compute total revenue per room: \( AP = \begin{bmatrix} 2080 \\ 1960 \\ 2110 \\ 2660 \end{bmatrix} \)
  - Total revenue: Sum of room revenues: \( (1 \ 1 \ 1 \ 1) \begin{bmatrix} 2080 \\ 1960 \\ 2110 \\ 2660 \end{bmatrix} = 8810€ \)

### Adding Attendees
- **Matrix Update**:
  \[
  A' = A + \begin{bmatrix} 0 & 0 & 0 \\ 0 & 50 & 2 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} = \begin{bmatrix} 225 & 50 & 110 \\ 20 & 230 & 102 \\ 0 & 85 & 110 \\ 200 & 250 \end{bmatrix}
  \]

## Properties and Operations on Matrices

### Inverting Matrices
- **Invertibility**:
  - Matrix \( M \) is invertible if \( \det(M) \neq 0 \)

### Power and Product of Matrices
- **Matrix Powers**:
  - Given \( M^3 = I_n \), we get \( M^{-1} = M^2 \)
  - For powers: \( M^{2025} = M^{3 \cdot 675} = (M^3)^{675} = I_n \)
  - Hence, \( M^{2026} = M^{2025}M = I_nM = M \)

### Conditions for Matrix Products
- **Product Existence**:
  - For \( A \) and identity matrix \( I_2 \) to form a product, \( A \) must be in \( \mathbb{M}_{2 \times 3} \)
- **Non-invertible Matrices**:
  - If matrix \( C \) is not square, it cannot be inverted, making certain products impossible
- **Specific Example**:
  - When \( A \in \mathbb{M}_{3 \times 2} \), note that the inverse of \( I_2 \) is \( I_2 \)
```

---

```markdown
# Study Notes: Calculus and Algebra

## Solving Systems of Linear Equations Using Matrices

### Matrix Representation of a System of Equations

The system of equations can be represented in the matrix form as \( A \mathbf{X} = \mathbf{B} \), where:

- Matrix \( A \):
  \[
  \begin{bmatrix}
  3 & 2 & 1 & 2 \\
  1 & -1 & -1 & 2 \\
  \frac{1}{2} & 0 & 1 & -2 \\
  0 & -4 & -1 & -2
  \end{bmatrix}
  \]

- Vector \( \mathbf{X} \):
  \[
  \begin{bmatrix}
  x \\
  y \\
  z \\
  t
  \end{bmatrix}
  \]

- Vector \( \mathbf{B} \):
  \[
  \begin{bmatrix}
  2 \\
  0 \\
  3 \\
  4
  \end{bmatrix}
  \]

### Gaussian Elimination

To solve the system, we use the extended matrix \( (A|B) \) and perform Gaussian elimination:

1. Initial Extended Matrix:
   \[
   \left(
   \begin{array}{cccc|c}
   3 & 2 & 1 & 2 & 2 \\
   1 & -1 & -1 & 2 & 0 \\
   \frac{1}{2} & 0 & 1 & -2 & 3 \\
   0 & -4 & -1 & -2 & 4
   \end{array}
   \right)
   \]
   
2. Through a series of row operations, we transform it to:
   \[
   \left(
   \begin{array}{cccc|c}
   1 & \frac{2}{3} & \frac{1}{3} & \frac{2}{3} & \frac{2}{3} \\
   0 & 1 & \frac{4}{5} & -\frac{4}{5} & \frac{2}{5} \\
   0 & 0 & 1 & -\frac{26}{11} & \frac{28}{11} \\
   0 & 0 & 0 & 0 & 0
   \end{array}
   \right)
   \]

### Solution

The final form implies dependencies among the variables:

- \( t = t \)
- \( z = \frac{28}{11} + \frac{26}{11}t \)
- \( y = -\frac{18}{11} - \frac{12}{11}t \)
- \( x = \frac{10}{11} - \frac{8}{11}t \)

### Interpretation

- The system has infinitely many solutions which form a line in \( \mathbb{R}^4 \).
- The set of solutions can be expressed as:
  \[
  \left\{ \left( \frac{10}{11}, -\frac{18}{11}, \frac{28}{11}, 0 \right) + t \left( -\frac{8}{11}, -\frac{12}{11}, \frac{26}{11}, 1 \right) \right\}
  \]

### Verification

- Using computational tools (such as Wolfram Alpha), the solution is confirmed as:
  - \( x = \frac{10}{11} - \frac{8}{11}t \)
  - \( y = -\frac{18}{11} - \frac{12}{11}t \)
  - \( z = \frac{28}{11} + \frac{26}{11}t \)
  - \( t = t \)
```
