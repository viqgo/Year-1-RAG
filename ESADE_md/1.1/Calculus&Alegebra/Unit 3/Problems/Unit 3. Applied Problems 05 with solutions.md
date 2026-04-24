# Unit 3. Applied Problems 05 with solutions

```markdown
# Calculus and Algebra

## UNIT 3. LINEAR ALGEBRA: APPLIED PROBLEMS

### VECTOR SPACES

#### Analytical Description of a Vector Subspace

One of the most important issues about vector spaces in \( \mathbb{R}^n \) is how to come up with an analytical description, i.e., as an intersection of hyperplanes of \( \mathbb{R}^n \), from a given basis.

**Example:**

Let \( \mathbb{S} = \text{span}(\mathcal{B}) \subseteq \mathbb{R}^4 \), such that \( \mathcal{B} = \{(1, 1, 1, -1), (0, 2, 3, 0)\} \). The matrix \( B \) is given by:

\[
B = 
\begin{pmatrix}
1 & 0 \\
1 & 2 \\
1 & 3 \\
-1 & 0 
\end{pmatrix}
\]

The steps to follow to come up with the analytical description of \( \mathbb{S} \) are as follows:

1. **Specify the linear combinations that define \( \mathbb{S} \) and get the parametric equations.**

   \[
   \mathbb{S} = \{ \lambda_1 (1, 1, 1, -1) + \lambda_2 (0, 2, 3, 0) | \lambda_1, \lambda_2 \in \mathbb{R} \} = \left\{ 
   \begin{pmatrix}
   x_1 \\
   x_2 \\
   x_3 \\
   x_4
   \end{pmatrix} \in \mathbb{R}^4 \ \middle| \ 
   \begin{aligned}
   x_1 &= \lambda_1 \\
   x_2 &= \lambda_1 + 2\lambda_2 \\
   x_3 &= \lambda_1 + 3\lambda_2 \\
   x_4 &= -\lambda_1
   \end{aligned} \right\}
   \]

2. **Make it a system of linear equations with \( \lambda_i \) as the unknowns. It will be a matrix system whose matrix is \( B \):**

   \[
   B 
   \begin{pmatrix}
   \lambda_1 \\
   \lambda_2
   \end{pmatrix}
   = 
   \begin{pmatrix}
   x_1 \\
   x_2 \\
   x_3 \\
   x_4
   \end{pmatrix}
   \]

3. **Solve the previous system (e.g., by Gaussian elimination). The general solution leads to an infinite number of solutions.**

   \[
   \left( 
   \begin{array}{cc|c}
   1 & 0 & x_1 \\
   1 & 2 & x_2 \\
   1 & 3 & x_3 \\
   -1 & 0 & x_4
   \end{array} \right) 
   \sim 
   \left( 
   \begin{array}{cc|c}
   1 & 0 & x_1 \\
   0 & 2 & x_2 - x_1 \\
   0 & 3 & x_3 - x_1 \\
   0 & 0 & x_4 + x_1
   \end{array} \right) 
   \]

   \[
   \sim 
   \left( 
   \begin{array}{cc|c}
   1 & 0 & x_1 \\
   0 & 1 & (x_2 - x_1)/2 \\
   0 & 3 & x_3 - x_1 \\
   0 & 0 & x_4 + x_1
   \end{array} \right) 
   \]

   \[
   \sim 
   \left( 
   \begin{array}{cc|c}
   1 & 0 & x_1 \\
   0 & 1 & (x_2 - x_1)/2 \\
   0 & 0 & x_3 - x_1 - 3(x_2 - x_1)/2 \\
   0 & 0 & x_4 + x_1
   \end{array} \right) 
   \]

   For this system to have any solutions, we must have \( x_4 + x_1 = 0 \) and \(\frac{1}{2} x_1 - \frac{3}{2} x_2 + x_3 = 0\).

4. **Write the analytical description.**

   \[
   \mathbb{S} = \left\{ 
   \begin{pmatrix}
   x_1 \\
   x_2 \\
   x_3 \\
   x_4
   \end{pmatrix} \in \mathbb{R}^4 \ \middle| \ 
   \begin{aligned}
   x_1 + x_4 &= 0 \\
   x_1 - 3x_2 + 2x_3 &= 0
   \end{aligned} \right\}
   \]
```

---

```markdown
# Calculus and Algebra

## Exercises

### 1. Analytical Description of Span

Find the analytical description of 

\[
\text{span} \left( 
\begin{pmatrix} 
0 \\ 1 
\end{pmatrix}, 
\begin{pmatrix} 
1 \\ 0 
\end{pmatrix}, 
\begin{pmatrix} 
0 \\ 2 
\end{pmatrix}, 
\begin{pmatrix} 
0 \\ 3 
\end{pmatrix} 
\right)
\]

### 2. Basis of a Set

Find a basis of 

\[
S = \left\{ 
\begin{pmatrix} 
x \\ y \\ z \\ t 
\end{pmatrix} 
\in \mathbb{R}^4 | x + y - z = 0 \text{ and } x + 2y + z + 3t = 0 
\right\}
\]

**Hint:** Write the system of linear equations that a vector in S must hold and solve it, for example using Gaussian elimination. The set of solutions will give you a linear combination of vectors, i.e., a spanning set.

## Bases and Matrices

**Note:** In case of doubt regarding what bases are, you can watch the following [video on Khan Academy](https://www.khanacademy.org).

**Visual Reminder: Slide #78**

---

### 3. Basis Verification

Let 

\[
\mathcal{B}_1 = \left( 
\begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}, 
\begin{pmatrix} 0 \\ 1 \\ 0 \\ 0 \end{pmatrix}, 
\begin{pmatrix} -2 \\ 1 \\ 0 \\ 0 \end{pmatrix}, 
\begin{pmatrix} 5 \\ -2 \\ -2 \\ -1 \end{pmatrix} 
\right)
\]

be a basis of \( \mathbb{R}^4 \). Let

\[
B_1 = \begin{pmatrix} 
1 & 1 & 0 & 5 \\ 
0 & 1 & -2 & 0 \\ 
1 & 0 & 1 & -2 \\ 
0 & 0 & 0 & -1 
\end{pmatrix}
\]

#### a) Verify Basis

Using \( B_1 \), check that \( \mathcal{B}_1 \) is indeed a basis of \( \mathbb{R}^4 \).

#### b) Inverse Check

Check that

\[
B_1^{-1} = \begin{pmatrix} 
-1 & 1 & 2 & -9 \\ 
2 & -1 & 2 & 14 \\ 
1 & -1 & 1 & 7 \\ 
0 & 0 & 0 & -1 
\end{pmatrix}
\]

#### c) Matrix Expression

Find the matrix expression and the coordinates of vector 

\[
U = \begin{pmatrix} 2 \\ 1 \\ 0 \\ -2 \end{pmatrix}
\]

under \( \mathcal{B}_1 \).

### 4. 4x4 Matrix Derivation

Let \( \mathcal{B}_1 \) be as before. Find the 4 x 4 matrix such that each column is the vector of coordinates of the corresponding vector of the canonical basis of \( \mathbb{R}^4 \). What matrix is that, in terms of \( B_1 \)?
```

---

```markdown
# Calculus and Algebra

## Problem 5
Let ℬ₂ = 
\[ 
\left\{
\begin{pmatrix} 2 \\ 3 \\ -1 \\ 2 \end{pmatrix},
\begin{pmatrix} 0 \\ -1 \\ 2 \\ 1 \end{pmatrix},
\begin{pmatrix} -1 \\ 1 \\ 1 \\ 1 \end{pmatrix},
\begin{pmatrix} 2 \\ 0 \\ -1 \\ 1 \end{pmatrix} 
\right\}
\]
be a basis of ℝ⁴. Let:
\[ 
𝐵₂ = 
\begin{pmatrix}
2 & 0 & -1 & 2 \\
3 & -1 & 1 & 0 \\
-1 & 2 & 1 & -1 \\
2 & 1 & 1 & 1 
\end{pmatrix} 
\]

### Tasks
a) **Check Basis Validity**

   - Use 𝐵₂ to verify that ℬ₂ is a basis of ℝ⁴.

b) **Inverse Matrix Verification**

   - Verify that:
   \[
   𝐵₂^{-1} =
   \frac{1}{10}
   \begin{pmatrix}
   5 & 5 & 5 & -5 \\
   5 & 1 & 7 & -3 \\
   -10 & -4 & -8 & 12 \\
   -5 & -7 & -9 & 11
   \end{pmatrix}
   \]

c) **Matrix Expression and Coordinates for Vector U**

   - Find the matrix expression and coordinates of vector \( 𝑈 = \begin{pmatrix} 2 \\ 1 \\ 0 \\ -2 \end{pmatrix} \) under ℬ₂.

## Problem 6
Let \( \begin{pmatrix} 1 \\ -2 \\ 2 \\ 0 \end{pmatrix} \) be the coordinates of a given vector 𝑉 under the basis ℬ₁. Find:

- The matrix expression and coordinates of vector 𝑉 under the basis ℬ₂.

## Problem 7
Given that \( 𝑋ℬ \) are the coordinates of a given vector 𝑋 under a basis ℬ ⊆ ℝⁿ:

- Find the matrix expression of \( 𝑋𝒞 \), which are the coordinates of 𝑋 under another basis 𝒞 ⊆ ℝⁿ.
```

---

```markdown
# Calculus and Algebra

## Vector Spaces

### Analytical Description of a Vector Subspace

1. **Example 1:**  
   Let \( M = \begin{pmatrix} 1 & 1 \\ 0 & 0 \\ 2 & 3 \end{pmatrix} \).  
   We analyze the matrix augmented with a vector \(\begin{pmatrix} x \\ y \\ z \end{pmatrix} \):  
   \[
   \begin{pmatrix}
   1 & 1 \\ 
   0 & 0 \\ 
   2 & 3 
   \end{pmatrix}
   \Bigg| 
   \begin{pmatrix} 
   x \\ 
   y \\ 
   z 
   \end{pmatrix} 
   \sim 
   \begin{pmatrix} 
   1 & 1 \\ 
   2 & 3 \\ 
   0 & 0 
   \end{pmatrix}
   \Bigg| 
   \begin{pmatrix} 
   x \\ 
   z \\ 
   y 
   \end{pmatrix}
   \sim 
   \begin{pmatrix} 
   1 & 1 \\ 
   0 & 1 \\ 
   0 & 0 
   \end{pmatrix}
   \Bigg| 
   \begin{pmatrix} 
   x \\ 
   z - 2x \\ 
   y 
   \end{pmatrix}
   \]
   
   This system will have solutions as long as \( y = 0 \), defining \( \mathbb{S} = \text{span}\left(\left\{\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \\ 3 \end{pmatrix}\right\}\right)\). Thus, the analytical description of \( \mathbb{S} \) is:
   \[
   \left\{\begin{pmatrix} x \\ y \\ z \end{pmatrix} \in \mathbb{R}^3 \mid y = 0 \right\}
   \]

2. **Example 2:**  
   Consider the system of equations defining \( \mathbb{S} \):
   \[
   \begin{pmatrix} 
   1 & 1 & -1 & 0 \\ 
   1 & 2 & 1 & 3 
   \end{pmatrix} 
   \sim 
   \begin{pmatrix} 
   1 & 1 & -1 & 0 \\ 
   0 & 1 & 2 & 3 
   \end{pmatrix}
   \]
   
   This system has infinitely many solutions. Let \( t = \lambda \) and \( z = \mu \), then \( y = -3\lambda - 2\mu \) and \( x = 3\lambda + 3\mu \), so

   \[
   \mathbb{S} = \left\{\begin{pmatrix} 
   x \\ y \\ z \\ t 
   \end{pmatrix} = \begin{pmatrix} 
   3\lambda + 3\mu \\ -3\lambda - 2\mu \\ \mu \\ \lambda 
   \end{pmatrix} \mid \lambda, \mu \in \mathbb{R}\right\} 
   = \text{span}\left(\left\{\begin{pmatrix} 
   3 \\ -3 \\ 0 \\ 1 
   \end{pmatrix}, \begin{pmatrix} 
   3 \\ -2 \\ 1 \\ 0 
   \end{pmatrix}\right\}\right)
   \]

## Bases and Matrices

3. **Bases and Determinants:**

   a) Using computational methods, \(|B_1| = -1 \neq 0\), so \(\mathcal{B}_1\) is a basis of \(\mathbb{R}^4\).

   b) Calculation of the inverse of \(B_1\) can be verified using online computational tools.

   c) According to calculations:
   \[
   B_1^{-1} U = 
   \begin{pmatrix} 
   -1 & 1 & 2 & -9 \\ 
   2 & -1 & -2 & 14 \\ 
   1 & -1 & -1 & 7 \\ 
   0 & 0 & 0 & -1 
   \end{pmatrix} 
   \begin{pmatrix} 
   2 \\ 1 \\ 0 \\ -2 
   \end{pmatrix} 
   = 
   \begin{pmatrix} 
   17 \\ -25 \\ -13 \\ 2 
   \end{pmatrix}
   \]

4. **Canonical Vectors:**
   
   For the first canonical vector:
   \[
   \begin{pmatrix} 
   -1 & 1 & 2 & -9 \\ 
   2 & -1 & -2 & 14 \\ 
   1 & -1 & -1 & 7 \\ 
   0 & 0 & 0 & -1 
   \end{pmatrix} 
   \begin{pmatrix} 
   1 \\ 0 \\ 0 \\ 0 
   \end{pmatrix} 
   = 
   \begin{pmatrix} 
   -1 \\ 2 \\ 1 \\ 0 
   \end{pmatrix}
   \]

   For the second canonical vector:
   \[
   \begin{pmatrix} 
   -1 & 1 & 2 & -9 \\ 
   2 & -1 & -2 & 14 \\ 
   1 & -1 & -1 & 7 \\ 
   0 & 0 & 0 & -1 
   \end{pmatrix} 
   \begin{pmatrix} 
   0 \\ 1 \\ 0 \\ 0 
   \end{pmatrix} 
   = 
   \begin{pmatrix} 
   1 \\ -1 \\ -1 \\ 0 
   \end{pmatrix}
   \]

   These calculations confirm that the matrix obtained is indeed \(B_1^{-1}\).
```

---

```markdown
## Calculus and Algebra

### Core Concepts and Explanations

- **Basis and Coordinates Transformation**: 
  - A basis of a vector space is a set of linearly independent vectors that span the full space.
  - To transition between coordinates of different bases, one can use the inverse of a matrix representing the basis transformation.

### Examples and Key Arguments

5. 
- **Example Calculation Using Inverse**:  
  - Given matrices, if the determinant \(|𝐵_2| = -10 \neq 0\), then \(\mathcal{B}_1\) is a basis of \(\mathbb{R}^4\).
  - Calculate the inverse of \(𝐵_2\):
    \[
    𝐵_2^{-1}𝑈 =
    \frac{1}{10} \begin{pmatrix}
    5 & 5 & 5 & -5 \\
    5 & 1 & 7 & -3 \\
    -10 & -4 & -8 & 12 \\
    -5 & -7 & -9 & 11
    \end{pmatrix} 
    \begin{pmatrix}
    2 \\ 1 \\ 0 \\ -2
    \end{pmatrix} 
    = \frac{1}{10} \begin{pmatrix}
    25 \\
    17 \\
    -48 \\
    -39
    \end{pmatrix}
    \]

6. 
- **Transformation Between Coordinates**:
  - Known coordinates \((𝑣_1, 𝑣_2, 𝑣_3, 𝑣_4)\) under the canonical basis are transformed through:
    \[
    𝐵_1^{-1}
    \begin{pmatrix}
    𝑣_1 \\
    𝑣_2 \\
    𝑣_3 \\
    𝑣_4
    \end{pmatrix} 
    = \begin{pmatrix}
    1 \\
    -2 \\
    2 \\
    0
    \end{pmatrix} 
    \]
  - Finding coordinates under a new basis \(\mathcal{B}_2\):
    \[
    𝐵_2^{-1}𝐵_1 
    \begin{pmatrix}
    1 \\
    -2 \\
    2 \\
    0
    \end{pmatrix}
    = \frac{1}{10} 
    \begin{pmatrix}
    10 & 10 & -5 & 20 \\
    12 & 6 & 5 & 14 \\
    -18 & -14 & 0 & -46 \\
    -14 & -12 & 5 & -18
    \end{pmatrix}
    \begin{pmatrix}
    1 \\
    -2 \\
    2 \\
    0
    \end{pmatrix} 
    = \begin{pmatrix}
    -2 \\
    1 \\
    1 \\
    2
    \end{pmatrix}
    \]

7. 
- **Key Formula for Transformation**:
  - Define matrices \(B\) and \(C\) where columns are vectors of the bases \(\mathcal{B}\) and \(\mathcal{C}\), respectively.
    - Transformation: 
      \[
      𝑋_{\mathcal{C}} = 𝐶^{-1}𝐵𝑋_{\mathcal{B}}
      \]
```
