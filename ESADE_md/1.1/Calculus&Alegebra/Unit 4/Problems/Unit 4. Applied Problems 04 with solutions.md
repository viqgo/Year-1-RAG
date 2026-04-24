# Unit 4. Applied Problems 04 with solutions

```markdown
# Unit 4: Introduction to Multivariable Calculus

## Applied Problems 04 with Solutions

### Problem Questions

1. **Level Curve and Direction Vector**
   - Let \( f: \mathbb{R}^2 \rightarrow \mathbb{R} \) be a differentiable function. Let \( c \) be the level curve of level \( k \), and let \( X = (x,y) \in c \).
   - Without using the theorem of orthogonality, show that a direction vector of \( c \) at point \( X \) can be calculated as:

     \[
     (f_y(X), -f_x(X))
     \]

   - **Hint:** Consider that \( y \) is a function of \( x \). Let’s say \( y = g(x) \), take \( F(x, y) = f(g_1, g_2) \), with \( g_1(X) = x \) and \( g_2(X,Y) = g(x) \), and apply the chain rule.

2. **Positive Definite Matrix**
   - **Definition:** 
     - \( A \) is **positive definite** if:

       \[
       X^T A X > 0, \, \forall X \neq 0_n
       \]

     - **Equivalent to:**
       - All eigenvalues of \( A \) are positive.
       - All determinants of the matrices formed by taking the first \( i \) rows and \( i \) columns of \( A \) are positive, \( 1 \leq i \leq n \).
       - All leading principal minors of \( A \) are positive.

   - **Function Definition:** Define \( sign(x) \) as:

     \[
     sign(x) = \begin{cases} 
     -1 & \text{if } x < 0 \\
     0 & \text{if } x = 0 \\
     1 & \text{if } x > 0 
     \end{cases}
     \]

   - **Matrix Significance:**
     - \( A \) being positive definite is equivalent to \( sign(LPM_i(A)) = 1, \ \forall i \).

   - **Extended Definitions:**
     - **Negative Definite:** All eigenvalues of \( A \) are negative if:

       \[
       sign_i(A) = (-1)^i, \, \forall i \in \{1, ..., n\}
       \]

     - **Indefinite:** Some eigenvalues of \( A \) are positive, and some are negative.
     - **Positive Semidefinite:** All eigenvalues of \( A \) are greater than or equal to zero.
     - **Negative Semidefinite:** All eigenvalues of \( A \) are less than or equal to zero.

3. **Calculation Problems:**
   - Let:

     \[
     \Pi(q_1, q_2, q_3, q_4) = -3q_1^4 + 2q_1^2 - 6q_2^2 - q_1q_2 - 2q_3^2 - q_3q_4 - 5q_4^4
     \]

   - **Tasks:**
     a) Calculate the gradient vector of \( \Pi(q_1, q_2, q_3, q_4) \) at \( Q = (1,0,2,-1) \).

     b) Calculate the directional derivative of \( \Pi \) at \( Q \), in the direction of the vector \( V = (1,1,2,\sqrt{3}) \).

     c) Calculate the Hessian Matrix of \( \Pi \) at \( Q \) and classify it according to its sign.

     d) Calculate the second order Taylor polynomial of \( \Pi \) at \( Q \).

4. **Tangent Plane Calculation:**
   - Calculate the tangent plane of \( f(x, y, s) = 3xs - \ln(-3x + 4s - y) + 2s^2 \) at \( X = (2, 5, 3) \).
```

---

## Calculus and Algebra

### Key Concepts and Definitions

1. **Gradient and Derivative:**
   - The gradient (\( \nabla \)) of a function \( f: \mathbb{R}^n \to \mathbb{R} \) is a vector containing all the partial derivatives of \( f \) with respect to its input variables.
   - **Directional Derivative:** Measures the rate at which a function changes at a point in the direction of a given vector.

2. **Hessian Matrix:**
   - A square matrix of second-order mixed partial derivatives of a scalar-valued function. It is used in optimization to study the local convexity/concavity of functions.
   
### Propositions and Proofs

#### Proposition 4:
- **Statement:** If \( f: \mathbb{R}^n \to \mathbb{R} \) is a function such that \( f(X) = V^T X \) for a given \( V \in \mathbb{R}^n \), then \( \nabla f(X) = V \).

#### Proposition 5:
- **Statement:** If \( f: \mathbb{R}^n \to \mathbb{R} \) is a function such that \( f(X) = X^T M X \) for a given symmetric matrix \( M \in \mathbb{M}_{n \times n} \), then \( \nabla f(X) = 2MX \).

### Example Problems

#### Problem 6

Let \( f: \mathbb{R}^4 \to \mathbb{R} \) be defined as:

\[ f(X) = 3 + V \cdot X + \frac{1}{2} X^T M X \]

where:

\[
V = 
\begin{pmatrix}
2 \\
3 \\
-1 \\
1
\end{pmatrix}
\]

\[
M = 
\begin{pmatrix}
3 & 6.6 & -6.6 & 1.4 \\
0 & 7.2 & -3.2 & -0.2 \\
0 & 2.8 & 1.2 & -0.8 \\
0 & 2.4 & -2.4 & 2.6
\end{pmatrix}
\]

Points: \( P = (0,0,0,0) \) and \( Q = (1,1,1,1) \).

#### Tasks

a) **Gradient Vector:**
   - Find the gradient vector (\( \nabla f \)) at \( P \) and \( Q \).

b) **Directional Derivatives:**
   - Compute the directional derivatives of \( f \) at \( P \) and \( Q \) in the directions of vectors:

\[
V_1 = 
\begin{pmatrix}
1 \\
2 \\
3 \\
4
\end{pmatrix}
,
V_2 = 
\begin{pmatrix}
1 \\
0 \\
0 \\
0
\end{pmatrix}
,
V_3 = 
\begin{pmatrix}
0 \\
1 \\
1 \\
0
\end{pmatrix}
,
V_4 = 
\begin{pmatrix}
4 \\
3 \\
2 \\
1
\end{pmatrix}
\]

c) **Hessian Matrix:**
   - Find the Hessian matrix of \( f \) at \( P \) and \( Q \).

---

```markdown
# Calculus and Algebra

## Core Concepts and Explanations

1. **Differentiating a Function:**
   - Given an expression \( c \) such that \( f(X) = k \) or equivalently \( f(x, y) = k \), we can differentiate both sides of the equation using the chain rule. Assuming the points on \( c \) are given by \( x \) and a function of \( x \), say \( y = g(x) \), the equation becomes:
     \[
     f_x'(X)x_x' + f_y'(X)g_x'(x) = 0
     \]
     - This shows that \( f_y'(X)g_x'(x) = -f_x'(X) \).
     - The slope of the tangent line to \( c \) at \( X \) is given by \( g'(X) \).
     - A direction vector of \( c \) can be expressed as \( (k, kg'(x)) \). Choosing \( k = -f_x'(X) \), a direction vector of \( c \) will therefore be \( (f_y'(X), -f_x'(X)) \).

2. **Problem Set Analysis:**

   ### a) Gradient Calculation
   - For a function \( \Pi \), the gradient \( \nabla \Pi \) is calculated as:
     \[
     \nabla \Pi = (-12q_1^3 + 4q_1 - q_2, -12q_2 - q_1, -4q_3 - q_4, -q_3 - 20q_4^3)
     \]
     - Evaluated at \( Q \), \( \nabla \Pi(Q) = (-8, -1, -7, 18) \).

   ### b) Projections on a Vector 
   - Given a unit vector \( \hat{V} = \left(\frac{1}{3}, \frac{1}{3}, \frac{2}{3}, \frac{1}{\sqrt{3}}\right) \).
   - Projection \( \Pi \hat{V}'(Q) \) is calculated as:
     \[
     \frac{18\sqrt{3} - 23}{3} \approx 2.7256
     \]

   ### c) Hessian and Definiteness
   - The Hessian matrix \( \mathcal{H}\Pi \) is given by:
     \[
     \mathcal{H}\Pi = 
     \begin{pmatrix} 
     -36q_1^2 + 4 & -1 & 0 & 0 \\ 
     -1 & -12 & 0 & 0 \\ 
     0 & 0 & -4 & -1 \\ 
     0 & 0 & -1 & -60q_4^2 
     \end{pmatrix}
     \]
     - Evaluated at \( Q \), \( \mathcal{H}\Pi(Q) \) becomes:
       \[
       \begin{pmatrix} 
       -32 & -1 & 0 & 0 \\ 
       -1 & -12 & 0 & 0 \\ 
       0 & 0 & -4 & -1 \\ 
       0 & 0 & -1 & -60 
       \end{pmatrix}
       \]
     - Calculate the leading principal minors to determine definiteness:
       - **LPM1**: Sign check on \(-32\) is negative \((-1)\).
       - **LPM2**: Determinant \(|-32 -1; -1 -12|\) is positive \((1)\).
       - **LPM3**: Determinant \(|-32 -1 0; -1 -12 0; 0 0 -4|\) is negative \((-1)\).
       - **LPM4**: Determinant \(|\mathcal{H}\Pi(Q)|\) is positive \( (1) \).
     - Therefore, \( \mathcal{H}\Pi(Q) \) is negative definite.

   ### d) Second-Order Taylor Polynomial
   - For \( X = (x_1, x_2, x_3, x_4) \), the polynomial is:
     \[
     P_2(X) = \Pi(Q) + \nabla \Pi(Q) \cdot (X - Q) + \frac{1}{2}(X - Q)^T \mathcal{H}\Pi(Q)(X - Q)
     \]
     - Expanded:
       \[
       P_2(X) = -12 - 8(x_1 - 1) - x_2 - 7(x_3 - 2) + 18(x_4 + 1) - 10(x_1 - 1)^2 - (x_1 - 1)x_2 - 6x_2^2 - 2(x_3 - 2)^2 - (x_3 - 2)(x_4 + 1) - 30(x_4 + 1)^2
       \]

3. **Tangent Plane Expression:**
   - The tangent plane to \( f \) at \( X \) is:
     \[
     T(x, y, s) = f(2, 5, 3) + \nabla f(2, 5, 3) \cdot \begin{pmatrix} x - 2 \\ y - 5 \\ s - 3 \end{pmatrix}
     \]
     - Given \( f(2, 5, 3) = 36 \) and \( \nabla f(x, y, s) = \left(3s + \frac{3}{-3x + 4s - y}, \frac{1}{-3x + 4s - y}, 3x - \frac{4}{-3x + 4s - y} + 4s\right) \),
     - We find:
       \[
       T(x, y, s) = 36 + (12 \cdot (x - 2) + 1 \cdot (y - 5) + 14 \cdot (s - 3))
       \]

4. **Gradient of a Summation Function:**
   - For a function \( f(x_1, \ldots, x_n) = \sum_{i=1}^{n} v_ix_i \),
     - The partial derivative \( f_{x_i}' = v_i \), which represents the \( i \)-th coordinate of vector \( V \).
```

---

```markdown
# Calculus and Algebra

## Core Concepts and Explanations

### Function Derivative in Terms of Symmetric Matrix

Given the function:
\[ f(x_1, \ldots, x_n) = \sum_{i=1}^{n} \sum_{j=1}^{n} x_i m_{i,j} x_j \]

- **Symmetric Matrix**: \( M \) is symmetric, causing equal parts in certain terms.
- The derivative of \( f \) with respect to \( x_i \) is:
\[ f_{x_i}'(X) = 2m_{i,i}x_i + 2 \sum_{\substack{j=1 \\ j \neq i}}^n m_{i,j}x_j = 2 \sum_{j=1}^{n} m_{i,j}x_j \]
- This derivative equals twice the \( i \)-th coordinate of the matrix-vector product \( MX \).

## Definitions, Formulas, and Their Meaning

### Gradient Vector

The gradient of function \( f \) at a point \( X \) is given by:
\[ \nabla f(X) = V + MX \]

**Example Calculations**:
- At point \( P \),
  \[ \nabla f(P) = V = \begin{pmatrix} 2 \\ 3 \\ -1 \\ 1 \end{pmatrix} \]
- At point \( Q \),
  \[ \nabla f(Q) = V + MQ = \begin{pmatrix} 2 \\ 3 \\ -1 \\ 1 \end{pmatrix} + \begin{pmatrix} 4.4 \\ 3.8 \\ 3.2 \\ 2.6 \end{pmatrix} = \begin{pmatrix} 6.4 \\ 6.8 \\ 2.2 \\ 3.6 \end{pmatrix} \]

### Directional Derivatives

Directional derivatives along specified unit vectors are calculated as follows:
- Unit vectors:
  \[ V_1̂ = \frac{1}{\sqrt{30}} \begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}, \quad V_2̂ = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}, \]
  \[ V_3̂ = \frac{1}{\sqrt{2}} \begin{pmatrix} 0 \\ 1 \\ 1 \\ 0 \end{pmatrix}, \quad V_4̂ = \frac{1}{\sqrt{30}} \begin{pmatrix} 4 \\ 3 \\ 2 \\ 1 \end{pmatrix} \]

- Calculations at \( Q \):
  \[ f_{V_1̂}'(Q) = \frac{41}{\sqrt{30}}, \quad f_{V_2̂}'(Q) = 6.4, \]
  \[ f_{V_3̂}'(Q) = \frac{9}{\sqrt{2}}, \quad f_{V_4̂}'(Q) = \frac{54}{\sqrt{30}} \]

- Calculations at \( P \):
  \[ f_{V_1̂}'(P) = \frac{9}{\sqrt{30}}, \quad f_{V_2̂}'(P) = 2, \]
  \[ f_{V_3̂}'(P) = \frac{2}{\sqrt{2}}, \quad f_{V_4̂}'(P) = \frac{16}{\sqrt{30}} \]
```
