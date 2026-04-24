# Unit 4. Applied Problems 03 with solutions

```markdown
# Introduction to Multivariable Calculus

## Unit 4: Applied Problems 03 with Solutions

### Partial Elasticities

#### Motivation: Problems with Units

The **partial derivative** of a function indicates how much the function might increase or decrease when a specific variable increases by one unit. However, this measure is sensitive to the units of measurement. For instance:

- If profit is calculated in EUR as `profit(x) = 3x`, where `x` is the number of units, then the derivative `profit'(2) = 3 EUR` indicates that the profit will roughly increase by 3 EUR when production increases from 2 to 3 units.
- If `x` is in Thousand units, the function becomes `profit2(x) = 3000x`, making `profit2'(0.002) = 3000 EUR`, meaning the profit will increase by 3000 EUR when production goes from 2 to 1002 units.

The interpretation of derivatives is valid only within a small interval around `x`.

#### The Solution: Take Relative Measures

For a function `f(x1, …, xn)`, the **partial elasticity** of variable `xi` on `f`, at a point `P = (p1, …, pn) ∈ ℝn`, is defined as:

\[ E_{xi}f(P) = \left| \frac{f'_{xi}(P) \cdot pi}{f(P)} \right| \]

This can be interpreted as the instantaneous rate of change of `f` due to `xi` relative to the current rate of change of `f`. Partial elasticities represent "the percentage change in `f` for a 1% increase in `xi`". They indicate the magnitude, not the direction, of change—the sign of the first derivative shows the direction of the change.

### Exercises

1. **Calculate Elasticities**
   - Calculate \(E_{x}profit(2)\) and \(E_{x}profit2(0.002)\) based on the profit functions from the Motivation section.

2. **Partial Elasticities Calculation**
   - For the function \(f(x, y) = x^2 - 3xy\) at \(P = (2, 1)\), calculate the two partial elasticities for changes in `x` and `y`, respectively. Interpret these results considering the signs of the partial derivatives.
```

---

## Cobb-Douglas Functions

Using data from 1960 to 2015, a study found that the output of the South African financial services sector can be modeled by:

\[ f(K, L) = K^{5/4}L^{11/4} \]

- **Terms**:
  - **Capital \(K\)**: Measured in trillion South African rand (ZAR).
  - **Labor \(L\)**: Measured in hundred million annual work hours.
  - **Output \(f(K, L)\)**: Measured in million ZAR.

- **Current Values**:
  - Total capital \(K \approx 14\) trillion ZAR
  - Total labor \(L \approx 5.5\) billion annual work hours

### Tasks:

a) **Calculate the Marginal Output of Capital and Labor**:
   - Find and interpret \(\frac{\partial f}{\partial K}\) and \(\frac{\partial f}{\partial L}\) for the current values of \(K\) and \(L\).

b) **Calculate the Marginal Elasticity Output of Capital and Labor**:
   - Find and interpret the elasticity of capital \(E_K f(K, L)\) and labor \(E_L f(K, L)\) for the current values of \(K\) and \(L\).

### Partial Elasticities

Calculate the partial elasticities for the general Cobb-Douglas production function \(F(K, L) = AK^\alpha L^\beta\):
- \(E_K F(K, L)\)
- \(E_L F(K, L)\)

## Homogeneous Functions

A function \(f: \mathbb{R}^n \to \mathbb{R}\) is homogeneous of order \(k \in \mathbb{R}\) if:

\[ f(cX) = c^k f(X), \quad \forall c \in \mathbb{R}, \forall X \in D(f) \]

## Euler’s Theorem

Euler stated that for homogeneous functions \(f: \mathbb{R}^n \to \mathbb{R}\) of order \(k\):

\[ kf(X) = \sum_{i=1}^n x_i \frac{\partial f}{\partial x_i} \]

This is known as "Euler’s theorem."

### Tasks:

5. **Prove Homogeneity of a Function**:
   - Show that \(f(x, y, z, t) = xy + yz + t \sqrt{xyz^3}\) is a homogeneous function and determine its order.

6. **Prove Homogeneity of Cobb-Douglas Functions**:
   - Prove that \(F(K, L) = AK^\alpha L^\beta\) is homogeneous of order \(\alpha + \beta\).

7. **Prove an Equality without Euler’s Theorem**:
   - Show for Cobb-Douglas functions \(F(K, L) = AK^\alpha L^\beta\):

\[
(\alpha + \beta)F(K, L) = K \frac{\partial F(K, L)}{\partial K} + L \frac{\partial F(K, L)}{\partial L}
\]

---

```markdown
# Calculus and Algebra

## Core Concepts and Definitions

1. **Profit Function Growth**
   - The percentage increase on profit function for a 1% increase in `x` is interpreted as being independent of the units chosen.

2. **Gradient and Elasticities of Functions**
   - At point \( P = (2,1) \), if \( f(P) = -2 \), and the gradient \( \nabla f(x, y) = (2x - 3y , -3x) \), then \( \nabla f(P) = (1, -6) \).
   - Elasticity with respect to \( x \): 
     \[
     E_xf(P)= \left| \frac{1 \cdot 2}{-2} \right| = 1
     \]
   - Elasticity with respect to \( y \): 
     \[
     E_yf(P) = \left| \frac{-6 \cdot 1}{-2} \right| = 3
     \]
   - Each 1% increment in \( x \) results in a 1% increase in \( f \), and each 1% increment in \( y \) results in a roughly 3% decrease in \( f \).

3. **Derivative and Elasticity in Financial Sector**
   - Derivative with respect to Capital (\( K \)):
     \[
     F_K'(K, L) = \frac{5}{4} K^{\frac{1}{4}} L^{\frac{11}{4}}
     \]
     Example: \( F_K'(14, 55) \approx 147,720.0405 \text{ million ZAR}^{-1} \).
   - Derivative with respect to Labor (\( L \)):
     \[
     F_L'(K, L) = \frac{11}{4} K^{\frac{5}{4}} L^{\frac{7}{4}}
     \]
     Example: \( F_L'(14, 55) \approx 82,723.22268 \text{ ZAR per hundred annual working hours} \).
   - Elasticity with respect to \( K \) and \( L \):
     \[
     E_KF(14, 55) = \left| \frac{147,740.0405 \cdot 14}{1,654,464.454} \right| = 1.25
     \]
     \[
     E_LF(14, 55) = \left| \frac{82,723.22268 \cdot 55}{1,654,464.454} \right| = 2.75
     \]

4. **Cobb-Douglas Function Elasticities**
   - Gradient: \( \nabla F(K, L) = (\alpha A K^{\alpha-1} L^\beta , \beta A K^\alpha L^{\beta-1}) \).
   - Elasticities: 
     \[
     E_KF(K, L) = \alpha, \quad E_LF(K, L) = \beta
     \]

5. **Homogeneity of Functions**
   - A function is homogeneous of order 2 if:
     \[
     f(kx, ky, kz, kt) = k^2f(x, y, z, t)
     \]

6. **Cobb-Douglas Homogeneity**
   - \( F(tK, tL) = t^{\alpha+\beta}F(K, L) \) hence, \( F(K, L) \) is homogeneous of order \( \alpha + \beta \).

7. **Euler's Theorem on Homogeneous Functions**
   - Verification for Cobb-Douglas function:
     \[
     K\frac{\partial F(K,L)}{\partial K} + L\frac{\partial F(K,L)}{\partial L} = (\alpha + \beta)F(K, L)
     \]
```
