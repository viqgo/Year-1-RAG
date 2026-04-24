# Unit 4. Individual Test 02 with solutions

```markdown
# Unit 4: Introduction to Multivariable Calculus

## Individual Test on Unit 4

Let \( f(x, y) = x^3 + axy + y^3 \).

### 1. Finding Stationary Points

- **Objective**: Determine the stationary points of \( f(x, y) \) in terms of \( a \).
- **Method**: Set the gradient \(\nabla f(x, y) = (3x^2 + ay, ax + 3y^2) = (0,0)\).

#### Solution:
- If \( a = 0 \):
  - The system solution is only \((x, y) = (0, 0)\).

- If \( a \neq 0 \):
  - Solving:

    \[
    \begin{align*}
    3x^2 + ay &= 0 \\
    ax + 3y^2 &= 0
    \end{align*}
    \]

  - Results in:
  
    \[
    \begin{align*}
    y &= -\frac{3x^2}{a} \\
    ax + 3\left(-\frac{3x^2}{a}\right)^2 &= 0
    \end{align*}
    \]

  - Solutions when \( x = 0 \) or \( x^3 = -\frac{a^3}{27} \).

- **Stationary Points**:
  - \( P = \left(-\frac{a}{3}, -\frac{a}{3}\right) \)
  - \( Q = (0, 0) \) for all \( a \in \mathbb{R} \) (when \( a = 0, P = Q \))

### 2. Classifying Stationary Points

- **Objective**: Classify the stationary points in terms of \( a \).
- **Hessian Matrix**: \( \mathcal{H}f(x, y) = \begin{pmatrix} 6x & a \\ a & 6y \end{pmatrix} \)

#### Analysis:
- **At point \( P \)** (\( -\frac{a}{3}, -\frac{a}{3} \)):

  \[
  \mathcal{H}f(P) = \begin{pmatrix} -2a & a \\ a & -2a \end{pmatrix}
  \]

  - The determinant of \( \mathcal{H}f(P) \) is:
    - If \( a > 0 \), \( \mathcal{H}f(P)_{1,1} = -2a < 0 \) (max)
    - If \( a < 0 \), \( \mathcal{H}f(P)_{1,1} = -2a > 0 \) (min)

- **At point \( Q \)** (\(0, 0\)):

  \[
  \mathcal{H}f(Q) = \begin{pmatrix} 0 & a \\ a & 0 \end{pmatrix}
  \]

  - The determinant is \( -a^2 \), indicating:
    - \( Q \) is a saddle point.

#### Conclusion:
- Stationary point \( P \) varies with \( a \):
  - \( a > 0 \), \( P \) is a maximum.
  - \( a < 0 \), \( P \) is a minimum.
- \( Q \) remains a saddle point regardless of \( a \).

---
```
