# Unit 4. Individual Test 01 with solutions

```markdown
# Unit 4: Introduction to Multivariable Calculus
## Individual Test on Unit 4

### Problem Statement

Let \( f : \mathbb{R}^n \to \mathbb{R} \) be a function such that 

\[
f(X) = 3 + V^T X + \frac{1}{2} X^T M X
\]

for a given vector \( V \in \mathbb{R}^n \) and a given symmetric matrix \( M \in \mathcal{M}_{n \times n} \). Let 

\[
P = \begin{pmatrix} p_1 \\ \vdots \\ p_n \end{pmatrix} \in \mathbb{R}^n
\]

where 

\[
V = \begin{pmatrix} v_1 \\ \vdots \\ v_n \end{pmatrix} \in \mathbb{R}^n
\]

1. **(3 Points)** Prove that \( \mathcal{H}f(P) = M \).

2. **(Extra 1 Point)** Explain the relationship between stationary points and directional derivatives.

### Solutions

1. **Proving \( \mathcal{H}f(P) = M \):**

   - From the definition of the Hessian matrix, \( h_{f,i,j} \) will be the partial derivative, with respect to \( x_j \), of the partial derivative of \( f \) with respect to \( x_i \), i.e., the partial derivative, with respect to \( x_j \), of the \( i^{th} \) row of \( \nabla f(X) \).

   - We know from applied problems that 

     \[
     \nabla f(X) = V + MX
     \]

   - So the \( i^{th} \) component of the gradient vector will be

     \[
     v_i + \sum_{k=1}^{n} m_{i,k} x_k
     \]

   - Therefore,

     \[
     h_{f,i,j} = \frac{\partial (v_i + \sum_{k=1}^{n} m_{i,k} x_k)}{\partial x_j} = m_{i,j}
     \]

   - Thus, 

     \[
     \mathcal{H}f(X) = M
     \]

   - In particular,

     \[
     \mathcal{H}f(P) = M
     \]

2. **Relationship Between Stationary Points and Directional Derivatives:**

   - A stationary point of a given function is a point such that the gradient vector at that point is the null vector.

   - The dot product between the gradient vector at a stationary point and any other vector will be zero.

   - Hence, at a stationary point, all directional derivatives are equal to zero.
```
