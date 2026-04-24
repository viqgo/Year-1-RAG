# Unit 3. Applied Problems 07 with solutions

```markdown
# Linear Algebra: Applied Problems with Solutions

## Vector Spaces

### 1. Orthogonal Set in ℝ𝑛
**Problem:** Prove that if {𝑋₁, 𝑋₂, ..., 𝑋ₖ} is an orthogonal set in ℝⁿ, then:

\[
\left\| \sum_{i=1}^{k} 𝑋_i \right\|^2 = \sum_{i=1}^{k} \|𝑋_i\|^2
\]

**Explanation:** In an orthogonal set, each pair of distinct vectors is orthogonal, meaning their dot product is zero. The formula shows that the square of the norm of the sum of orthogonal vectors is equal to the sum of the squares of their norms.

### 2. Closest Vector in Span

**Problem:** Determine the vector in 𝕊=span{(
\[
\begin{pmatrix}
1 \\
0 \\
1 \\
0 \\
\end{pmatrix},
\begin{pmatrix}
1 \\
2 \\
-1 \\
-2 \\
\end{pmatrix}
\]
)} that is closest to 𝑋=(
\[
\begin{pmatrix}
1 \\
3 \\
3 \\
1 \\
\end{pmatrix}
\]
).

**Explanation:** Finding the closest vector involves projecting 𝑋 onto the span. This can be done using the formula for projections in vector spaces.

### 3. Line of Best Fit

**Problem:** Given the data set {(1,7), (2,4), (3,−2), (4,−1)}, obtain the line of best fit.

**Explanation:** The line of best fit, or regression line, minimizes the sum of squared differences between the observed values and the values predicted by the line. This can be found using the least squares method.

### 4. Predicting Amazon’s Net Sales

**Problem:** The data set {(22,514.0), (23,574.8), (24,638.0)} represents the annual net sales of Amazon 𝑦ᵢ, in billions of USD, for the year 𝑥ᵢ measured from 2000.

- **Linear Model:** Use a linear regression to model the sales.
- **Quadratic Model:** Use a quadratic regression for potentially more accuracy.

- **Task:** Predict Amazon’s net sales for 2025 by solving the appropriate normal system for each model.

**Explanation:** Use the methods of least squares to determine the coefficients. A linear model will assume a straight-line relationship while a quadratic model will allow the predictions to consider a polynomial of degree two.

**Note:** Problem 4 involves using appropriate mathematical software to handle calculations efficiently.
```

---

```markdown
# Calculus and Algebra

## Vector Spaces

### Problem Answers

1. 

   \[
   \left\| \sum_{i=1}^{k} X_i \right\|^2 = \left\| X_1 + X_2 + \cdots + X_k \right\|^2 = (X_1 + X_2 + \cdots + X_k) \cdot (X_1 + X_2 + \cdots + X_k)
   \]

   \[
   = X_1 \cdot (X_1 + X_2 + \cdots + X_k) + \cdots + X_k \cdot (X_1 + X_2 + \cdots + X_k)
   \]

   \[
   = X_1 \cdot X_1 + \cdots + X_k \cdot X_k = \|X_1\|^2 + \cdots + \|X_k\|^2 = \sum_{i=1}^{k} \|X_i\|^2
   \]

2. 

   We first need an orthonormal basis for \( \mathbb{S} \). We note that the two vectors in its spanning set are indeed orthogonal, and therefore linearly independent. We just need to normalize them:

   \[
   \{\hat{X}, \hat{Y}\} = \left\{ \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix}, \frac{1}{\sqrt{10}} \begin{pmatrix} 1 \\ 2 \\ -1 \\ -2 \end{pmatrix} \right\}
   \]

   This is an orthonormal basis for \( \mathbb{S} \). By the Approximation Theorem, the vector in \( \mathbb{S} \) closest to \( X \) is:

   \[
   \text{proj}_{\mathbb{S}}(X)= \left(\frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix} \cdot \begin{pmatrix} 1 \\ 3 \\ 3 \\ 1 \end{pmatrix} \right) \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix} + \left(\frac{1}{\sqrt{10}} \begin{pmatrix} 1 \\ 2 \\ -1 \\ -2 \end{pmatrix} \cdot \begin{pmatrix} 1 \\ 3 \\ 3 \\ 1 \end{pmatrix} \right) \frac{1}{\sqrt{10}} \begin{pmatrix} 1 \\ 2 \\ -1 \\ -2 \end{pmatrix} = \frac{1}{5} \begin{pmatrix} 11 \\ 2 \\ 9 \\ -2 \end{pmatrix}
   \]

3. 

   We have \( X = \begin{pmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{pmatrix} \) and \( Y = \begin{pmatrix} 7 \\ 4 \\ -2 \\ -1 \end{pmatrix} \).

   Thus \( X^T = \begin{pmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 1 \\ 3 & 4 \end{pmatrix} \) and so

   \[
   X^TX = \begin{pmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 1 \\ 3 & 4 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{pmatrix} = \begin{pmatrix} 4 & 10 \\ 10 & 30 \end{pmatrix}
   \]

   \[
   X^TY = \begin{pmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 1 \\ 3 & 4 \end{pmatrix} \begin{pmatrix} 7 \\ 4 \\ -2 \\ -1 \end{pmatrix} = \begin{pmatrix} 8 \\ 5 \end{pmatrix}
   \]

   Therefore, letting \( A = \begin{pmatrix} a \\ b \end{pmatrix} \) be the fitting polynomial coefficient vector, the normal system is \( X^TX A = X^TY \) which gives:

   \[
   \begin{pmatrix} 4 & 10 \\ 10 & 30 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 8 \\ 5 \end{pmatrix}
   \]

   Solving, \( A = \begin{pmatrix} \frac{19}{2} \\ -3 \end{pmatrix} \). Therefore the line of best fit is:

   \[
   f(x) = \frac{19}{2} - 3x
   \]

4. 

   **Linear Model:**

   First, for the linear model, we have \( X = \begin{pmatrix} 1 & 22 \\ 1 & 23 \\ 1 & 24 \end{pmatrix} \) and \( Y = \begin{pmatrix} 514.0 \\ 574.8 \\ 638.0 \end{pmatrix} \). Letting \( A = \begin{pmatrix} a \\ b \end{pmatrix} \) be the fitting polynomial coefficient vector, we use Wolfram Alpha to solve the normal system \( X^TX A = X^TY \) and obtain

   \[
   a = -850.4, \quad b = 62
   \]

   Therefore the line of best fit is:

   \[
   f(x) = -850.4 + 62x
   \]

   With this model, we predict:

   \[
   f(25) = -850.4 + 62 \cdot 25 = 699.6
   \]

   i.e. sales of 699.6 billion USD in 2025.

   **Quadratic Model:**

   Next, for the quadratic model, we have \( X = \begin{pmatrix} 1 & 22 & 22^2 \\ 1 & 23 & 23^2 \\ 1 & 24 & 24^2 \end{pmatrix} \) and \( Y = \begin{pmatrix} 514.0 \\ 574.8 \\ 638.0 \end{pmatrix} \). Letting \( A = \begin{pmatrix} a \\ b \\ c \end{pmatrix} \) be the fitting polynomial coefficient vector, we use Wolfram Alpha to solve the normal system \( X^TX A = X^TY \) and obtain

   \[
   a = -216.4, \quad b = 6.8, \quad c = 1.2
   \]

   Therefore the parabola of best fit is:

   \[
   f(x) = -216.4 + 6.8x + 1.2x^2
   \]

   With this model, we predict:

   \[
   f(25) = -216.4 + 6.8 \cdot 25 + 1.2 \cdot 25^2 = 703.6
   \]

   i.e. sales of 703.6 billion USD in 2025.
```
