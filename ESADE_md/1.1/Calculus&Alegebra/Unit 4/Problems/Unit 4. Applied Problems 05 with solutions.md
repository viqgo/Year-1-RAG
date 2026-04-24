# Unit 4. Applied Problems 05 with solutions

```markdown
# Calculus and Algebra

## UNIT 4. INTRODUCTION TO MULTIVARIABLE CALCULUS - APPLIED PROBLEMS

### Problem Questions

1. **Stationary Points and Classification**
   - a) Find the stationary points of the given functions and classify them.
     - (i) For the function \( f(x,y,z) \) with gradient \( \nabla f(x,y,z) = (2x, 2y-2, z^3-z) \).
     - (ii) For the function \( g(x,y) = 8x^3 + 2xy - 3x^2 + y^2 + 1 \).

   - b) Use the point \( P = (-1, 1) \) to demonstrate that the minimum obtained for \( g(x,y) \) is a local minimum, but not a global one.

2. **Gradient and Stationary Points**
   - The gradient vector of a function \( g(x,y) \) is given by \( \nabla g(x,y) = (e^x - ay, -ax + y - \frac{1}{a}) \).
   - a) Prove that \( P_1 = (0, \frac{1}{a}) \) is a stationary point of \( g(x,y) \).
   - b) Compute the Hessian matrix of \( g(x,y) \) at \( P_1 \).
   - c) Determine the values of \( a \) such that \( P_1 \) is a minimum of \( g(x,y) \).
   - d) Identify the conditions under which \( P_1 \) will be a maximum of \( g(x,y) \).

3. **True or False Statements**
   - Analyze the following statements and provide justification for your answers.
   - a) Given \( \nabla f(1,0) = (0,0) \) and the Hessian \( \mathcal{H}_f(1,0) = \left(\begin{array}{cc} -6 & 0 \\ 0 & 2 \end{array}\right) \), determine if \( P_1 = (1,0) \) is a saddle point of the function \( f(x,y) \).
   - b) Given \( \nabla g(2,2) = (0,1) \) and the Hessian \( \mathcal{H}_g(2,2) = \left(\begin{array}{cc} 1 & 0 \\ 0 & 2 \end{array}\right) \), ascertain if \( P_2 = (2,2) \) is a minimum of the function \( g(x,y) \).
   - c) For \( \nabla h(1,-1) = (0,0) \) and the Hessian \( \mathcal{H}_h(x,y) = \left(\begin{array}{cc} 6xy & 3x^2 \\ 3x^2 & -e^y+1 \end{array}\right) \), verify whether \( P_3 = (1,-1) \) is a maximum of the function \( h(x,y) \).

4. **Profit Maximization for a Product**
   - A manufacturer aims to sell a new product, with a production cost of 1€ per unit and a selling price of 3€ per unit.
   - The manufacturer incurs a fixed cost consisting of investments in promotion and product development.
   - Assuming investments of \( x \) thousand euros in promotion and \( y \) thousand euros in product development, the approximate consumer purchase is:
     \[
     \frac{4y}{y+2} + \frac{10x}{x+5}
     \]
   - Calculate the optimal investment in promotion and product development to maximize profits.
```

---

```markdown
## Calculus and Algebra Study Notes

### Problem 5: New Logistics Center Location

- **Objective**: The company needs a new logistics center close to its 3 biggest customers (A, B, and C). 
- **Current Situation**: 
  - Current center is located with customer B, but space is limited.
  - Distance from the current center:
    - 1 mile East and 5 miles North to customer A.
    - 8 miles East to customer C.

#### Coordinate System and Location
- **Using East–North Coordinate System**: 
  - Origin is the current logistics center.
  - Each location is a point `(x, y)`:
    - `x` = miles East.
    - `y` = miles North.
  - Locations:
    - Customer A: `(1, 5)`
    - Current Location (Customer B): `(0, 0)`
    - Customer C: `(8, 0)`

#### Formula
- **Squared Distance**:
  - Points `P1 = (x1, y1)` and `P2 = (x2, y2)`.
  - Distance: `d(P1, P2) = (x2 - x1)^2 + (y2 - y1)^2`.

#### Task
- **Calculate**: Determine the new logistics center location minimizing the sum of squared distances to the customers.

---

### Problem 6: Gradient and Stationary Points

#### Given Functions
- `f(x, y) = x + 2e^y + \frac{20}{3}y`
- `g(x, y) = \frac{y^2 + x^2}{2} - 9x + y^2 - 6y`
- `h(x, y) = f(g(x, y), y) - 2e^y`

#### Tasks and Concepts

**a) Gradient Vector**
- Calculate `∇h(x, y)`.

**b) Stationary Points**
- Find stationary points for `f(x, y)`, `g(x, y)`, and `h(x, y)`.

**c) Classification of Stationary Points**
- Determine the nature of the stationary points for `f(x, y)` and `g(x, y)`.

**d) Optional: Classification of `h(x, y)` Points**
- Use level curves map to aid in classification.

#### Graph Analysis
- The map of level curves can assist in understanding the behavior of `h(x, y)` and the location of stationary points.
```

---

```markdown
## Calculus and Algebra 

### Question 7

**Given the functions:**

- \( f(x, y) = \frac{1}{2} x^2 y - 2xy \)
- \( g(x, y) = -2xy + e^y + y^3 - \frac{11}{2} y \)
- \( h(x, y) = f(x, y) + g(x, y) \)

#### Tasks:

**a) Calculate the gradient vector of \( h(x, y) \).**

The gradient vector is found by taking partial derivatives of \( h(x, y) \) with respect to \( x \) and \( y \).

- \( \nabla h(x, y) = \left( \frac{\partial h}{\partial x}, \frac{\partial h}{\partial y} \right) \)

**b) Find the stationary points of \( f(x, y) \), \( g(x, y) \), and \( h(x, y) \).**

A stationary point occurs where the gradient is zero:

1. **Set the gradient of each function to zero:**

   - For \( h(x, y) \): \( \nabla h(x, y) = 0 \)

   - Solve the resulting system of equations.

2. **Wolfram Alpha output hint:**

   - Equation: \( e^y + 3y^2 = \frac{27}{2} \)
   - Solutions:  \( y \approx -2.11179 \) and \( y \approx 1.65828 \)

**c) Classify the stationary points, if they exist, for each function \( f(x, y) \), \( g(x, y) \), and \( h(x, y) \).**

- Use the second derivative test or other methods to determine the nature (e.g., minimum, maximum, saddle point) of each stationary point.
```

---

```markdown
# Calculus and Algebra

## Problem Answers

### 1. 

#### a) 

##### (i)
To find the stationary points of the function \( f(x, y, z) \), we solve:
\[ 
\nabla f(x, y, z) = 0 \Leftrightarrow 
\begin{cases}
  2x = 0 \\
  2y - 2 = 0 \\
  z^3 - z = 0 
\end{cases}
\]
This gives:
\[ 
\begin{cases}
  x = 0 \\
  y = 1 \\
  z \in \{-1, 0, 1\} 
\end{cases} 
\]

Thus, there are 3 stationary points: \( P_1 = (0,1,-1) \), \( P_2 = (0,1,0) \), and \( P_3 = (0,1,1) \).

To classify these points, we calculate the Hessian matrix of \( f \):
\[ 
\mathcal{H}f(x, y, z) = 
\begin{bmatrix} 
  \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} & \frac{\partial^2 f}{\partial x \partial z} \\ 
  \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} & \frac{\partial^2 f}{\partial y \partial z} \\ 
  \frac{\partial^2 f}{\partial z \partial x} & \frac{\partial^2 f}{\partial z \partial y} & \frac{\partial^2 f}{\partial z^2} 
\end{bmatrix}
= 
\begin{bmatrix} 
  2 & 0 & 0 \\ 
  0 & 2 & 0 \\ 
  0 & 0 & 3z^2 - 1 
\end{bmatrix}
\]
This matrix is diagonal, so the eigenvalues are the diagonal elements.

- \( \mathcal{H}f(P_1) = 
\begin{bmatrix} 
  2 & 0 & 0 \\ 
  0 & 2 & 0 \\ 
  0 & 0 & 2 
\end{bmatrix} \) is positive definite, thus \( P_1 \) is a local minimum.
  
- \( \mathcal{H}f(P_2) = 
\begin{bmatrix} 
  2 & 0 & 0 \\ 
  0 & 2 & 0 \\ 
  0 & 0 & -1 
\end{bmatrix} \) is indefinite, thus \( P_2 \) is a saddle point.
  
- \( \mathcal{H}f(P_3) = 
\begin{bmatrix} 
  2 & 0 & 0 \\ 
  0 & 2 & 0 \\ 
  0 & 0 & 2 
\end{bmatrix} \) is positive definite, thus \( P_3 \) is a local minimum.

##### (ii)
For the function \( g(x, y) \), solve:
\[ 
\nabla g(x, y) = 0 \Leftrightarrow (24x^2 + 2y - 6x, 2x + 2y) = 0 \Leftrightarrow 
\begin{cases}
  24x^2 + 2y - 6x = 0 \\
  2x + 2y = 0 
\end{cases} 
\]
Solving gives:
\[ 
\begin{cases}
  24x^2 - 8x = 0 \\
  2y = -2x 
\end{cases}
\]
This results in points \( (x, y) = (0, 0) \) or \( (x, y) = \left(\frac{1}{3}, -\frac{1}{3}\right) \).

To classify these points, calculate the Hessian matrix of \( g \):
\[ 
\mathcal{H}g(x, y) = 
\begin{bmatrix} 
  48x - 6 & 2 \\ 
  2 & 2 
\end{bmatrix} 
\]

- \( \mathcal{H}g(0, 0) = 
\begin{bmatrix} 
  -6 & 2 \\ 
  2 & 2 
\end{bmatrix} \), determinant \( |\mathcal{H}g(0, 0)| = -16 < 0 \), indicates this is a saddle point.
  
- \( \mathcal{H}g\left(\frac{1}{3}, -\frac{1}{3}\right) = 
\begin{bmatrix} 
  10 & 2 \\ 
  2 & 2 
\end{bmatrix} \), positive definite as \( \mathcal{H}g_{1,1}\left(\frac{1}{3}, -\frac{1}{3}\right) = 10 > 0 \) and determinant \( |\mathcal{H}g\left(\frac{1}{3}, -\frac{1}{3}\right)| = 16 \). Hence, \( \left(\frac{1}{3}, -\frac{1}{3}\right) \) is a minimum.

#### b) 
Evaluate the function \( g \) at the points found:
- \( g(P) = -8 - 2 - 3 + 1 + 1 = -11 \)
- \( g\left(\frac{1}{3}, -\frac{1}{3}\right) = \frac{8}{27} - \frac{2}{9} - \frac{3}{9} + \frac{1}{9} + 1 = \frac{23}{27} \)

Since \( \frac{23}{27} > -11 \), the point \( \left(\frac{1}{3}, -\frac{1}{3}\right) \) is not a global minimum of \( g \). 
```

---

```markdown
# Calculus and Algebra

## Stationary Points and Hessian

### Stationary Point Analysis

1. **Gradient and Stationary Points**
   - The point \( P_1 = (0, \frac{1}{a}) \) is determined to be a stationary point of \( g \) based on the gradient:
     \[
     \nabla g(P_1) = \left( e^0 - a, 0 + \frac{1}{a} - \frac{1}{a} \right) = (0, 0)
     \]

2. **Hessian Matrix Evaluation**
   - The Hessian matrix of \( g \) is:
     \[
     \mathcal{H}g(x, y) = \begin{pmatrix} e^x - a & -a \\ -a & 1 \end{pmatrix}
     \]
   - At \( P_1 \), it becomes:
     \[
     \mathcal{H}g(P_1) = \begin{pmatrix} 1 & -a \\ -a & 1 \end{pmatrix}
     \]

3. **Conditions for a Minimum**
   - For \( P_1 \) to be a minimum, \( \mathcal{H}g(P_1) \) must be positive definite. The condition for positive definiteness is:
     \[
     1 - a^2 > 0 \quad \Rightarrow \quad a^2 < 1 \quad \text{or} \quad -1 < a < 1
     \]

4. **Maximum Analysis**
   - Given \( h_{g_{1,1}}(P_1) = 1 > 0 \), the Hessian matrix at \( P_1 \) is never negative definite.
   - Therefore, \( P_1 \) can never be a maximum for any value of \( a \).

## Additional Points and Properties

1. **Properties of Stationary Points**
   - **True Statement**: \((1,0)\) is a stationary point where the Hessian matrix is indefinite.

2. **Counterexamples**
   - **False Statement**: \((2,2)\) is not a stationary point. Example: 
     \[
     g(x, y) = \frac{x^2}{2} - 2x + y^2 - 3y
     \]
     - Gradient at \((2,2)\): \(\nabla g(2,2) = (0, 1)\)
     - Hessian matrix: 
       \[
       \mathcal{H}g(2,2) = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}
       \]

3. **Indefinite Hessian**
   - **False Declaration**: Even though \( P_3 \) is a stationary point, the Hessian:
     \[
     \mathcal{H}h(P_3) = \begin{pmatrix} -6 & 3 \\ 3 & -1 \end{pmatrix}
     \]
     - Determinant: \(|\mathcal{H}h(P_3)| = -3 < 0\)
     - \( P_3 \) is a saddle point, not a maximum.

## Cost, Income, and Profit Functions

1. **Cost Function**
   - The cost function \( C(x, y) \) is composed of fixed and variable costs:
     \[
     C(x, y) = (x + y) + 1\left(\frac{4y}{y+2} + \frac{10x}{x+5}\right)
     \]

2. **Income Function**
   - Calculated in thousand euros:
     \[
     I(x, y) = 3 \left(\frac{4y}{y+2} + \frac{10x}{x+5}\right)
     \]

3. **Profit Function**
   - The profit function \( \Pi(x, y) \) is defined by:
     \[
     \Pi(x, y) = 2 \left(\frac{4y}{y+2} + \frac{10x}{x+5}\right) - x - y = \frac{-y^2 + 6y}{y+2} + \frac{-x^2 + 15x}{x+5}
     \]
   - Gradient vector:
     \[
     \nabla \pi(x, y) = \left( 
     \frac{-y^2 - 4y + 12}{(y+2)^2}, \frac{-x^2 - 10x + 75}{(x+5)^2} 
     \right)
     \]

4. **Optimization Conditions**
   - To find stationary points where \(\nabla f(x, y) = (0, 0)\):
     \[
     \begin{align*}
     -y^2 - 4y + 12 &= 0 \quad \Rightarrow \quad y = 2\\
     -x^2 - 10x + 75 &= 0 \quad \Rightarrow \quad x = 5
     \end{align*}
     \]
   - Note: Negative values for \( x \) and \( y \) are not considered as they fall outside the domain.
```

---

```markdown
## Optimal Investment and Profit Calculation

The optimal profits are achievable by investing 5,000 EUR in promotion and 2,000 EUR in product development. This level of investment results in a profit of 7,000 EUR, achieving a Return on Investment (ROI) of 100%.

### Mathematical Derivation

The Hessian matrix of investment is defined as:

\[
\mathcal{H} \Pi(X, Y) = \begin{pmatrix} \frac{2(15x-x^2)}{(x+5)^3} & \frac{2(15-2x)}{(x+5)^2} - \frac{2}{x+5} \\ 0 & \frac{2(6y-y^2)}{(y+2)^3} \end{pmatrix}
\]

For \(\mathcal{H} \Pi(5, 2)\), the matrix becomes:

\[
\begin{pmatrix} 0 & 0 \\ 0 & -\frac{1}{2} \end{pmatrix}
\]

This matrix is negative definite, signifying a local maximum point.

## Location Optimization for Logistics Center

### Objective

Minimize the function \(D(x, y)\), which represents the distance to three customers:

\[
D(x, y) = d(P, A) + d(P, B) + d(P, C)
\]

Expressed as:

\[
D(x, y) = (x-1)^2 + (y-5)^2 + (x-0)^2 + (y-0)^2 + (x-8)^2 + (y-0)^2 = 3x^2 - 18x + 3y^2 - 10y + 90
\]

### Stationary Point Calculation

Finding \(\nabla D = 0\):

\[
\nabla D = (6x - 18, 6y - 10) = (0, 0) \Rightarrow (x, y) = \left(\frac{3}{5}, \frac{3}{5}\right)
\]

This is a stationary point. The Hessian of \(D\) is:

\[
\mathcal{H} D = \begin{pmatrix} 6 & 0 \\ 0 & 6 \end{pmatrix}
\]

This matrix is positive definite (\(|\mathcal{H}D| = 36 > 0\)), indicating a minimum point at \(\left(\frac{3}{5}, \frac{3}{5}\right)\).

### Diagram Illustration

The optimal logistic center placement: 3 miles east and 1.67 miles north, towards the optimal location shown in the diagram.

## Function Definition and Stationary Points

### Function \(h(x, y)\)

Defined as:

\[
h(x, y) = \left(\frac{3x^2}{2} - 9x + y^2 - 6y\right) + 2e^y + \frac{20}{3}y - 2e^y
\]

Simplified to:

\[
\frac{1}{2}y^3 + \frac{1}{2}x^2 + y^2 - 9x + \frac{2}{3}y
\]

#### Gradient \( \nabla h(x, y)\)

\[
\nabla h(x, y) = \left(x - 9, \frac{3}{2}y^2 + 2y + \frac{2}{3}\right)
\]

#### Stationary Points of \(f(x, y)\)

Defined as:

\[
\nabla f(x, y) = (1, 2e^y + \frac{20}{3})
\]

No stationary points found for \(f(x, y)\) since gradient is never \((0, 0)\).

---
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts

### Stationary Points

- The stationary points of a function are points at which the gradient is zero, i.e., the partial derivatives with respect to each variable are zero.

### Hessian Matrix

- The Hessian matrix is a square matrix of second-order mixed partial derivatives of a scalar-valued function. It is used to assess the local curvature of a function.

## Function Analysis

### Function \( g(x, y) \)

- **Gradient**: \(\nabla g(x, y) = (x - 9, \frac{3}{2}y^2 + 2y - 6)\)

- **Stationary Points**:
  - \( (x - 9, \frac{3}{2}y^2 + 2y - 6) = (0, 0) \)
  - \( x = 9 \) and \( y = \frac{-2 \pm \sqrt{40}}{3} \)
  - Stationary points: \( p = (9, \frac{-2 + \sqrt{40}}{3}) \) and \( q = (9, \frac{-2 - \sqrt{40}}{3}) \)

- **Hessian Matrix**: \(\mathcal{H}g(x, y) = \begin{pmatrix} 1 & 0 \\ 0 & 3y + 2 \end{pmatrix}\)

- **Classification**:
  - At \( p \): \(\mathcal{H}g(p) = \begin{pmatrix} 1 & 0 \\ 0 & \sqrt{40} \end{pmatrix}\), positive definite, \( p \) is a minimum.
  - At \( q \): \(\mathcal{H}g(q) = \begin{pmatrix} 1 & 0 \\ 0 & -\sqrt{40} \end{pmatrix}\), indefinite, \( q \) is a saddle point.

### Function \( h(x, y) \)

- **Gradient**: \(\nabla h(x, y) = (x - 9, \frac{3}{2}y^2 + 2y + \frac{2}{3})\)

- **Stationary Point**:
  - \( (x - 9, \frac{3}{2}y^2 + 2y + \frac{2}{3}) = (0, 0) \)
  - \( x = 9 \) and \( y = -\frac{2}{3} \)
  - Stationary point: \( r = (9, -\frac{2}{3}) \)

- **Hessian Matrix**: \(\mathcal{H}h(x, y) = \begin{pmatrix} 1 & 0 \\ 0 & 3y + 2 \end{pmatrix}\)

- **Classification**:
  - At \( r \): \(\mathcal{H}h(r) = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}\)
  - Determinant \( |\mathcal{H}h(r)| = 0 \), test inconclusive, \( r \) deemed a saddle point through level curve analysis.

### Function \( f(x, y) \)

- **Gradient**: \(\nabla f(x, y) = (xy - 2y, \frac{1}{2}x^2 - 2x)\)
  - Conditions: \((x - 2)y = 0\) and \(x(\frac{1}{2}x - 2) = 0\)
  - \( x = 2 \) or \( y = 0 \), and \( x = 0 \) or \( x = 4 \)

- **Stationary Points**: \( p = (0, 0) \) and \( q = (4, 0) \)

### Function \( h(x, y) \)

- **Definition**: \( h(x, y) = \frac{1}{2}x^2y - 4xy + e^y + y^3 - \frac{11}{2}y \)

- **Gradient**: \(\nabla h(x, y) = (xy - 4y, \frac{1}{2}x^2 - 4x + e^y + 3y^2 - \frac{11}{2})\)

- **Stationary Points**:
  - When \( x = 4 \), solve \( e^y + 3y^2 - \frac{27}{2} = 0 \)
  - Solutions: \( y \approx -2.11179 \) and \( y \approx 1.65828 \)
  - Stationary points: \( s = (4, -2.11179) \) and \( t = (4, 1.65828) \)
```

---

```markdown
# Calculus and Algebra

## Stationary Points

When solving for stationary points of a function where the gradient is zero, consider the points for `y` and `x` where each component of the gradient equals zero. 

### Example
1. Given:
   - \( y = 0 \)
   - Second component of \( \nabla h(x, y) \) is zero.
2. Equation formation:
   \[
   \frac{1}{2}x^2 - 4x + 1 - \frac{11}{2} = 0 \implies \frac{1}{2}x^2 - 4x - \frac{9}{2} = 0
   \]
3. Solving the quadratic:
   \[
   x = \frac{4 \pm \sqrt{16 + 9}}{2 \cdot \frac{1}{2}} \implies x = 9 \text{ or } x = -1
   \]
4. Stationary points found:
   - \( u = (9, 0) \)
   - \( v = (-1, 0) \)

## Hessian Matrices

The Hessian matrix is utilized to determine the nature of stationary points:

### Definitions
- **Indefinite Matrix**: Determinant is negative, indicating a saddle point.
- **Negative Definite**: Top-left element is negative, determinant is positive, indicating a local maximum.
- **Positive Definite**: Top-left element and determinant are positive, indicating a local minimum.

### Example Analysis
1. Function \( f(x, y) \):
   - Hessian at \( p \): \[
   \mathcal{H}_f(p) = \begin{bmatrix} 0 & -2 \\ -2 & 0 \end{bmatrix}
   \]
   - Hessian at \( q \): \[
   \mathcal{H}_f(q) = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}
   \]
   - Both are saddle points as their determinants are negative.

2. Function \( g(x, y) \):
   - Hessian at \( r \): \[
   \mathcal{H}_g(r) = \begin{bmatrix} 0 & -2 \\ -2 & 1 \end{bmatrix}
   \]
   - \( | \mathcal{H}_g(r) | = -4 < 0 \), indicating a saddle point.

3. Function \( h(x, y) \):
   - Hessian at \( s \): \[
   \mathcal{H}_h(s) \approx \begin{bmatrix} -2.11179 & 0 \\ 0 & -12.5497 \end{bmatrix}
   \]
     - Negative definite, \( | \mathcal{H}_h(r) | \approx 26.5024 > 0 \), indicates a maximum.
   - Hessian at \( t \): \[
   \mathcal{H}_h(t) \approx \begin{bmatrix} 1.65828 & 0 \\ 0 & 15.2 \end{bmatrix}
   \]
     - Positive definite, indicates a minimum.
   - Hessian at \( u \): \[
   \mathcal{H}_h(u) = \begin{bmatrix} 0 & 5 \\ 5 & 1 \end{bmatrix}
   \]
   - Hessian at \( v \): \[
   \mathcal{H}_h(v) = \begin{bmatrix} 0 & -5 \\ -5 & 1 \end{bmatrix}
   \]
   - Both \( u \) and \( v \) are saddle points as their determinants (\(-25\)) are negative.
```
