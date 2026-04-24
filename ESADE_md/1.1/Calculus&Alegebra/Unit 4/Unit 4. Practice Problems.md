# Unit 4. Practice Problems

```markdown
# Calculus and Algebra

## UNIT 4. INTRODUCTION TO MULTIVARIABLE CALCULUS

### Practice Problems with Solutions

#### Problem Questions: Functions on ℝ

1. **Function Definition:**
   \( f:\mathbb{R}\rightarrow\mathbb{R} \) where:
   \[
   f(x) = 
   \begin{cases} 
   -x^2+1 & \text{if } x<0 \\
   \lfloor x \rfloor - 3 & \text{if } 0 \leq x \leq 3 \\
   e^{-x} & \text{if } x > 3 
   \end{cases}
   \]

   **Tasks:**
   - a) Sketch the graph of \( f(x) \) for \( -2 \leq x \leq 4 \).
   - b) Determine the domain and range of \( f(x) \).
   - c) Solve the inequality \( f(x) < -3 \).
   - d) Identify where \( f(x) \) is continuous.

2. **Function Definition:**
   \( g:\mathbb{R}\rightarrow\mathbb{R} \) where:
   \[
   g(x) = 
   \begin{cases} 
   e^{-2|x|} & \text{if } x \neq 0 \\
   0 & \text{if } x = 0 
   \end{cases}
   \]

   **Tasks:**
   - a) Determine the domain, range, and continuity of \( g(x) \).
   - b) Sketch the graph of \( g(x) \) for \( -3 \leq x \leq 3 \).
   - c) Check for horizontal or vertical asymptotes of \( g(x) \).

3. **Given Functions:**
   - \( f(x) = e^{|x|} \)
   - \( g(x) = \frac{1}{x-3} \)

   **Tasks:**
   - a) Calculate the composition functions:
     \[
     h(x) = (f \circ g)(x)
     \]
     \[
     m(x) = (g \circ f)(x)
     \]
   - b) (*) Sketch the graphs of \( h(x) \) and \( m(x) \) on the same axes for \( -5 \leq x \leq 5 \).
   - c) Determine the domain and range of \( h(x) \) and \( m(x) \).

4. **Business Application:**
   - **Price and Cost Functions:**
     - \( U(q) = 107 - 2q \)
     - \( C(q) = 200 + 3q \)

   **Tasks:**
   - a) Determine the Income function \( I(q) \) and the Profit function \( \Pi(q) \). Plot them for \( q < 60 \).
   - b) Calculate the production level at which the firm breaks even.

5. **Distance and Gasoline Usage:**
   - **Definitions:**
     - \( D(t) \): Distance in kilometers traveled by a car in \( t \) hours.
     - \( G(k) \): Liters of gasoline used by the car to travel \( k \) kilometers.

   **Task:**
   - Interpret the functions:
     \[
     b(t) = (G \circ D)(t)
     \]
     \[
     b'(t)
     \]
```

---

```markdown
### Calculus and Algebra Study Notes

#### Function Analysis and Limits

**Graph Analysis of Function \( f(x) \):**

The graph shows the function \( f(x) \) with possible vertical and horizontal asymptotes (dashed lines). 

- **Domain \( D(f) \):** \( \mathbb{R} \) (all real numbers).

**Key Questions:**

**a) Calculate the following limits, if they exist:**

(i) \( \lim_{x \to 0} f(x) \)

- Analyze the behavior of \( f(x) \) as \( x \) approaches 0.

(ii) \( \lim_{x \to 3^-} f(x) \)

- Determine the left-hand limit as \( x \) approaches 3 from the left.

(iii) \( \lim_{x \to \infty} f(x) \)

- Evaluate the behavior of \( f(x) \) as \( x \) approaches infinity.

(iv) \( \lim_{x \to 0} (f(x) + 3) \)

- Sum the function value and 3 as \( x \) approaches 0.

**b) Points of Discontinuity of \( f(x) \):**

- Identify where \( f(x) \) is not continuous.

**c) Increasing and Decreasing Intervals of \( f(x) \):**

- Determine where \( f(x) \) is increasing or decreasing by analyzing the slope of the graph.

#### Statements Evaluation for Function \( f(x) \)

![Graph of \( f(x) \)](image-url-placeholder)

**7. Justify the following statements for \( f(x) \):**

**a) The domain of the graphed function is the same as its range.**

- Evaluate the correspondence between the domain and range.

**b) \( \lim_{x \to -2} f(x) = -2 \).**

- Analyze the limit of \( f(x) \) as \( x \) approaches -2.

**c) \( f(x) \) is continuous at \( x = 1 \).**

- Check for continuity by evaluating the limit and the function value at \( x = 1 \).

**d) \( f'(-2) = 1 \).**

- Determine the derivative of \( f(x) \) at \( x = -2 \) and verify the given value.
```

---

```markdown
### Calculus and Algebra Study Notes

#### Problem 8

**Function Definition:**  
The demand \( f(x) \) for a cake is a function of the amount of cherries \( x \), measured in grams, used in the cake:

\[ 
f(x) = 
\begin{cases} 
0 & \text{if } 0 \leq x < 20 \\
5x & \text{if } 20 \leq x < 50 \\
x(10 - 0.1x) & \text{if } 50 \leq x \leq 100 
\end{cases} 
\]

**Graph of \( f(x) \):**  
The graph shows distinct sections for each interval of \( x \):

- A flat section at zero for \( 0 \leq x < 20 \)
- A linear increasing section for \( 20 \leq x < 50 \)
- A curved downward section for \( 50 \leq x \leq 100 \)

**Questions and Solutions:**

a) **How much is \( \lim_{x \to 20} f(x) \)?**  
   - The limit as \( x \) approaches 20 is from the right, within the second piece of the function: \( f(x) = 5x \), therefore, \( \lim_{x \to 20} f(x) = 100 \).

b) **Is \( f(x) \) continuous at \( x = 20 \)?**  
   - Since \( f(20) = 100 \) (from \( f(x) = 5x \) when \( x = 20 \)) and \( \lim_{x \to 20^-} f(x) = 0 \), the function is not continuous at \( x = 20 \) as the left-hand limit does not equal the function value at 20.

c) **Is \( f(x) \) differentiable at \( x = 50 \)?**  
   - The function is differentiable at \( x = 50 \) since the sections are smoothly connected at this point with the slope defined by the piecewise functions.

d) **Business Context Interpretation for \( f'(70) = -4 \):**  
   - The rate of change of demand with respect to cherries at \( x = 70 \) is \(-4\), indicating that for each additional gram of cherries, the demand decreases by 4 units.

#### Problem 9

**Function Definition:**  
\[ 
f(x) = 
\begin{cases} 
2 - e^{-x+1} & \text{if } x < -1 \\
2 - \sqrt{2 - x^2} & \text{if } -1 \leq x < 0 \\
1 - \sqrt{1 - x^2} & \text{if } 0 \leq x < 1 \\
x & \text{if } x \geq 1 
\end{cases} 
\]

**Graph and Derivative:**  
The graph includes both \( f(x) \) and its derivative \( f'(x) \).

**Calculations Required:**

a) Calculate the following limits:

- \( \lim_{x \to -\infty} f(x) \)
- \( \lim_{x \to \infty} f(x+10) \)
- \( \lim_{x \to \infty} f(x^2 - 1000) \)
- \( \lim_{x \to \infty} \frac{f(x+10)}{f(x^2 - 1000)} \)

**Notes for Calculations:**

- **Evaluating Limits:** Understand the behavior of the function as \( x \) approaches critical points or infinity.
- **Apply Limits to Piecewise Functions:** Consider sections of the piecewise function applicable to the limit values.
- **Analyze Function for Asymptotic Behavior:** Look at dominant terms as \( x \rightarrow \infty \) or \( x \rightarrow -\infty \).

Use these guidelines to evaluate and interpret the limits for further mathematical understanding and applications.
```

---

```markdown

# Calculus and Algebra Study Notes

## Key Problems and Concepts

### Problem 9

- **Derivatives at Specific Points**  
  - Calculate \( f'(-1) \) and \( f'(0) \).

- **Limits**  
  - Evaluate \( \lim_{x \to \pi} \frac{f(x-\pi)}{f\left(\frac{x}{\pi}\right)} \).  
    - **Hint**: You can use other variables such as \( y = x - \pi \) and/or \( z = \frac{x}{\pi} \).

  - Evaluate \( \lim_{x \to \infty} \left( f\left(\frac{1}{x}\right) \right)^2 f\left( \frac{1}{x^2} \right) \).
    - **Note**: You may need to apply L'Hôpital's theorem multiple times.

### Problem 10

- **Taylor Polynomial**  
  - Given the function \( f(x) = xe^x \):
    - Find the 3rd-degree Taylor polynomial of \( f(x) \) at \( x = -1 \).

- **Concavity**  
  - Use the polynomial to determine if \( f(x) \) is concave downwards or upwards at \( x = -1 \) and sketch the graph of \( f(x) \) near \( x = -1 \).

### Problem 11

- **Taylor Polynomial and Derivatives**  
  - Find derivatives (\(g\) at \(x = -3\) from the first to the fifth order) using the 5th-degree Taylor polynomial:  
    \( P(x) = 2 - 2(x+3)^5 \).
  
- **Monotonicity and Concavity**  
  - Analyze the behavior at \( x = -3 \).

### Problem 12

- **Piecewise Function**  
  - For \( f(x) = \begin{cases} 
    -\frac{3}{x^2} + \frac{6}{x} & \text{if } x < -2 \\ 
    2x^3 - 3x + 5 & \text{if } -2 \leq x \leq 5 \\ 
    \sqrt[3]{x} + e^{-x} & \text{if } x > 5 
    \end{cases} \)

- **Taylor Approximation**
  - Calculate the third-order Taylor approximation of \( f(x) \) around \( x = 4 \) and \( x = 6 \).
  - Sketch \( f(x) \) around \( x = 6 \).

### Problem 13

- **Tangent Line and Taylor Polynomial**  
  - Given \( f(x) = x \ln x \) for \( x > 0 \):
    - Calculate the tangent line to \( f(x) \) at \( x=1 \).
    - Sketch the graph of \( f(x) \) and its tangent line near \( x=1 \).

- **Taylor Polynomial**  
  - Calculate the 3rd-degree Taylor polynomial of \( f(x) \) at \( x=1 \).

### Problem 14

- **Taylor and Tangent Analysis**  
  - Find the 3rd-degree Taylor polynomial of \( f(x) = 2e^x - x^2 \) at \( x=0 \).
  - Write the tangent line to the function at this point.
  - Explore the connection between the tangent line and the Taylor polynomial.

### Problem 15

- **Taylor Polynomial Evaluation**  
  - The 4th-degree Taylor polynomial at \( a=2 \) is \( P_4(x) = -3(x-2) - (x-2)^4 \).
  - Find \( f(2), f'(2), f''(2), f'''(2), f^{(iv)}(2) \).
  - Sketch the graph of \( f(x) \) near \( x=2 \).
```

---

```markdown
## Calculus and Algebra

### Taylor Approximations

#### Taylor Series for \( f(x) = e^x \)

**Problem 16**

1. **Taylor Approximation of \( f(x) = e^x \) at \( x = 0 \):**

   - \( P_n(x) \) is the \( n \)-th order Taylor approximation of \( f(x) \).

   **(a)** Calculate \( P_3(x) \) and \( P_3(-x^2) \).

   **(b)** Find the sixth-order Taylor approximation of \( g(x) = e^{-x^2} \) at \( x = 0 \).

   **Note:** For the \( n \)-th degree Taylor approximation of \( f(g(x)) \) at \( x = 0 \), where \( g(x) \) is a polynomial with \( g(0)=0 \), use \( P_n(g(x)) \).

   **(c)** Calculate the 15th-degree Taylor polynomial of \( f(x) = \sin(x^5 + x^2) \) at \( x = 0 \) using the property given.

### Functions on \( \mathbb{R}^n \)

#### Domain and Range

**Problem 17**

- Determine the domain and range of \( f(x,y) = (y-1)^2 + 5 \).

**Problem 18**

- Given functions \( g(x) = \ln(x) \), \( h(x) = \sqrt{x} \), and \( q(x) = \frac{1}{x} \), find the domain and range for the following:

  **(a)** \( f(x,y) = g(h(x+y) + 2) \)

  **(b)** \( f(x,y) = \frac{h(g(x))}{h(-y)} \)

  **(c)** \( f(x,y) = h(g(xy)) \)

  **(d)** \( f(x,y) = g(1-q(x^2)h(y)) \)

  **(e)** \( f(x,y) = h(g(-x)q(y)) \)

  **(f)** \( f(x,y) = g(h(q(x))) + q(g(h(y))) \)

  **(g)** \( f(x,y) = g(1-x^2-y^2) \)

### Level Curves

**Problem 19**

- Given \( f(x,y) = (x + y)(x - y) \):

  **(a)** Prove that the level curves of level \( a \) of \( f \) are hyperbolas.

  **(b)** Plot the graph of the level curve of level 0 of \( f \).
```

---

```markdown
### Calculus and Algebra

#### Level Curves and Function Values

**Problem 20:** The plot represents level curves of the function \( z = g(x, y) \), for levels between \( z = -20 \) and \( z = 20 \), with an increase of 4 units between levels. 

##### Tasks:
a) **Determine the values of \( g(1,2) \), \( g(-2,0) \), and \( g(-2,4) \).**

- **Insight:** Use the contour lines on the plot to determine these values at the given coordinates.

b) **Solve the equation \( g(x,z) = -16 \).**

- **Solution:** Locate the contour line labeled \( z = -16 \) on the plot and find corresponding \( x \) values.

c) **Solve the equation \( g(1,y) = 20 \).**

- **Solution:** Find the \( y \) value corresponding to \( x = 1 \) on the contour \( z = 20 \).

d) **Determine the minimum value of \( g(x,y) \) when \( x = 3 \); what are the corresponding values of \( y \)?**

- **Method:** Trace the \( x = 3 \) line vertically and find the point at which it intersects the lowest contour.

#### Conic Sections

**Problem 21:** Let \( y^2 + ax - 2 = 0 \) be the equation of a conic curve.

##### Tasks:
a) **Main features of the conic curve if \( a < 0 \)? Sketch its graph for \( a = -2 \).**

- **Concept:** Analyze the relationship between \( y^2 \) and \( x \) for \( a < 0 \). Typically, this signifies a hyperbola.

b) **Main features of the conic curve if \( a = 0 \)? Sketch its graph.**

- **Concept:** When \( a = 0 \), the equation reduces to \( y^2 = 2 \), representing two parallel lines at \( y = \sqrt{2} \) and \( y = -\sqrt{2} \).

c) **Main features of the conic curve if \( a > 0 \)? Sketch its graph for \( a = 1 \).**

- **Concept:** For \( a > 0 \), the equation represents an ellipse. Sketch based on the relationship and values of \( y^2 \) and \( ax \).

---
- **Definitions:**
  - **Level Curves (Contour Lines):** Lines on a graph that represent points of equal value for a given function.
  - **Conic Sections:** Curves obtained by intersecting a cone with a plane, includes ellipses, hyperbolas, and parabolas.
```

---

```markdown
## Study Notes: Calculus and Algebra

### Problem 22: Surface and Level Curves

Given the surface \( z = f(x, y) = ax^2 + y^2 \).

#### a) Shape of Level Curves
- **When \( a > 0 \)**: The level curves of \( z = ax^2 + y^2 \) are ellipses. This is derived from the general equation for an ellipse \( \frac{x^2}{c} + \frac{y^2}{d} = 1 \), where \( c \) and \( d \) are constants. Here, the coefficients of \( x^2 \) and \( y^2 \) are positive, indicating an elliptical shape.

#### b) Map of Level Curves for \( a = 2 \)
- **Parameters**: \( a = 2 \), \( -5 \leq x \leq 5 \), and \( -5 \leq y \leq 5 \).
- Represent the map of level curves for this specific case.

#### c) Level Curves for \( a = 0 \)
- **Parameters**: \( -10 \leq x \leq 10 \).
- When \( a = 0 \), the level curves reduce to lines (since \( z = y^2 \)).

### Conic Classification Method

The classification of a conic section \( Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 \) is based on the discriminant:
- **Ellipses**: If \( B^2 - 4AC < 0 \), it is an ellipse.
- **Circle**: Special case of an ellipse with \( A = C \) and \( B = 0 \).
- **Parabola**: If \( B^2 - 4AC = 0 \), it is a parabola.
- **Hyperbola**: If \( B^2 - 4AC > 0 \), it is a hyperbola.
- **Degenerate Conic**: If the conic is a point or a line.

### Problem 24: Cobb-Douglas Function

Cobb-Douglas function models production using:
- **Function**: \( F(K, L) = AK^\alpha L^\beta \), where \( A > 0 \), \( 0 < \alpha < 1 \), and \( 0 < \beta < 1 \).

#### a) Isoquants Plot
- **Given**: \( A = 2 \), \( \alpha = 0.5 \).
- **Range**: \( 0 \leq K \leq 10 \), \( 0 \leq L \leq 10 \).
- Plot the map of isoquants, which are curves representing combinations of \( K \) and \( L \) that yield the same level of output.

#### b) Marginal Production
- **Marginal Product**:
  - **Capital (K)**: The rate of change of output with respect to an increment in capital.
  - **Labor (L)**: The rate of change of output with respect to an increment in labor.
- For specific case: \( A = 2 \), \( \alpha = 0.5 \).

The marginal products can be calculated using partial derivatives of \( F \).
```

---

```markdown
### Calculus and Algebra Study Notes

#### Problem 25: Profit Function of a Company

A company's profit function is given by:
\[ \pi(x, y) = 200x^{0.6}y^{0.4} - 100x - 80y \]
- **\(x\)**: Capital invested (Thousand EUR)
- **\(y\)**: Labor invested (Thousand hours)

**a) Partial Derivatives:**
- Calculate \(\frac{\partial \pi}{\partial x}\) and \(\frac{\partial \pi}{\partial y}\).

**b) Economic Interpretation:**
- Explain what each partial derivative implies economically.

**c) Tangent Plane:**
- Find the tangent plane at the point \((x_0, y_0) = (10, 25)\).

---

#### Problem 26: Functions and Gradients

Functions:
\[ f(x, y) = \sqrt{x-y} \]
\[ g(x, y) = \ln(x^2 + y^2 - 1) \]

**a) Gradient Vectors:**
- Compute \(\nabla f\) and \(\nabla g\) at point \((2,1)\).

**b) Contour Plot:**
- Sketch contour plots for \(f\) and \(g\) and include the gradient vector.
- Range for \(x\): \(-6 \leq x \leq 6\)
- Range for \(y\): \(-4 \leq x \leq 4\).

**c) Tangent Plane:**
- Determine the tangent plane to \(f(x, y)\) at \((2,1)\).

---

#### Problem 27: Stationary Points

Function:
\[ f(x, y, z) = e^{z^2+x^2+y^2} \]
- Find the stationary points of \(f\).

---

#### Problem 28: Level Curves and Tangent Plane

Function:
\[ f(x, y) = 2x - y^2 \]
Point \(Q\): \((0,1)\)

**a) Level Curves:**
- Represent level curves for \(-5 \leq x \leq 5\).

**b) Gradient Vector at \(Q\):**
- Calculate \(\nabla f\).

**c) Tangent Plane at \(Q\):**
- Find the equation of the tangent plane.

**d) Equation of Level Curve:**
- Write it for the curve containing \(Q\).

**e) Tangent Line:**
- Calculate the tangent line at \(Q\).

**f) Graphical Interpretation:**
- Combine gradient, level curve, and tangent line on one graph for \(-5 \leq x \leq 5\).

---

#### Problem 29: Surface and Gradient Vectors

Given \( z = f(x, y) = ax^2 + y^2 \), with points \(P = (1,1)\) and \(Q = (2,1)\):

**a) For \(a=0\):**
- Calculate \(\nabla f\) at \(P\) and sketch.

**b) For \(a=2\):**
- Plot level curves, \(-2 \leq x \leq 2\).

**c) For \(a=2\):**
- Calculate \(\nabla f\) at \(P\) and sketch with level curve.

**d) Determine \(a\):**
- Find \(a\) such that the tangent plane at \(Q\) is \(z = 2x + 2y - 3\).

---

#### Problem 30: Surface Equation and Gradients

Given \( z = f(x, y) \) and point \(P = (1,0)\):

Condition: \(\frac{\partial f}{\partial x} = 3e\).

**a) Gradient Vector:**
- Find \(\nabla f\) at \(P\).

**b) Level Curve Plot:**
- Plot for \(-10 \leq x \leq 10\) and \(-10 \leq y \leq 10\).

**c) Gradient Plot:**
- Sketch the gradient from (a) on the level curve plot.
```

---

```markdown
# Calculus and Algebra 

## Utility Functions and Gradients

### Problem 31
The utility level of a consumer is described by the function \( f(x,y)=x^2+4y \), with \( x \) and \( y \) as the quantities of two particular goods.

- **(a)** Calculate \(\nabla f(x,y)\) at point \( (1, \frac{1}{2}) \) and find a direction vector to the level curve of \( f(x,y) \) at \( (1, \frac{1}{2}) \).
- **(b)** Prove that the two vectors found in (a) are orthogonal.
- **(c)** If consuming one unit of either good costs the same, determine the consumer's choice when they can increase consumption of only one good.

### Problem 32
Given a utility function \( u(x,y) = a e^{ax^2+y^2} \) where \( a \neq 0 \):

- **(a)** Compute the gradient vector of the utility function at point \( P = (1,1) \), in terms of \( a \).
- **(b)** Identify and classify the level curve \( u(x,y)=u(P) \) and determine the direction vector of this level curve, in terms of \( a \).
- **(c)** Calculate the Euclidean dot product of the vectors found, in terms of \( a \). Discuss the relationship between these two vectors.

## Stationary Points and Optimization

### Problem 33
Find the stationary points of the functions:

- **(a)** \( f(x,y) \) with \(\nabla f(x,y) = \left((x^2+2x+y)e^{x+y}, (x^2+y+1)e^{x+y}\right)\).
- **(b)** \( g(x,y,z) \) with \(\nabla g(x,y,z)=\left(3x^2-3, -y, -3z\right)\).

### Problem 34
Find the stationary points of the following functions:

- **(a)** \( f(x,y) = x^2 + y^2 - 4x - 6y + 12 \)
- **(b)** \( f(x,y) = xy + x^2 - 3y - 4 \)
- **(c)** \( f(x,y) = x^3 - 3xy + y^2 \)
- **(d)** \( f(x,y) = e^{x+y} + x^2 - y^2 \)

### Problem 35
Determine values for \( a \) and \( b \) such that \( (4,3) \) is a stationary point of the function \( f(x,y) = ax^2 + by^2 - 4x - 6y + 12 \).

## Directional Derivatives

### Problem 36
Compute the directional derivative of \( f(x,y,z) = x^2 + y^2 \) at \( P = (1,2,3) \) in the direction of \( V = (3,4,-1) \).

### Problem 37
For the function \( f(x,y) = x^2 - y^2 \), identify the directions at point \( P = (1,1) \) where the directional derivative is zero.

### Problem 38
For \( f(x,y) = e^{x-y} \), determine the direction at \( P = (0,0) \) where \( f \) increases most rapidly and find the rate of change in that direction.

### Problem 39
If \( f(x,y,z) = xe^{yz} \), find the directional derivative at \( P = (1,0,0) \) in the direction of \( U = (1,1,1) \).
```

---

```markdown
# Study Notes: Calculus and Algebra

## Concepts and Explanations

### Temperature and Rate of Change
- **Problem 40:** 
  - The temperature at a point \( P = (x, y, z) \) is given by:
    \[
    T(P) = 20 - 2x^2 - y^2 - 3z
    \]
  - At point \( R = (1, 1, 2) \), find the direction of most rapid decrease in temperature and the rate of change.

### Directional Derivative
- **Problem 41:** 
  - \( X, A \in \mathbb{R}^n \); define \( f(X) = e^{A \cdot X} \).
  - Show that \( D_{\vec{u}}f(X) = (\vec{A} \cdot \vec{u})e^{A \cdot X} \), where \( \vec{u} \) is a direction whose norm is 1.
  - Interpret the result in terms of \( A \) and \( \vec{u} \).

## Unconstrained Optimization

### Maxima and Minima
- **Problem 42:** 
  - Find maxima and minima of the function \( f(x) \) from problem 6.

### Optimization of Resources
- **Problem 43:** 
  - Based on \( f(x) \) from problem 8, calculate the optimal amount of cherries for a cake to maximize demand.

### Profit and Cost Analysis
- **Problem 44:** 
  - Let \( x \) be units sold; price \( p \) affects \( x \) by: \( x = 100 - p \).
  - Total cost \( C(x) = \frac{1}{3}x^3 - 7x^2 + 111x + 50 \).

  #### Problem 44 (a)
  - Find \( \pi(p) \) for profit when price is \( p \).
  - Define the function’s mathematical and contextual domain.

  #### Problem 44 (b)
  - Determining intervals where profit function \( \pi(p) \) increases or decreases.
  - Determine local maxima/minima.
  - Calculate the maximum profit.

### Piecewise Function Analysis
- **Problem 45:**
  - Given function for price per unit, \( f(q) \):
    \[
    f(q) = 
      \begin{cases} 
      10 + \frac{100}{q} & \text{if } 0 < q \leq 10 \\ 
      10 + \frac{200}{q} & \text{if } q > 10 
      \end{cases}
    \]
  - Graph provided for visualization.

  #### Problem 45 (a)
  - Calculate:
    \[
    \lim_{q \to 0^+} f(q) \quad \text{and} \quad \lim_{q \to 10^-} f(q)
    \]
  - Provide business context interpretation.

  #### Problem 45 (b)
  - Discuss continuity at \( q = 10 \) and differentiability at \( q = 10 \).

  #### Problem 45 (c)
  - Calculate \( f'(5) \) and interpret in business context.

  #### Problem 45 (d)
  - Classify \( q = 10 \) as an extreme point (minimum or maximum).

## Graphical Analysis

- **Graph Description:**
  - The graph shows the piecewise function \( f(q) \) with:
    - A sharp decrease as \( q \) approaches 10.
    - Smoother curve beyond \( q = 10 \).
  
- **Graph Interpretation:**
  - Visualizes how price changes with the number of units \( q \).
  - Critical examination of behavior at transition points and implications for pricing strategy.
```

---

```markdown

## Calculus and Algebra Notes

### Total Cost and Income Function

- **Cost Function**: Given by \( C(x) = 2x \) for \( x \) hundreds of units.
- **Income Function**: Defined piecewise as:
  \[
  I(x) = 
  \begin{cases} 
  6x, & \text{if } x \leq 1 \\
  x^2 + 5, & \text{if } 1 < x \leq 2 \\
  x + 7, & \text{if } x > 2 
  \end{cases}
  \]

### Profit Function Analysis

1. **Profit Function Determination**:
   - \( \text{Profit Function}, P(x) = I(x) - C(x) \)

2. **Determining and Graphing**:
   - Graph \( P(x) \) for its contextual domain when producing between 50 and 300 units.

3. **Continuity and Differentiability**:
   - Analyze \( P(x) \) for continuity and differentiability within its domain.

4. **Maximization of Profit**:
   - Determine the production level \( x \) that maximizes \( P(x) \).

### Multivariable Function Classification

- **Function**: \( f:\mathbb{R}^4 \rightarrow \mathbb{R} \)
- **Gradient and Hessian Assessment**:
  - If \( \nabla f(P) = \mathbf{0}_4 \)
  - Hessian \( H_f(P) = -\frac{1}{6}
  \begin{pmatrix}
  9 & 1 & 1 & 1 \\
  1 & 25 & 2 & -2 \\
  2 & 1 & 1 & -2 \\
  15 & -4 & 1 & 3 \\
  2 & -4 & 17 & 2
  \end{pmatrix}
  \)

### Stationary Points Analysis

- **Given Function**: \( f(x, y) = 3xe^y - x^3 - e^{3y} \)

1. **Find Stationary Point**:
   - Locate and classify the stationary point \( P \) of \( f \).

2. **Local vs Global Extremes**:
   - Use point \( Q = (-3, 0) \) and \( f(Q) \) to demonstrate \( P \) is a local, not global, extreme.

### Maximizing Product Profit

- **Revenue from Products**:
  - Units: \( Q_1, Q_2, Q_3 \)
  - Selling Prices: \( 8 \), \( 8 \), and \( 16 \) thousand euros respectively.

- **Total Cost Function**:
  - \( C(Q_1, Q_2, Q_3) = Q_1^2 + 2Q_1Q_2 + 3Q_2^2 + 2Q_1Q_3 + 5Q_3^2 + 7 \)

1. **Profit Maximization**:
   - Identify values for \( Q_1, Q_2, Q_3 \) maximizing profit.

2. **Maximum Profit**:
   - Calculate the maximum profit possible.

### Perfume Wholesaler Profit Model

- **Demand Functions**:
  - \( q_1 = 14 - \frac{1}{4}p_1 \)
  - \( q_2 = 24.5 - \frac{1}{2}p_2 \)

- **Cost Function**:
  - \( C(q_1, q_2) = q_1^2 + 5q_1q_2 + q_2^2 \)

1. **Profit Function**:
   - Derive the function in terms of \( q_1, q_2 \).

2. **Optimizing Profit**:
   - Determine values for \( q_1 \) and \( q_2 \) to maximize profit.

3. **Optimized Pricing**:
   - Calculate appropriate prices \( p_1, p_2 \).

4. **Maximize Profit**:
   - Define the maximum achievable profit.

### Machine Modeler Production

- **Domestic and International Units**:
  - Production for domestic companies, \( u_d \), and international companies, \( u_i \).

- Additional details needed to complete analysis.
```

---

```markdown
# Calculus and Algebra Notes

## Pricing Models for Companies

### Domestic and International Pricing

- **Domestic Price (𝑝𝑑):**
  \[
  𝑝𝑑 = 60 - \frac{𝑢𝑑}{5} + \frac{𝑢𝑖}{20}
  \]
  - **Variables:**
    - \(𝑢𝑑\): Units sold domestically
    - \(𝑢𝑖\): Units sold internationally

- **International Price (𝑝𝑖):**
  \[
  𝑝𝑖 = 50 - \frac{𝑢𝑖}{10} + \frac{𝑢𝑑}{20}
  \]
  - Goal: Maximize benefit by determining units supplied to each type.

## Business Example: Shoes4Fun Profit Maximization

- **Price per Pair:**
  - Downtown Store: \(𝑝𝑑 = 100 - 𝑓𝑑\)
  - Seashore Store: \(𝑝𝑠 = 80 - 𝑓𝑠\)

- **Daily Costs:**
  \[
  𝐶 = 6(𝑓𝑑 + 𝑓𝑠)
  \]
  
- **Objective:**
  - Determine \(𝑓𝑑\) and \(𝑓𝑠\) to maximize profit, assuming all flipflops are sold daily.

## Plane Construction: Capital and Labor Optimization

- **Cost Function:** 
  \[
  𝐶(𝐾, 𝐿) = 4𝐾 + 3𝐿 \text{ (in million euros)}
  \]

- **Production Function:**
  \[
  𝑄(𝐾,𝐿) = 6\sqrt{𝐾} \cdot \sqrt{𝐿} \text{ units}
  \]

- **Objective:**
  - Maximize profit based on sale price of 2 million euros per unit.

## Function Analysis and Optimization

### Stationary Point Analysis

- **Function Provided:**
  \[
  𝑓(𝑥,𝑦) = (𝑥 - 2)^2 + 𝑦^4
  \]

- **Tasks:**
  - (a) Show existence of one stationary point.
  - (b) Classify the stationary point using contour plots.

### Tangent Plane and Taylor Approximation

- **Function:**
  \[
  𝑓(𝑥,𝑦) = 3𝑥^2 - 3𝑒^𝑦
  \]

- **Tasks:**
  - (a) Find the Tangent plane at \(𝑃=\left(\frac{1}{\sqrt{2}},0\right)\)
  - (b) Determine second-order Taylor approximation.
  - (c) Plot \(𝑓\) using the approximation.
```

---

```markdown
# Functions on ℝ

## 1. Study of the Function \( f(x) \)

### Defining Pieces of \( f(x) \):
- **For \( x < 0 \):**
  - The graph is a concave downwards parabola with vertex at \( (x, y) = (0, 1) \).

- **For \( 0 \leq x < 1 \):**
  - \( f(x) = \lfloor x \rfloor - 3 = 0 - 3 = -3 \).
  - If \( 1 \leq x < 2 \), then \( f(x) = \lfloor x \rfloor - 3 = 1 - 3 = -2 \).
  - If \( 2 \leq x < 3 \), then \( f(x) = -1 \).

- **For \( x \geq 3 \):**
  - \( f(x) \) is a decreasing exponential function, approximating as \( e^{-3} \approx 0.04 \).

### Graph of \( f(x) \):
- **Displayed for values \( x \) between -2 and 4.** 
  - **Graph characteristics:**
    - Concave parabola for \( x < 0 \).
    - Constant steps for \( 0 \leq x < 3 \).
    - Decreasing exponential for \( x \geq 3 \).

### Properties of \( f(x) \):
- **Domain:**
  - \( Dom(f) = \mathbb{R} \).

- **Range:**
  - Results of \( f(x) \) are always less than 1.
  - \( Range(f) = (-\infty, 1) \).

- **Values of \( f(x) < -3 \):**
  - Occurs for \( x \in (-\infty, -2) \).

- **Continuity:**
  - \( f(x) \) is continuous everywhere except at \( x = 0, 1, 2, 3 \).
  - Set of \( x \) where \( f(x) \) is continuous is \( \mathbb{R} \setminus \{0, 1, 2, 3\} \).
```

---

```markdown
# Study of the Function \( g(x) \)

## Defining Pieces of \( g(x) \)

- **If \( x \neq 0 \):** The graph of \( g(x) \) is symmetric around \( x = 0 \) since \( g(x) = g(-x) \) due to the definition of the absolute value.
- **If \( x = 0 \):** \( g(x) \) is set to 0.

## Properties of \( g(x) \)

### a) Domain and Continuity

- **Domain (\(Dom(g)\)):** The domain is \(\mathbb{R}\) because the function involves a composition of absolute value and exponential functions, which are defined everywhere.
- **Range (\(Range(g)\)):** The range is \([0, 1]\) because all values of \(e^{-2|x|}\) are positive and less than 1, with \(g(0) = 0\).
- **Continuity:** 
  - The function \(e^{-2|x|}\) is continuous.
  - At \(x = 0\), \(\lim_{x \to 0} g(x) = \lim_{x \to 0} e^{-2|x|} = 1\).
  - \(g(0) = 0\), indicating a removable discontinuity at \(x = 0\).

### b) Graph Description

- **Graph Overview:** The graph is shown between \(x = -3\) and \(x = 3\).
- **Key Features:** 
  - Symmetrical about \(x = 0\).
  - Peaks at \(x = 0\) with \(g(x) = 0\).
  - Approaches horizontal asymptotes at \(y = 0\) as \(x \to \pm \infty\).

### c) Asymptotes

- **Vertical Asymptotes:** 
  - None, since there is no \(a\) where the limit of \(g(x)\) approaches infinity or negative infinity from either side.
- **Horizontal Asymptotes:** 
  - \(y = 0\) as \(x \to \pm \infty\), indicating \(\lim_{x \to \pm \infty} g(x) = 0\).

---

**Graph Image:** A bell-shaped curve with a symmetry at the origin, indicating the removable discontinuity and the horizontal asymptotes at \(y = 0\).

**Note:** This analysis provides insights into how \(g(x)\) behaves, its domain and range, continuity, as well as its asymptotic behavior.
```

---

```markdown
### Calculus and Algebra

#### 3.

**a)** Definitions of Functions

- \( h(x) = (f \circ g)(x) = f(g(x)) = e^{|x|} = e^{|\frac{1}{x-3}|} \)
- \( m(x) = (g \circ f)(x) = g(f(x)) = g(e^{|x|}) = \frac{1}{e^{|x|} - 3} \)

**b)** WolframAlpha Graph

A graph is provided to visualize \( h(x) \) (blue) and \( m(x) \) (orange). The graph can be accessed through a provided link.

**c)** Domain and Range of Functions

- **Domain of \( h(x) \) and \( m(x) \):**  
  - The division in \( h(x) \) imposes that the denominator \( x - 3 \) cannot be zero. Thus, \( Dom(h) = \mathbb{R} \setminus \{3\} \).
  - Similarly, \( m(x) \) has constraints due to division by zero possibilities, where \( e^{|x|} = 3 \) leads to \( x = \ln 3 \) and \( x = -\ln 3 \). 
  - Therefore, \( Dom(m) = \mathbb{R} \setminus \{-\ln 3, \ln 3\} \).

- **Range of Functions:**
  - **\( h(x) \):** As an exponential function, its outputs are always positive. Since the power is always positive, \( Range(h) = (1, \infty) \).
  - **\( m(x) \):** It can take any positive value, plus for values \( x > -\ln 3 \) and \( x < \ln 3 \), any value lower or equal to \(-\frac{1}{2}\). 
  - Note that \( m(0) = -\frac{1}{2} \). Therefore, \( Range(m) = (-\infty, -\frac{1}{2}] \cup (0, \infty) \).
```

---

```markdown
## Study Notes

### 4. Income and Profit Functions

#### a) Income Function \( I(q) \)

- **Formula**:  
  \[
  I(q) = q \cdot U(q) = 107q - 2q^2 = q(107 - 2q)
  \]
- **Description**:  
  The income function is determined by multiplying the price per unit by the number of units.
- **Graph**:  
  - **Type**: Concave downwards parabola
  - **Graph Creation**: Plotted using WolframAlpha with equation `q(107-2q)` over the range \( q \) between 0 and 60.

#### b) Profit Function \( \Pi(q) \)

- **Formula**:  
  \[
  \Pi(q) = I(q) - C(q) = 107q - 2q^2 - (200 + 3q) = -2q^2 + 104q - 200
  \]
- **Description**:  
  The profit function is obtained by subtracting the costs from the income.
- **Graph**:  
  - **Type**: Downwards parabola
  - **Graph Creation**: Plotted using WolframAlpha with equation `-2q^2+104q-200` over the range \( q \) between 0 and 60.

#### Break-even Point

- **Definition**:  
  The break-even point is when the company stops suffering losses and starts gaining profits.
- **Calculation**:  
  Solve the equation for the profit function:
  \[
  \Pi(q) = -2q^2 + 104q - 200 = 0
  \]
- **Results**:  
  - Two solutions: \( q = 2 \) and \( q = 50 \)
  - **Break-even Point**:
    - \( q = 2 \): Recognized as the true break-even since profits begin and losses end.
    - \( q = 50 \): Leads to losses due to high production costs and low selling price.
```

---

```markdown
# Calculus and Algebra - Study Notes

## Understanding Functions and Derivatives

### Function `b(t)` and its Derivative 
- **Function**: `b(t)` is determined by time `t` in hours.
- **Relation**: `b(t) = G(D(t))`, where `D(t)` is the distance traveled by the car over time `t`, and `G(k)` calculates total gasoline consumption.
- **Diagram Explanation**:
  - `t` hours -> `D(t)` (distance in kilometers) -> `G(k)` -> `b(t)` in liters
- **Derivative**: `b'(t)` represents the rate of gasoline consumption, or the **speed** at which gasoline is consumed in liters per hour.

### Limits and Asymptotes

#### 6. Analysis of `f(x)`
- **(i)** If `lim_(x->0-) f(x) = 0 ≠ lim_(x->0+) f(x) = -2`, the limit doesn't exist.
- **(ii)** Limit is `∞`, indicating a vertical asymptote at `x = 3`.
- **(iii)** With no horizontal dashed line on the graph, `lim_(x->∞) f(x)` is not a real number (it could be `+∞`, `-∞` or undefined).
- **(iv)** Assuming a horizontal asymptote at `y = 0`, `lim_(x->∞) (f(x) + 3) = 3`.

#### 6. Additional Insights

- **(b)** Discontinuity at `x = 0` (`lim_(x->0) f(x)` doesn't exist) and at `x = 3` (due to the vertical asymptote).
- **(c)** Behavior: 
  - Increasing on `(0, 3)` with a positive slope.
  - Decreasing on `(-2, 0)` union `(3, 6)`.
  - Uncertain about intervals `(-∞, -2]` and `[6, ∞)`.

## Statements on Function Properties

### 7. True or False Statements

- **(a)** False because `-3.1` is in the range of `f` but not in its domain.
- **(b)** False because `lim_(x->2-) f(x) = -2 ≠ lim_(x->2+) f(x)`, resulting in non-existence of the limit.
- **(c)** True, both lateral limits are `-1`.
- **(d)** False due to non-continuity at `x = -2` since lateral limits differ.

```

---

```markdown
## Calculus and Algebra

### Core Concepts and Explanations
1. **Limits and Continuity**
   - The limit of a function at a point may not exist if the left lateral limit differs from the right lateral limit.
   - A function is not continuous at a point if the limit at that point does not exist.

2. **Differentiability**
   - A function is not differentiable at a point if the lateral limits of the derivative at that point do not match.

3. **Rate of Change Example**
   - If using 70 grams of cherries in a cake, the demand for the cake decreases by 4 customers for each additional gram of cherries added.

### Definitions
- **Left Lateral Limit**: The limit of a function as it approaches a point from the left.
- **Right Lateral Limit**: The limit of a function as it approaches a point from the right.

### Formulae and Their Meanings
- \[
f'(x) = 
\begin{cases} 
0 & \text{if } 0 < x < 20 \\
5 & \text{if } 20 < x < 50 \\
10 - 0.2x & \text{if } 50 < x < 100 
\end{cases}
\]

### Examples
- **Indeterminate Forms**: Using l'Hôpital's Theorem
  \[
  \lim_{x \to \infty} \frac{x+10}{x^2-1000} = \lim_{x \to \infty} \frac{1}{2x} = 0
  \]

### Key Arguments or Reasoning
- **Continuity and Differentiability at Specific Points:**
  - At \( x = -1 \), both function and its derivative are continuous.
  - At \( x = 0 \), the function is not continuous, so the derivative does not exist.
  - At \( x = \pi \), analysis with substitution shows the limit does not exist due to inconsistency between left and right limits.

- **Substitution Technique:**
  - For limits at \( x = \pi \), use substitution \( y = x - \pi \) or \( z = \frac{x}{\pi} \) to evaluate behavior approaching this point.
```

---

```markdown
## Concepts and Explanations

### Limit Calculation

- **Limit by Substitution**: 
  - Taking \( z = \frac{1}{x} \), we evaluate limits as \( z \to 0^+ \) when \( x \to \infty \).
  - \[
    \lim_{x \to \infty} \left( f \left( \frac{1}{x} \right) \right)^2 = \lim_{z \to 0^+} \left( f(z) \right)^2
    \]

- **L'Hôpital's Rule**: 
  - Applied to limits because they initially present forms \( \frac{0}{0} \).
  - Solved with derivatives:
    \[
    \lim_{z \to 0^+} \frac{(1-\sqrt{1-z^2})z}{z^2} = \frac{2z}{1+\sqrt{1-z^2}}
    \]

### Taylor Polynomial

- **Taylor Polynomial of Degree 3**:
  - Around \( x = -1 \).
  - Formula:
    \[
    P_3(x) = f(-1) + f'(-1)(x + 1) + \frac{1}{2}f''(-1)(x + 1)^2 + \frac{1}{6}f'''(-1)(x + 1)^3
    \]
  - Calculations:
    - \( f(x) = e^x \), \( f(-1) = \frac{1}{e} \)
    - \( f'(x) = e^x + xe^x \), \( f'(-1) = 0 \) (Horizontal tangent line)
    - \( f''(x) = (x+2)e^x \), \( f''(-1) = \frac{1}{e} \)
    - \( f'''(x) = (x+3)e^x \), \( f'''(-1) = \frac{2}{e} \)

- **Resulting Polynomial**:
  \[
  P_3(x) = \frac{-1}{e} + \frac{(x+1)^2}{2e} + \frac{(x+1)^3}{3e}
  \]

### Tangent Line and Sketch

- **Tangent Line at \( x = -1 \)**:
  - \( y = -\frac{1}{e} \).
  - First term post-tangent line: \( \frac{(x+1)^2}{2e} \).

- **Behavior Near Tangent**:
  - For \( x \) in \( (-1-\delta, -1+\delta) \), compare \( f(x) \) to tangent.
  - \( \text{sign}(f(x) - \text{Tangent line}) = \text{sign}\left(\frac{(x+1)^2}{2e}\right) \), always positive.
  - Ensures \( f(x) \) is over tangent line in defined interval.

## Diagram Description

- **Graph Sketch**:
  - Shows function \( F(x) \) and tangent line at \( x = -1 \).
  - Tangent line is linear and slightly below the curve.
  - Curve \( F(x) \) is concave upwards, confirming \( f(x) \) remains above the tangent line near \( x = -1 \).
```

---

```markdown
## Calculus and Algebra Study Notes

### Key Concepts and Explanations

#### 11. Taylor Polynomial and Monotonicity

- **Taylor Polynomial**:
  - Fifth-degree Taylor polynomial around \( a = -3 \) is:

\[
P(x) = g(-3) + g'(-3)(x + 3) + \frac{1}{2}g''(-3)(x + 3)^2 + \frac{1}{6}g'''(-3)(x + 3)^3 + \frac{1}{24}g^{(iv)}(-3)(x + 3)^4 + \frac{1}{120}g^{(v)}(-3)(x + 3)^5
\]

  - Given data:
    - \( g'(−3) = g''(−3) = g'''(−3) = g^{(iv)}(−3) = 0 \)
    - \( g^{(v)}(-3) = -240 \)
  
- **Monotonicity Analysis**:
  - \( P(x) \approx g(x) \) for values of \( x \) close to \(-3\).
  - \( P'(x) = -10(x + 3)^2 \), always negative for \( x \neq -3 \), implying \( g(x) \) decreases around \( x = -3 \).
  - \( g(x) \) is neither increasing nor decreasing at \( x = -3 \), with \( g'(−3) = 0 \).

- **Concavity and Inflection Point**:
  - \( g(x) \) is above the tangent line for \( x < -3 \) (close to -3) due to \( -2(x + 3)^5 > 0 \).
  - \( g(x) \) is below the tangent line for \( x > -3 \) (close to -3) due to \( -2(x + 3)^5 < 0 \).

- **Graph**:
  - At \( x = -3 \), the tangent line of \( g(x) \) is horizontal (flat line: \( y = 2 \)).
  - **Sketch**: \( g(x) \) is sketched with a tangent line at \( x = -3 \).

#### 12. Polynomial Degree and Taylor Polynomials

- **Part A: Third Degree Polynomial**:
  - Polynomial \( f(x) \) has degree 3 for \( -2 \leq x \leq 5 \). 
  - Taylor polynomial is equal to the function itself: \( P_3(x) = 2x^3 - 3x + 5 \).

- **Part B: Taylor Polynomial Construction Beyond \( x=5 \)**:
  - For \( x > 5 \), consider:

\[
f(x) = \frac{1}{x^3} + e^{-x}, \quad f'(x) = \frac{-3}{x^4} - e^{-x}, \quad f''(x) = \frac{12}{x^5} + e^{-x}
\]
\[
f'''(x) = \frac{10}{27}x^{-\frac{8}{3}} - e^{-x}
\]

  - Evaluation at \( x = 6 \):
    - Numerical values: \( f(6) \approx 1.820 \), \( f'(6) \approx 0.098 \), \( f''(6) \approx -0.009 \), \( f'''(6) \approx 0.001 \)

  - **Taylor Polynomial \( P_3(x) \):**

\[
P_3(x) \approx 1.82 + 0.098(x - 6) - \frac{0.009}{2}(x - 6)^2 + \frac{0.001}{6}(x - 6)^3
\]

  - **Sketch**: \( f(x) \) and tangent line at \( x = 6 \) noted.

### Graph Descriptions

- **Graph 1**:
  - A tangent line to \( g(x) \) at \( x = -3 \) (flat at \( y = 2 \)).

- **Graph 2**:
  - \( f(x) \) graph and tangent line through the point \( (6, 1.8198994500808) \).
  - Illustrates the approximation near \( x = 6 \).

These notes summarize the explanation of Taylor polynomials, analysis of function behavior in terms of monotonicity, concavity, and graph sketches representing key concepts.
```

---

```markdown
## Calculus and Algebra Study Notes

### 13. Taylor Approximation and Tangent Lines

**a) Tangent Line and First-Order Taylor Approximation**

- The equation of the tangent line to \( f(x) \) at \( x = 1 \) is the order 1 Taylor approximation of \( f(x) \) around \( x = 1 \).
- Formula: \( P_1(x) = f(1) + f'(1)(x - 1) \).
- Given \( f'(x) = \ln x + 1 \), we have \( P_1(x) = x - 1 \).
- Graph: A sketch of \( f(x) \) around \( x = 1 \) showing the tangent line.

**b) Third-Order Taylor Polynomial**

- Formula: 
  \[
  P_3(x) = P_1(x) + \frac{1}{2}f''(1)(x-1)^2 + \frac{1}{6}f'''(1)(x-1)^3
  \]
- Given \( f''(x) = \frac{1}{x} \) and \( f'''(x) = -\frac{1}{x^2} \), compute:
  \[
  P_3(x) = x - 1 + \frac{(x-1)^2}{2} - \frac{(x-1)^3}{6}
  \]

### 14. Third-Order Taylor Polynomial at \( x = 0 \)

- Function: \( f(x) = 2e^x - x^2 \).
- Derivatives at \( x = 0 \):
  - \( f(0) = 2 \)
  - \( f'(0) = 2 \)
  - \( f''(0) = 0 \)
  - \( f'''(0) = 2 \)

- Third-order Taylor polynomial:
  \[
  P_3(x) = 2 + 2x + \frac{x^3}{3}
  \]

- **Tangent Line at \( x = 0 \):**
  - It uses the first two terms of the Taylor polynomial: \( y = 2x + 2 \).
  - Indicates a Taylor polynomial of order 1.

### 15. Fourth-Order Taylor Polynomial at \( x = 2 \)

- Given \( P_4(x) = -3(x-2) - (x-2)^4 \).
- **General Expression of \( P_4(x) \):**
  \[
  P_4(x) = f(2) + f'(2)(x-2) + \frac{1}{2}f''(2)(x-2)^2 + \frac{1}{6}f'''(2)(x-2)^3 + \frac{1}{24}f^{(iv)}(2)(x-2)^4
  \]

- Calculations:
  - \( f(2) = 0 \)
  - \( f'(2) = -3 \)
  - \( f''(2) = f'''(2) = 0 \)
  - \( f^{(iv)}(2) = -24 \)

- **Tangent Line and Sign Analysis:**
  - Tangent line is equal to the first-order Taylor polynomial.
  - Express \( P_4(x) \) as \( P_1(x) - (x-2)^4 \).
  - The sign of \( P_4(x) - P_1(x) \) equals the sign of \( -(x-2)^4 \).
  - For \( x \) near 2, sign of \( f(x) - P_1(x) \) is negative, indicating \( f(x) \approx P_4(x) \).

### Graphs and Diagrams

- **Graph Illustration:** Displays \( f(x) \) with a tangent line at \( x = 1 \), depicting the approximation visually.

---

Ensure familiarity with the calculation and analysis of Taylor approximations and their applications in determining tangent lines and analyzing behavior near specific points.
```

---

```markdown
## Study Notes: Taylor Approximation and Concavity

### Concavity and Tangent Lines

- The function \( f(x) \) is discussed in relation to its tangent line for values of \( x \) close to 2.
- Given the tangent line at \( x = 2 \), \( f(x) \) is concave downwards.

### Taylor Polynomial Concepts

#### Taylor Polynomial \( P_3(x) \)

- All derivatives of \( f(x) \) are equal to \( f(x) \).
- For \( f(x) \), all derivatives at 0 are:
  \[
  f'(0) = f''(0) = f'''(0) = 1
  \]
- Therefore, the third-degree Taylor polynomial is:
  \[
  P_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}
  \]
- For the polynomial \( P_3(-x^2) \):
  \[
  P_3(-x^2) = 1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6}
  \]

#### Taylor Approximation for \( g(x) \)

- Using a tool like Wolfram Alpha, the 6th-degree Taylor approximation of \( g(x) \) at \( x = 0 \) simplifies to:
  \[
  1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6}
  \]
- This result is equal to \( P_3(x) \).

### Application to \( \sin(x) \)

1. **Property Use**: Calculate the 3rd-degree Taylor polynomial of \( f(x) = \sin(x) \) at \( x = 0 \), then calculate \( P_3(x^5 + x^2) \).

2. **Derivatives of \( \sin(x) \) at 0**:
   - \( f'(x) = \cos(x) \)
   - \( f''(x) = -\sin(x) \)
   - \( f'''(x) = -\cos(x) \)

3. **Values**:
   - At \( x = 0 \): \( f'(0) = 1 \), \( f''(0) = 0 \), \( f'''(0) = -1 \)

4. **Third-degree Polynomial**:
   - \( P_3(x) = f(0) + f'(0)x + \frac{f''(0)x^2}{2} + \frac{f'''(0)x^3}{6} \)
   - Simplifies to:
     \[
     x - \frac{x^3}{6}
     \]

5. **Polynomial Calculation for \( x^5 + x^2 \)**:
   - Given \( P_3(x^5 + x^2) \):
     \[
     P_3(x^5 + x^2) = x^5 + x^2 - \frac{(x^5 + x^2)^3}{6}
     \]
   - Simplifies to:
     \[
     x^2 + x^5 - \frac{x^6}{6} - \frac{x^9}{2} - \frac{x^{12}}{2} - \frac{x^{15}}{6}
     \]

- **Degree**: This is a 15th-degree polynomial approximation of \( \sin(x^5 + x^2) \) at \( x = 0 \).
```

---

```markdown
# Functions on ℝⁿ

## Core Concepts and Explanations

### Polynomial Functions
- **Domain of Polynomial in ℝ²**: If a function \( f(x, y) \) is a polynomial of degree 2, then its domain is all of ℝ², i.e., \( \text{Dom}(f) = \mathbb{R}^2 \).
- **Range of Polynomial Function**: For a function such as \( f(x, y) = (y-1)^2 + 5 \), the range is \( R(f) = [5, \infty) \), as it is the sum of 5 and a nonnegative component \( (y-1)^2 \).

### Logarithmic Functions
- **Understanding Domain**: For \( f(x, y) = \ln(\sqrt{x+y+2}) \), the function involves both a logarithm and a square root:
  - **Condition for Logarithm**: Requires positive argument: \( \sqrt{x+y+2} > 0 \).
  - **Condition for Square Root**: Requires nonnegative argument: \( x + y \geq 0 \).
  - **Domain**: Resulting in \( D(f) = \{ (x, y) \in \mathbb{R}^2 \mid y \geq -x \} \).

- **Range of Logarithmic Function**: 
  - **Behavior of ln(x)**: Since \( \ln(x) \) is increasing and unbounded, \( R(f) = [\ln(2), \infty) \).

### Nonlinear Functions
- **Function Form**: Given a function \( (x, y) = \frac{\sqrt{\ln(x)}}{-y} \):
  - **Condition on y**: \( y \neq 0 \), otherwise division is undefined.
  - **Sign Considerations**: The signs of \( \ln(x) \) and \(-y\) must be identical for nonnegative division.

#### Case Analysis for Domain:
1. **For \( y > 0 \)**:
   - \( \ln(x) \leq 0 \) implies \( 0 < x \leq 1 \).
2. **For \( y < 0 \)**:
   - \( \ln(x) \geq 0 \) implies \( x \geq 1 \).

- **Resulting Domain**: \( D(f) = (0,1] \times (0,\infty) \cup [1,\infty) \times (-\infty,0) \).

- **Range of Function**: A square root guarantees \( R(f) = [0, \infty) \).
```

---

```markdown
## Calculus and Algebra

### Key Concepts and Definitions

#### Function Domains and Range
- **Function**: A mathematical expression involving one or more variables.
- **Domain**: The set of input values (x, y) for which the function is defined.
- **Range**: The set of possible output values of the function.

#### Example Functions

1. **Function**: \( f(x, y) = h(g(xy)) = \sqrt{\ln(xy)} \)
   - **Domain**: The function involves a logarithm and a square root. The domain is restricted to the set of points in \( \mathbb{R}^2 \) where:
     - \( xy > 0 \): ensures the existence of the logarithm, indicating that both \( x \) and \( y \) are positive or both negative (first and third quadrants).
     - \( \ln(xy) \geq 0 \): necessary to compute the square root, implying \( xy \geq 1 \) or \( y \geq \frac{1}{x} \).
   - **Domain Representation**: 
     \[
     \text{Dom}(f) = \{(x, y) \in \mathbb{R}^2 \mid xy \geq 1\}
     \]

   - **Range**: \( R(f) = [0, \infty) \)

2. **Function**: \( f(x, y) = g(1 - q(x^2)h(y)) = \ln\left(1 - \sqrt{\frac{y}{x^2}}\right) \)
   - **Constraints**:
     - \( x \neq 0 \) due to division.
     - \( y \geq 0 \) for the square root to be defined.
     - \( \sqrt{\frac{y}{x^2}} < 1 \), which is equivalent to \( y < x^4 \) for the logarithm to exist.
   - **Domain Representation**:
     \[
     D(f) = \{(x, y) \in \mathbb{R}^2 \mid 0 \leq y < x^4\}
     \]

   - **Range**: Since the input to the logarithm is less than or equal to 1 (and greater than zero): \( R(f) = (-\infty, 0] \)
```

---

```markdown
# Calculus and Algebra Study Notes

## Function Analysis

### Function \( e) \)
\[ f(x,y) = h(g(-x)q(y)) = \sqrt{\frac{\ln(-x)}{y}} \]

**Domain Analysis:**
- The expression \(\ln(-x)\) and \(y\) must have the same sign, and \(y \neq 0\).
- Two cases arise:
  1. **If \(y > 0\):**
     - \(\ln(-x) \geq 0\) implies \(-x \geq 1\) or equivalently, \(x \leq -1\).
  2. **If \(y < 0\):**
     - \(\ln(-x) \leq 0\) implies \(0 < -x \leq 1\) or equivalently, \(-1 \leq x < 0\).
- Therefore, the domain \(D(f)\) is:
  \[ D(f) = (-\infty, -1] \times (0, \infty) \cup [-1, 0) \times (-\infty, 0) \]

**Range Analysis:**
- As the function is a square root, the range is nonnegative:
  \[ R(f) = [0, \infty) \]

### Function \( f) \)
\[ f(x,y) = g(h(q(x))) + q(g(h(y))) = \ln\left(\sqrt{\frac{1}{x}}\right) + \frac{1}{\ln(\sqrt{y})} = -\frac{1}{2}\ln(x) + \frac{1}{\ln(\sqrt{y})} \]

**Domain Analysis:**
- The first part of the sum exists when \(x > 0\).
- The second part exists when \(y > 0\) and \(y \neq 1\).
- Hence, the domain \(D(f)\) is:
  \[ D(f) = \{(x,y) \in \mathbb{R}^2 \mid x > 0, y > 0, y \neq 1\} \]

**Range Analysis:**
- The range can take any real value as either part of the sum can vary indefinitely:
  \[ R(f) = \mathbb{R} \]
```

---

```markdown
## Calculus and Algebra Study Notes

### g) Function Analysis

**Function:**  
\[ f(x, y) = g(1 - x^2 - y^2) = \ln(1 - x^2 - y^2) \]

- **Condition:**  
  \[ 1 - x^2 - y^2 > 0 \]  
  Equivalently,  
  \[ x^2 + y^2 < 1 \]  

- **Interpretation:**  
  The function is defined inside the circle with radius 1 centered at (0,0).

- **Graph Description:**  
  A circular region is shaded, representing points where \( x^2 + y^2 < 1 \).

- **Range of Function:**  
  The range is \((-∞, 0]\), due to the input of the logarithm requiring positive values less than or equal to one.

### 19. Level Curves and Conic Sections

#### a) Level Curve Derivation

**Given Expression:**  
\[ (x + y)(x - y) = x^2 - y^2 \]

- **Level Curve Equation:**  
  \[ x^2 - y^2 = a \]  
  Can be rewritten as:  
  \[ x^2 - y^2 - a = 0 \]  

- **Conic Section Representation:**  
  Matrix expression:  
  \[ (x \; y)A\binom{x}{y} + V^T\binom{x}{y} = 0_3 \]  
  Where:  
  \[
  A = 
  \begin{pmatrix}
  1 & 0 \\
  0 & -1
  \end{pmatrix}, \quad
  V = 
  \begin{pmatrix}
  0 \\
  0
  \end{pmatrix}, \quad
  0_3 = 
  \begin{pmatrix}
  0 \\
  -a
  \end{pmatrix}
  \]

- **Hyperbola:**  
  \(|A| = -1 < 0\) indicates a hyperbola.

- **Graph Description:**  
  The plot displays various level curves, forming a hyperbola.

#### b) Level Curve for Zero

**Condition:**  
\[ (x + y)(x - y) = 0 \]  

- **Lines:**  
  - \( x + y = 0 \)
  - \( x - y = 0 \)

- **Representation:**  
  Defined by points \((x, y)\) on the lines \( y = -x \) or \( y = x \).

- **Graph Description:**  
  The plot shows two lines intersecting through the origin, representing these conditions.

**Conclusion:**  
The level curve of level 0 for \( f(x, y) \) is defined by these two lines.
```

---

```markdown
### Calculus and Algebra - Study Notes

#### Problem 20

##### a) Understanding Level Curves

- **Level Curve Definition**: A curve along which a function of two variables has a constant value, k.
- **Graph Observations**:
  - **Point (1,2)**: On the level curve of \(g(x,y)\) at level 8. Thus, \(g(1,2) = 8\).
  - **Point (-2,0)**: On the level curve of \(g(x,y)\) at level -8. Thus, \(g(-2,0) = -8\).
  - **Point (-2,4)**: Again on the level curve of \(g(x,y)\) at level 8. Thus, \(g(-2,4) = 8\).

##### b) Finding Points on Level Curves with Fixed y-values

- **Objective**: Keep \(y = 2\), find when the horizontal line intersects the level curve of -16.
- **Result**: Intersection at \(x = -5\).

![Graph b)](image-url)

##### c) Finding Points on Level Curves with Fixed x-values

- **Objective**: Keep \(x = 1\), find intersections with the level curve of 20.
- **Result**: Intersects at \(y = 4\) and \(y = -4\).

![Graph c)](image-url)

##### d) Minimum Value at a Fixed x

- **Objective**: With \(x = 3\), find the lowest level curve crossed by varying \(y\).
- **Observation**: Lowest level is 12 at \(y = 0\).
- **Conclusion**: The minimum value of \(g(x,y)\) at \(x = 3\) is 12.

![Graph d)](image-url)

```

---

```markdown
### Study Notes: Classification of Conic Curves

#### Equation of Parabolas

The equation describing the parabola is given by:

\[ y^2 + ax - 2 = 0 \]

The corresponding matrix that defines this is:

\[ A = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \]

The determinant of this matrix is zero, indicating that the conic is a parabola.

#### Analysis by Parameter \( a \)

- **Case 1: \( a < 0 \)**

  - The equation can be rewritten as:
  
    \[ x = \frac{2}{a} - \frac{1}{a} y^2 = -\frac{2}{|a|} + \frac{1}{|a|} y^2 \]
    
  - This represents a horizontal parabola that opens to the positive part of the x-axis.
  
  - The minimum value of x is:
  
    \[ -\frac{2}{|a|} \]

  - **Graph**: A sketch showing the parabola for \( a = -2 \).

- **Case 2: \( a = 0 \)**

  - The conic degenerates into two horizontal lines:
  
    \[ y^2 - 2 = 0 \Rightarrow y = \pm \sqrt{2} \]

  - **Graph**: A sketch representing the two horizontal lines.

- **Case 3: \( a > 0 \)**

  - The equation can be reformulated as:
  
    \[ -\frac{1}{a} y^2 + \frac{2}{a} = x \]
    
  - Here, the conic opens to the left because the coefficient of \( y^2 \) is negative.
  
  - The vertex is at point:
  
    \[ \left(\frac{2}{a}, 0\right) \]

  - **Graph**: A sketch showing the parabola for \( a = 1 \).
```

---

```markdown
## Calculus and Algebra

### Problem 22

#### a) Level Curves and Conic Sections
- **Concept**: For \( a > 0 \), the level curves of level \( k \) for the function \( ax^2 + y^2 = k \) are conic sections.
- **Definition**: These curves are ellipses. This is derived from the conic curve general formula:
  \[
  Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0
  \]
- **Condition**: If \( B^2 - 4AC = -4a < 0 \), these represent ellipses.
- **Special Cases**:
  - Negative level curves do not exist for \( ax^2 + y^2 \) since \( ax^2 + y^2 \geq 0 \).
  - For \( k = 0 \), the curve is a single point at the origin \((0,0)\).
  - For \( k > 0 \), the shape of the ellipse depends on both \( k \) and \( a \).
  
- **Example Diagram**: An ellipse centered at the origin with axes depending on \( a \).

#### b) Case: \( a = 2 \)
- **Function**: \( f(x, y) = 2x^2 + y^2 \)
- **Result**: The level curve of \( f \) for level \( k \) remains an ellipse as explained in part (a).
  
- **Example Diagram**: Multiple nested ellipses with different \( k \) values shown by different colors.

#### c) Case: \( a = 0 \)
- **Function**: \( f(x, y) = y^2 \)
- **Result**: The level curves of \( f \) for level \( k \) are given by \( y^2 = k \).
  - Represents horizontal lines \( y = -\sqrt{k} \) and \( y = \sqrt{k} \).
  - Special case when \( k = 0 \) is just the line \( y = 0 \).

- **Example Diagram**: Horizontal lines at various \( y \) levels for different \( k \) values.
```

---

```markdown
## Study Notes on Conics and Cobb-Douglas Function

### Conics Definition and Classification

**Equation for Conic Section:**
- General form: \( Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 \)
- Matrix form: 
  \[
  X^T M X + V^T \left( \begin{array}{c} x \\ y \end{array} \right) = 0 
  \]
  where \( X = \left( \begin{array}{c} x \\ y \end{array} \right) \),
        \( M = \left( \begin{array}{cc} A & \frac{B}{2} \\ \frac{B}{2} & C \end{array} \right) \),
        \( V = \left( \begin{array}{c} D \\ F \end{array} \right) \).

**Classification Criteria:**
- **Ellipses:** 
  \[ |M| = AC - \frac{B^2}{4} > 0 \]  
  \[ B^2 - 4AC < 0 \]
- **Circles:** Special ellipse when:
  \[ m_{11} = m_{22}, \, A = C, \, m_{12} = 0 \]
- **Parabolas:**
  \[ |M| = 0 \quad \text{and} \quad B^2 - 4AC = 0 \]
- **Hyperbolas:**
  \[ |M| < 0 \quad (AC - \frac{B^2}{4} < 0) \quad \text{and} \quad B^2 - 4AC > 0 \]

### Cobb-Douglas Production Function

**Function Form:**
- \( F(K, L) = 2K^{\frac{1}{2}}L^{\frac{1}{2}} = 2\sqrt{KL} \)

**Level Curves:**
- \( k^{th} \) level curve: \( 2\sqrt{KL} = k \) or \( KL = \frac{k^2}{4} \)

**Domain and Range:**
- Domain: \( \{(K, L) \in \mathbb{R}^2| K, L \geq 0\} \)
- Range: \( [0, \infty) \)

**Marginal Production:**
- **Marginal Production of \( K \):**
  \[
  \frac{\partial F}{\partial K} = \frac{\partial (AK^{1-\alpha}L^{\alpha})}{\partial K} = AK^{-\frac{1}{2}}L^{\frac{1}{2}} = \frac{L}{\sqrt{K}}
  \]
  - For \( A = 2, \alpha = \frac{1}{2} \): yields \( = 2 \times \frac{L}{\sqrt{K}} \)

- **Marginal Production of \( L \):**
  \[
  \frac{\partial F}{\partial L} = A(1-\alpha)K^{1-\alpha}L^{-\alpha} = \frac{K}{\sqrt{L}}
  \]
  - For \( A = 2, \alpha = \frac{1}{2} \): yields \( = 2 \times \frac{K}{\sqrt{L}} \)

### Graphical Representation

- **Isoquants/Level Curves:** Visualized using a plot for various combinations of \( K \) and \( L \) showing consistent production levels. 
  - In the provided graph, darker shades indicate higher production levels.
```

---

```markdown
## Calculus and Algebra

---

### 25.

#### a)
- **Functions**:
  - \( \pi_x'(x,y) = 120x^{-0.4}y^{0.4} - 100 \)
  - \( \pi_y'(x,y) = 80x^{0.6}y^{-0.6} - 80 \)

#### b)
- \( \pi_x'(x,y) \) measures the marginal effect on profit (in Thousand EUR) of increasing capital by a Thousand EUR, keeping labor fixed.
- \( \pi_y'(x,y) \) measures the marginal effect of increasing labor by a Thousand hours, keeping capital fixed.

#### c)
- **Equation of the tangent plane** at \( (x_0, y_0) = (10, 25) \):
  \[
  T(x,y) = \pi(10,25) + \pi_x'(10,25)(x - 10) + \pi_y'(10,25)(y - 25) \approx -114.60 + 73.124(x - 10) - 33.834(y - 25)
  \]

### 26.

#### a)
- **Gradient of \( f(x,y) \)**:
  \[
  \nabla f(x,y) = \left(\frac{\partial}{\partial x}\sqrt{x-y}, \frac{\partial}{\partial y}\sqrt{x-y}\right) = \left(\frac{1}{2\sqrt{x-y}}, -\frac{1}{2\sqrt{x-y}}\right)
  \]
  - **Evaluation at (2,1)**: \( \nabla f(2,1) = \left(\frac{1}{2}, -\frac{1}{2}\right) \)

- **Function \( g(x,y) \)**:
  - Gradient: 
  \[
  \nabla g(x,y) = \left(\frac{\partial g}{\partial x}, \frac{\partial g}{\partial y}\right) = \left(\frac{\ln(x^2 + y^2 - 1)}{x^2+y^2-1}\cdot 2x, \frac{\ln(x^2 + y^2 - 1)}{x^2+y^2-1}\cdot 2y\right)
  \]
  - Evaluated at \( (2,1) \): 
  \[
  \nabla g(2,1) = \left(\frac{1}{2}, \frac{1}{2}\right)
  \]

#### b)
- **Level Curve of \( f(x,y) \)**:
  - Consists of points \( (x,y) \) such that \( \sqrt{x-y} = k \) or \( x-y = k^2 \).
  - **Line Characteristics**: Slope = 1, cuts vertical at \( -k^2 \).

- **Gradient Vector of \( f \) at (2,1)**:
  - Gradient vector: \( \left(\frac{1}{2}, -\frac{1}{2}\right) \)
  - Represented as an arrow with endpoints \( (2,1) \) and \( \left(2.5, 0.5\right) \).

- **Level Curve of \( g(x,y) \)**:
  - Set of points such that \( \log(x^2 + y^2 - 1) = k \), simplifying to \( x^2 + y^2 = e^k + 1 \).
  - **Shape**: Circumference of radius \( \sqrt{e^k + 1} \), centered at \( (0,0) \).

```

---

```markdown
## Gradient and Tangent Planes

### Gradient Vector
- **Gradient Vector at (2,1):**  
  - The gradient vector of \( g \) at \( (2,1) \) is \( \left(1, \frac{1}{2}\right) \).
  - Represented as an arrow from \( (2,1) \) to \( \left(3, \frac{3}{2}\right) \).

### Tangent Plane
- **Equation of the Tangent Plane of \( f \) at point (2,1):**
  \[
  z = f(2,1) + \frac{\partial f(2,1)}{\partial x} (x-2) + \frac{\partial f(2,1)}{\partial y} (y-1) = 1 + \frac{1}{2} (x-2) - \frac{1}{2} (y-1) = \frac{x-y+1}{2}
  \]

### Stationary Points
- **Stationary Point \( P \):**  
  - \( P = (x,y,z) \) is stationary if \( \nabla f(P) = \mathbf{0}_3 \).
  - Given \(\nabla f(x,y,z) = (2xe^{z+x^2+y^2}, 2ye^{z+x^2+y^2}, 2ze^{z+x^2+y^2})\), the only stationary point is \( P = (0,0,0) \).

## Level Curves and Tangents

### Level Curves
- **Level Curve of \( f \):**  
  - Equation \( 2x - y^2 = k \).
  - Results in a symmetric horizontal parabola.
  - Vertex at \((x,y) = \left(\frac{k}{2}, 0\right)\).

### Gradient and Tangent Examples
- **Gradient at \( Q \):**
  \[
  \nabla f = \left(\frac{\partial (2x-y^2)}{\partial x}, \frac{\partial (2x-y^2)}{\partial y}\right) = (2,-2y)
  \]
  - At \( Q \): \(\nabla f(Q) = (2, -2)\).

- **Tangent Plane:**
  - At point \( Q \), the tangent plane is:
    \[
    z = f(Q) + 2(x-0) - 2(y-1); \ \text{since} \ f(Q) = -1
    \]
    - Equation: \( z = -1 + 2x - 2y + 2 = 2x - 2y + 1 \).

- **Equation of Level Curve at \( Q \):**  
  - \( f(Q) = -1 \) leads to the equation \( 2x - y^2 = -1 \).

- **Tangent Line at \( Q \):**
  - \( y = 1 + y'(Q)(x-0) \).
  - From level curve: \( y = \sqrt{2x + 1} \) (positive value of \( y \) is considered).

### Graphs
- **Contour and Level Curves Diagrams:**
  - Diagrams illustrate parallel contour and level curves indicating gradients and tangents.

```

---

```markdown
## Calculus and Algebra Study Notes

### Gradient and Tangent Lines

**Equation Derivation:**
- Consider \( y^2 = 2x + 1 \) focusing on \( y = 1 \) (positive vicinity).
- Derive using the formula: 

  \[
  y' = \frac{x}{y\sqrt{2x+1}} = \frac{1}{y\sqrt{2x+1}}
  \]

- At point \( Q \), \( y'(Q) = 1 \).

**Tangent Line:**
- Equation: \( y = 1 + x \).

**Alternative Derivation:**
- Using the chain rule: from the level curve \( 2x - y^2 = -1 \):
  - Differentiate both sides: \( 2 - 2yy' = 0 \) leading to \( y' = \frac{1}{y} \).
  - Confirm \( y'(Q) = 1 \).

### Gradient Vector

To plot the gradient vector \( f \) at \( Q \) \((2, -2)\):
- Vector endpoints: \( Q \) and \( Q + (2, -2) = (2, -1) \).

**Orthogonality:**
- Gradient vector: orthogonal to direction of the tangent line.
- Calculation to check orthogonality:

  \[
  (2, -2) \cdot \begin{pmatrix} y' \\ 1 \end{pmatrix} = 2 - 2 = 0
  \]

### Example Visuals

**Gradient Visualization:**
- Red arrow in graph shows the gradient vector, orthogonal to the tangent (yellow line) and level curve (blue line).

---

### Further Example: Parameter \( a = 0 \)

- Function: \( f(x, y) = y^2 \)
- Gradient: \( \nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = (0, 2y) \)
- At point \( P \), \( \nabla f(P) = (0,2) \)

**Level Curves:**
- Level curves \( y = \sqrt{k} \) and \( y = -\sqrt{k} \) (horizontal lines):
  - \( k < 0 \): No level curves
  - \( k = 0 \): Only level curve \( y = 0 \)

- \( f(P) = 1 \): Part of level curve 1:
  - Horizontal lines \( y = 1 \) and \( y = -1 \)

**Gradient Vector Sketch:**
- Red arrow endpoints are \( P \) and \( P + (0,2) \).
- Accompanied by blue horizontal level curves.

---

- Page: 33
```

---

```markdown
**Level Curve and Gradient**

1. **Level Curve of a Function**

   - A level curve of a function \( f(x, y) \) at level \( c \) is described by the equation \( f(x, y) = c \). In this context, the level curve is an ellipse described by the equation:

     \[
     2x^2 + y^2 = 3
     \]

   - This can be visualized using graphing tools, such as Wolfram Alpha, to plot the ellipse.

   ![Ellipse Plot](data:image/url,https://example.com/ellipse_plot)

2. **Gradient and Tangent Line**

   - **Gradient Calculation:**
     - For \( a = 2 \), the function is \( f(x, y) = 2x^2 + y^2 \).
     - The gradient \( \nabla f \) is calculated as:

       \[
       \nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = (4x, 2y)
       \]

     - At point \( P \), \( \nabla f(P) = (4, 2) \). This gradient vector is visualized as the red arrow in the diagram, showing its direction and effect.

   ![Gradient Plot](data:image/url,https://example.com/gradient_plot)

3. **Equation of Tangent Plane**

   - **Partial Derivatives and Function Value:**
     - At point \( Q \), the function \( f(Q) = 4a + 1 \) with partial derivatives:

       \[
       \frac{\partial f}{\partial x} = 4a \quad \text{and} \quad \frac{\partial f}{\partial y} = 2
       \]

   - **General Equation of the Tangent Plane:**
     - Expression of the tangent plane of the surface at \( Q \) is given by:

       \[
       z = f(Q) + \frac{\partial f}{\partial x}(x - 2) + \frac{\partial f}{\partial y}(y - 1)
       \]

     - Substituting: 

       \[
       z = (4a + 1) + 4a(x - 2) + 2(y - 1)
       \]

     - Simplifying gives the equation:

       \[
       2x + 2y - 3 = z = 4ax + 2y - (4a + 1) 
       \]

       \[
       \Rightarrow a = \frac{1}{2}
       \]
```

---

```markdown
# Calculus and Algebra Study Notes

## Checking Points on a Curve

### Problem 30

**Objective**: Verify if point \( P \) is on the curve \( xe^{x^2+y} = y^3 + e \).

### a) Use of Implicit Differentiation

- **Implicit Differentiation**: Helps find derivatives when the function is not explicitly solved for one variable.  

- **Given Curve**: 
  \[
  xe^{x^2+y} = y^3 + e
  \]
  with the point \( P = (1, e) \).

- **Derivative Calculation**:  
  \[
  y' = \frac{-xe^{x^2+y}(1+2x^2)}{xe^{x^2+y} - 3y^2}
  \]
  At \( P \), \( y'(P) = -3 \).

- **Direction of Tangent Line**: Vector \((1, y') = (1, -3)\).

- **Gradient Calculation**:

  - Gradient \(\nabla f(P) = (3e, e)\).
  - Verify orthogonality: 
  \[
    0 = (1 -3) \left(3e \at{P}\right) = 3e - 3 \frac{\partial f}{\partial y}(P)
  \]

### b) Plotting the Level Curve

- **Tool Suggestion**: Use Wolfram Alpha for plot visualization.
  
  ![Wolfram Alpha Graph Plot](path-to-image-or-screenshot.jpg)

### c) Gradient Vector Representation

- **Gradient Vector**:
  - At point \( P = (1, e) \), vector \((3e, e)\) points in tangent direction.

- **Graphical Representation**:
  - Plot an arrow from \( P \) to \( P + (3e, 3) \).
  - New Endpoint: \((3e + 1, e) \approx (9.15, 2.72)\).

  ![Graph with Gradient Vector](path-to-image-or-screenshot.jpg)

### Summary

- **Gradient and Tangent Verification**: Confirmed the gradient vector \(\nabla f(P) = (3e, e)\) aligns with expectations.
- **Graphical Tools**: Useful for visualizing mathematical concepts.
```

---

```markdown
# Calculus and Algebra

## Concepts and Definitions

### Gradient of a Function
- The gradient of a function \( f(x, y) \) is given by:
  \[
  \nabla f(x, y) = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right)
  \]
- Example calculation:
  \[
  \nabla f(x, y) = (2x, 4)
  \]
  \[
  \nabla f(1, \frac{1}{2}) = (2, 4)
  \]

### Level Curves
- Definition: A level curve for a function \( f(x, y) \) is defined by setting \( f(x, y) = c \) for a constant \( c \).
- Example: For \( f(x, y) = x^2 + 4y \), the level curve at the point \( (1, \frac{1}{2}) \) is:
  \[
  x^2 + 4y = 3
  \]
- Tangent line direction vector:
  - Using \( y = \frac{1}{4}(3-x^2) \), the derivative \( y' = -\frac{x}{2} \) gives the direction vector \((1, -\frac{1}{2})\).
  - Implicit differentiation \( 2x + 4y' = 0 \) results in the same \( y' = -\frac{x}{2} \), confirming the direction vector.

### Orthogonality Check
- Two vectors are orthogonal if their dot product is zero:
  \[
  (2, 4) \cdot \left( 1, -\frac{1}{2} \right) = 2 - 2 = 0
  \]

### Marginalities
- Consumers should increase consumption of the good with the highest marginal utility:
  \[
  \frac{\partial f}{\partial x} = 2x \quad \text{and} \quad \frac{\partial f}{\partial y} = 4
  \]
- Decision rule: Increase the second good if \( x \leq 2 \); otherwise, increase the first good.

## Additional Examples

### Gradient and Level Curves for a Function

#### Example 1
- Gradient of function \( u(x, y) \):
  \[
  \nabla u(x, y) = (2a^2xe^{ax^2+y^2}, 2aye^{ax^2+y^2})
  \]
- Calculation at point \( P \):
  \[
  \nabla u(P) = (2a^2e^{a+1}, 2ae^{a+1})
  \]

#### Example 2
- Level curve expression for \( u(P) = ae^{a+1} \):
  \[
  ax^2 + y^2 = a + 1
  \]
- Solution: Hyperbola if \( a < 0 \); Ellipse if \( a > 0 \).

#### Direction Vector and Orthogonality
- Direction vector:
  \[
  v(x, y) = \left( 1, -\frac{ax}{y} \right)
  \]
  \[
  v(P) = (1, -a)
  \]
- Orthogonality confirmation:
  \[
  \nabla u(P) \cdot v(P) = 2a^2e^{a+1} - 2a^2e^{a+1} = 0
  \]
  This confirms that \( \nabla u(P) \) and \( v(P) \) are orthogonal.
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts

### Stationary Points

A stationary point of a function \( f(x, y) \) is where the gradient \( \nabla f(x, y) = (0, 0) \).

#### Example Calculation:
1. Solve the equations:
   - \( (x^2 + 2x + y)e^{x+y} = 0 \)
   - \( (x^2 + y + 1)e^{x+y} = 0 \)
2. As \( e^{x+y} \neq 0 \), solve:
   - \( x^2 + 2x + y = 0 \)
   - \( x^2 + y + 1 = 0 \)
3. From \( x^2 + y = -1 \), substitute into the first equation:
   - \( 2x - 1 = 0 \) thus \( x = \frac{1}{2} \)
4. Hence, \( \frac{1}{4} + y = -1 \) leads to \( y = -\frac{5}{4} \).
5. Stationary point: \( (\frac{1}{2}, -\frac{5}{4}) \)

### Solving Systems of Equations

#### Example Problems:
1. **Example 1:**
   - \( \{ 2x - 4 = 0, 2y - 6 = 0 \} \Rightarrow x = 2, y = 3 \)

2. **Example 2:**
   - \( \{ y + 2x = 0, x - 3 = 0 \} \Rightarrow x = 3, y = -6 \)

3. **Example 3:**
   - Solve \( \{ 3x^2 - 3y = 0, -3x + 2y = 0 \} \)
   - Solutions: \( (x, y) = (0, 0), (\frac{3}{2}, \frac{9}{4}) \)

4. **Example 4:**
   - \( \{ e^{x+y} + 2x = 0, e^{x+y} - 2y = 0 \} \Rightarrow (x, y) = (-\frac{1}{2}, \frac{1}{2}) \)

### Gradient and Directional Derivatives

The gradient \( \nabla f \) indicates the direction of the greatest increase.

#### Formulas and Concepts:
- **Directional Derivative** \( D_V f(P) \):
   - If \( \mathbf{V} \) is a vector, \( D_V f(P) = (\nabla f(P) \cdot V) \)

#### Example Calculations:
1. **Example 1:**
   - For \( \mathbf{V} = \frac{1}{\sqrt{26}}(3, 4, -1) \) and \( \nabla f(P) = (2, 4, 0) \)
   - \( D_V f(P) = \frac{22}{\sqrt{26}} \)

2. **Example 2:**
   - \( \nabla f(P) = (2, -2) \)
   - If \( D_V f(P) = 0 \), then \( v_1 = v_2 \), direction along \( (1,1) \)

3. **Example 3:**
   - For direction of maximum increase \( \nabla f = (1, -1) \)
   - Rate: \( D_{\nabla f} f(P) = \sqrt{2} \)

### Direction of Maximum Decrease

The direction opposite to the gradient is the direction of maximum decrease.

#### Example:
- For gradient \( \nabla f(R) = (-4, -2, -3) \)
- Direction of maximum decrease \( U = -(4, 2, 3) \)
- \( D_U f(R) = -\sqrt{29} \approx -5.39 \)

```

---

```markdown
# Calculus and Algebra

## Directional Derivative

41. **Directional Derivative Formula:**

   - \( A \cdot X = a_1 x_1 + \ldots + a_n x_n \)
   - \(\nabla f(X) = (a_1 e^{a_1 X}, a_2 e^{a_2 X}, \ldots, a_n e^{a_n X}) = e^{A \cdot X} A\)

   - Therefore, \( Df(X) = (A \cdot \bar{U}) e^{A \cdot X} \).

   - **Key Points:**
     - The directional derivative is maximum when the directions of \( A \) and \( \bar{U} \) are the same.
     - It is minimum when the two directions are opposite.
     - The directional derivative will be zero when \( A \) and \( \bar{U} \) are orthogonal.

## Unconstrained Optimization

42. **Function Analysis:**

   - At \( x = 0 \), the function \( f(x) \) has a relative minimum.
   - \( f(x) > f(0) \). Image, \( f(0) = -2 \), is the lowest value on the interval shown.
   - No global maximum occurs due to the vertical asymptote in the function.
   - No local maximum exists on the interval shown.

43. **Maximum of \( f(x) \):**

   - Occurs at \( x = 50 \).
   - \( f(x) \) is lower for all other values of \( x \).
   - Demand for cake equals 250 customers at this point.

44. **Profit Function:**

   a) **Pricing Constraints:**
   
   - Non-negativity constraint on units produced implies \( 100 - p \geq 0 \).
   - Price \( p \) constraint: \( 0 \leq p \leq 100 \).

   - **Income Function:** \( I(p) = 100p - p^2 \).

   - **Cost Function:** 
     \[
     C(p) = \frac{1}{3}(100 - p)^3 - 7(100 - p)^2 + 111(100 - p) + 50
     \]

   - **Profit Function:**
     \[
     \Pi(p) = 100p - p^2 - \left(\frac{1}{3}(100-p)^3 - 7(100-p)^2 + 111(100-p) + 50\right)
     \]
     \[
     = \frac{p^3 - 94p^2 + 8811p - 823450}{3}
     \]

   - Graphing can be done using WolframAlpha.

   - **Domain Notes:**
     - Mathematical domain: \(\mathbb{R}\).
     - Contextual domain: \([0, 100]\).
     - Desired production range for profit: 85 to 95 units.
```

---

```markdown
## Calculus and Algebra

### Profit Function Analysis

**Core Concept:**
- The behavior of profits based on the derivative of the profit function, Π′(𝑝).

**Explanation:**
- Profits increase when the derivative is positive and decrease when negative.

**Profit Derivative:**
- Given: Π′(𝑝) = 𝑝² - 188𝑝 + 8811.

**Analysis of the Derivative:**
- This function is a parabola opening upwards.
- To find where Π′(𝑝) changes sign, solve Π′(𝑝) = 0:

  \[
  𝑝² - 188𝑝 + 8811 = 0 \implies 𝑝 = \frac{188 \pm \sqrt{188² - 4 \cdot 8811}}{2}
  \]
  \[
  𝑝 = 94 \pm 5 \implies 𝑝 = 89 \text{ or } 𝑝 = 99
  \]

- **Profit Behavior:**
  - Π′(𝑝) is positive if 𝑝 < 89 or 𝑝 > 99
  - Π′(𝑝) is negative if 89 < 𝑝 < 99

**Evaluation at Key Points:**
- Evaluate Π(𝑝) at boundary points and zeros of Π′(𝑝):

  \[
  \begin{align*}
  Π(0) & \approx -274,483.33 \\
  Π(89) & \approx 111.33 \\
  Π(99) & \approx -55.33 \\
  Π(100) & = -50.00 \\
  \end{align*}
  \]

- **Conclusion:**
  - Minimum profit at 𝑝 = 0.
  - Maximum profit at 𝑝 = 89. 
  - Relative minimum at 𝑝 = 99.
  - Relative maximum at 𝑝 = 100.

**Recommendation:**
- Produce and sell 89 units for maximum profit of ~111.33 monetary units.

### Piecewise Function Analysis

**Limit Analysis:**
- \(\lim_{𝑞 \to 0^+} f(𝑞) = \lim_{𝑞 \to 0^+} (10 + \frac{100}{𝑞}) = +∞\)
  - **Interpretation:** High price per unit when producing very few units.

- \(\lim_{𝑞 \to +∞} f(𝑞) = \lim_{𝑞 \to +∞} (10 + \frac{200}{𝑞}) = 10\)
  - **Interpretation:** Price per unit approaches 10 €/unit for large number of units.

**Continuity and Differentiability:**
- Discontinuity at 𝑞 = 10:
  - \(\lim_{𝑞 \to 10^-} f(𝑞) = 20\)
  - \(\lim_{𝑞 \to 10^+} f(𝑞) = 30\)
  - **Conclusion:** Function is not continuous or differentiable at 𝑞 = 10.

**Derivative Analysis for 𝑞 < 10:**
- Derivative: \((10 + \frac{100}{𝑞})' = -\frac{100}{𝑞²}\)
- Evaluate at 𝑞 = 5:
  \[ f'(5) = -\frac{100}{25} = -4 \]
  - **Interpretation:** Price per unit decreases by 4 €/unit for an additional unit produced.

**Local Minimum:**
- At 𝑞 = 10:
  - **Observation:** \(f(𝑞)\) takes values above \(f(10) = 20\) for 𝑞 ≠ 10.
  - Only a local minimum because \(f(𝑞) < 20\) for 𝑞 > 20.
```

---

```markdown
## Calculus and Algebra Study Notes

### Profit Function Analysis

#### Profit Function Definition

- The profit function, denoted as \( P(x) \), is calculated as the income function minus the cost function:
  \[
  P(x) = I(x) - C(x) = I(x) - 2x = 
  \begin{cases} 
  4x, & \text{if } x \leq 1 \\
  x^2 - 2x + 5, & \text{if } 1 < x \leq 2 \\
  7 - x, & \text{if } x > 2 
  \end{cases}
  \]

#### Contextual Domain

- The company can produce between 50 and 300 units.
- The domain of \( P(x) \) is \( 0.5 \leq x \leq 3 \) since \( x \) represents hundreds of units.

#### Range of the Profit Function

1. **For \( 0.5 \leq x \leq 1 \):** 
   - \( P(x) = 4x \) is increasing.
   - \( P(0.5) \leq P(x) \leq P(1) \), i.e., \( 2 \leq P(x) \leq 4 \).

2. **For \( 1 < x \leq 2 \):**
   - \( P(x) = x^2 - 2x + 5 \) is increasing.
   - \( 4 < P(x) \leq 5 \).

3. **For \( 2 < x \leq 3 \):**
   - \( P(x) = 7 - x \) is decreasing.
   - \( 4 < P(x) \leq 5 \).

- Therefore, the range of the profit function is \([2, 5]\).

#### Graph of the Function

- The function graph is obtainable using computational tools like Wolfram Alpha, which visualizes \( P(x) \).

#### Continuity and Differentiability

- The three pieces of the profit function are continuous and differentiable.
- Study continuity and differentiability at \( x = 1 \) and \( x = 2 \).

1. **For \( x = 1 \):**
   - Check if \(\lim_{x \to 1^-} P(x) = \lim_{x \to 1^+} P(x) = P(1)\).
   - Also check \(\lim_{x \to 1^-} P'(x) = \lim_{x \to 1^+} P'(x)\).

   - Calculations:
     - \(\lim_{x \to 1^-} 4x = 4\), \(\lim_{x \to 1^-} P'(x) = 4\)
     - \(\lim_{x \to 1^+} x^2 - 2x + 5 = 4\), \(\lim_{x \to 1^+} P'(x) = 2x - 2 = 0\)
     - Thus, \( P(1) = 4 \).

Continuity and differentiability at \( x = 2 \) can similarly be confirmed analytically.
```

---

```markdown
## Calculus and Algebra Study Notes

### Key Concepts

1. **Continuity and Differentiability at Specific Points**
   - **Example 1: At \( x = 1 \)**
     - \( P(x) \) is continuous but non-differentiable.
   - **Example 2: At \( x = 2 \)**
     - To check for continuity:
       \[
       \lim_{x \to 2^-} P(x) = \lim_{x \to 2^-} (x^2 - 2x + 5) = 5, \quad \lim_{x \to 2^+} (7-x) = 5
       \]
       - \( P(2) = 5 \)
     - To check for differentiability:
       \[
       \lim_{x \to 2^-} P'(x) = \lim_{x \to 2^-} (2x - 2) = 2, \quad \lim_{x \to 2^+} (-1) = -1
       \]
     - **Conclusion:** \( P(x) \) is continuous but non-differentiable at \( x = 2 \).

2. **Identifying Maximum Profit**
   - The maximum profits occur at \( x = 2 \).
   - Increasing and decreasing behavior indicates a maximum at \( x = 2 \).

3. **Classification Using Hessian Matrix**
   - Study the sign of the leading principal minors (LPM) to determine definiteness:
     - First LPM: \( -\frac{3}{2} \), **Negative**
     - Second LPM: \( \frac{223}{72} \), **Positive**
     - Third LPM: \( -\frac{15}{2} \), **Negative**
     - Fourth LPM: \( \det(\mathcal{H}f(P)) = 9 \), **Positive**
   - **Conclusion:** Hessian matrix is negative definite, indicating \( P \) is a local maximum of \( f \).

4. **Analyzing Stationary Points**
   - **Gradient and Stationary Points:**
     \[
     \nabla f(x, y) = (3e^y - 3x^2, 3xe^y - 3e^{3y}) = (0, 0) \Rightarrow \begin{cases} 
     e^y = x^2 \\ 
     x^2 - (e^y)^2 = 0 
     \end{cases}
     \]
     \[
     \Rightarrow e^y = x^2, \quad x = x^4 \Rightarrow x = 1, \ y = 0
     \]
   - **Hessian Matrix at \( P = (1, 0) \):**
     \[
     \mathcal{H}f(P) = \begin{bmatrix} -6 & 3 \\ 3 & -6 \end{bmatrix}, \quad \det(\mathcal{H}f) = 27 > 0
     \]
     - Matrix is negative definite, confirming \( P \) is a local maximum.

5. **Global Maximum Assessment**
   - Compare values \( f(P) = 1 \) and \( f(Q) = 17 \).
   - **Conclusion:** \( P \) is not the global maximum.

```

---

```markdown
# Calculus and Algebra Study Notes

## Profit Function Analysis

### Problem 49

**Profit Function**:  
The profit function \(\Pi(Q_1, Q_2, Q_3)\) is given by:  
\[
\Pi(Q_1, Q_2, Q_3) = 8Q_1 + 8Q_2 + 16Q_3 - (Q_1^2 + 2Q_1Q_2 + 3Q_2^2 + 2Q_1Q_3 + 5Q_3^2 + 7)
\]

**Finding Stationary Points**:
- We find the roots of the gradient vector of the profit function:  
  \[
  \nabla \Pi = (8 - 2Q_1 - 2Q_2 - 2Q_3, 8 - 2Q_1 - 6Q_2, 16 - 2Q_1 - 10Q_3) = (0, 0, 0)
  \]

- Solving the system:
  \[
  \begin{cases}
  Q_1 + Q_2 + Q_3 = 4 \\
  Q_1 + 3Q_2 = 4 \\
  Q_1 + 5Q_3 = 8
  \end{cases}
  \]

  By Gaussian elimination, the solution is:
  \[
  Q_1 = \frac{16}{7}, \quad Q_2 = \frac{4}{7}, \quad Q_3 = \frac{8}{7}
  \]

**Classifying Stationary Point**:
- Hessian matrix, \(\mathcal{H}\Pi\), is:
  \[
  \mathcal{H}\Pi = 
  \begin{bmatrix}
  -2 & -2 & -2 \\
  -2 & -6 & 0 \\
  -2 & 0 & -10
  \end{bmatrix}
  \]

- Leading principle minors (LPM):
  - LPM of order 1: \(-2\) (negative)
  - LPM of order 2: \(8\) (positive)
  - LPM of order 3: \(-56\) (negative)

- Conclusion: The Hessian matrix is negative definite, indicating that \(P\) is a maximum (global maximum).

**Maximum Profit**:  
The maximum profit is \(\Pi(P) = \frac{95}{7} \approx 13.571\) thousand euros.

### Problem 50

**Reformulating for \(\pi_1\) and \(\pi_2\)**:
- Express \(p_1\) and \(p_2\) in terms of \(q_1\) and \(q_2\):
  \[
  q_1 = 14 - \frac{1}{4}p_1 \Rightarrow p_1 = 56 - 4q_1
  \]
  \[
  q_2 = 24.5 - \frac{1}{2}p_2 \Rightarrow p_2 = 49 - 2q_2
  \]

**Profit Function**:
- \(\Pi(q_1, q_2)\) is:
  \[
  \Pi(q_1, q_2) = p_1q_1 + p_2q_2 - (q_1^2 + 5q_1q_2 + q_2^2) 
  \]
  \[
  = (56 - 4q_1)q_1 + (49 - 2q_2)q_2 - q_1^2 - 5q_1q_2 - q_2^2 
  \]
  \[
  = -5q_1^2 - 5q_1q_2 - 3q_2^2 + 56q_1 + 49q_2
  \]

**Finding Maximum Profit**:
- Stationary points are found by setting the gradient vector to zero:
  \[
  \nabla \Pi(q_1, q_2) = (-10q_1 - 5q_2 + 56, -5q_1 - 6q_2 + 49) = 0
  \]

- Solving:
  \[
  \begin{cases}
  10q_1 + 5q_2 = 56 \\
  5q_1 + 6q_2 = 49 
  \end{cases}
  \]

- Solutions:
  \[
  q_1 = \frac{13}{5}, \quad q_2 = 6
  \]

**Classifying Stationary Points**:
- Hessian matrix at \((\frac{13}{5}, 6)\):
  \[
  \mathcal{H}\Pi(q_1, q_2) = 
  \begin{bmatrix}
  -10 & -5 \\
  -5 & -6
  \end{bmatrix}
  \]
- Conclusion: The Hessian is negative definite, hence it is a maximum.
```

---

```markdown
## Core Concepts and Explanations

### Profit Maximization

- **Stationary Point and Profit Maximization**: 
  - The stationary point that maximizes the profit for the company is \((q_1,q_2) = \left(\frac{13}{5}, 6\right)\).
  - The Hessian matrix being negative definite indicates that this is the global maximum.

### Pricing Formulas

- **Pricing Formulas**:
  - \( p_1 = 56 - 4q_1 = 56 - \frac{52}{5} = 45.6 \) thousand euros per liter
  - \( p_2 = 49 - 2q_2 = 49 - 12 = 37 \) thousand euros per liter

### Maximum Profit Calculation

- **Maximum Profit**:
  - The profit function \(\Pi(q_1, q_2)\) is given by:
  \[
  \Pi(q_1, q_2) = -5q_1^2 - 5q_1q_2 - 3q_2^2 + 56q_1 + 49q_2
  \]
  - The maximum profit is \(\Pi\left(\frac{13}{5}, 6\right) = 219.8\) thousand euros.

## Benefit Function for Units Supplied

### Defining the Benefit Function

- **Benefit Function** \(B\):
  \[
  B(u_d, u_i) = (p_du_d + p_iu_i) - 10(u_d + u_i)
  = (60 - \frac{u_d}{5} + \frac{u_i}{20})u_d + (50 - \frac{u_i}{10} + \frac{u_d}{20})u_i - 10(u_d + u_i)
  = -\frac{u_d^2}{5} - \frac{u_i^2}{10} + \frac{u_du_i}{10} + 50u_d + 40u_i
  \]

### Finding Optimum Values

- **Gradient and Stationary Points**:
  - The gradient \(\nabla B(u_d, u_i) = (0, 0)\) leads to:
  \[
  \begin{align*}
  -\frac{2u_d}{5} + \frac{u_i}{10} + 50 &= 0 \\
  -\frac{u_i}{5} + \frac{u_d}{10} + 40 &= 0
  \end{align*}
  \]
  - Solving, we find: \(u_d = 200\), \(u_i = 300\)

### Hessian Matrix and Classification

- **Hessian Matrix** \(\mathcal{H}B(u_d, u_i)\):
  \[
  \mathcal{H}B = 
  \begin{bmatrix}
  -\frac{2}{5} & \frac{1}{10} \\
  \frac{1}{10} & -\frac{1}{5}
  \end{bmatrix}
  \]
  - It is negative definite (\(h_{B_{11}} = -\frac{2}{5} < 0\) and \(|\mathcal{H}B| = \frac{7}{100} > 0\)). 

- **Conclusion**: Maximum benefit when 200 units are sold domestically and 300 internationally.

### Additional Insights

- **Unit Selling Prices**:
  - Domestic: \(p_d = 35\) thousand euros
  - International: \(p_i = 30\) thousand euros

- **Final Benefit Calculation**:
  - \(B(200, 300) = 11,000\) thousand euros, or 11 million euros.
```

---

```markdown
# Calculus and Algebra

## Optimal Profit Calculation for Flipflops

### Profit Function

The profit, denoted as \( \Pi \), is calculated in terms of the number of flipflops offered in different stores:

\[ \Pi(f_d, f_s) = (p_d f_d + p_s f_s) - 6(f_d + f_s) \]

Rewriting in simplified terms:

\[ \Pi(f_d, f_s) = (100 - f_d)f_d + (80 - f_s)f_s - 6(f_d + f_s) = -f_d^2 - f_s^2 + 94f_d + 74f_s \]

### Finding Optimum Values

To find the stationary points where the profit is maximized, we set the gradient of \(\Pi\) to zero:

\[ \nabla \Pi(f_d, f_s) = (-2f_d + 94, -2f_s + 74) = (0, 0) \]

Solving this system of equations gives:

- \( f_d = 47 \)
- \( f_s = 37 \)

### Classification of Stationary Points

We classify the stationary point using the Hessian matrix:

\[ 
\mathcal{H} \Pi = 
\begin{pmatrix}
    \frac{\partial^2 \Pi}{\partial f_d^2} & \frac{\partial^2 \Pi}{\partial f_d \partial f_s} \\
    \frac{\partial^2 \Pi}{\partial f_s \partial f_d} & \frac{\partial^2 \Pi}{\partial f_s^2}
\end{pmatrix}
=
\begin{pmatrix}
    -2 & 0 \\
    0 & -2
\end{pmatrix}
\]

The Hessian is negative definite since \(\mathcal{H}_{11} = -2 < 0\) and \(|\mathcal{H}| = 4 > 0\). Therefore, the maximum profit is achieved at \(f_d = 47\), \(f_s = 37\).

### Profit and Prices

- Selling price at the downtown store: \( p_d = 100 - 47 = 53 \) euros
- Selling price at the seashore store: \( p_s = 80 - 37 = 43 \) euros
- Maximum daily profit: \( \Pi(47, 37) = -2209 - 1369 + 4418 + 2738 = 3,578 \) euros.

### Boundary and Continuity Checks

Although not specifically required, checking the function's boundary and continuity confirms no discontinuities or points of non-differentiability within the domain:

- For \( f_d = 0 \), \( f_d = 100 \),
  
  \[
  \Pi(0, f_s) = \Pi(100, f_s) = -f_s^2 + 74f_s
  \]

  Maximum achieved at \( f_s = 37 \). Resulting profit = 1,369 euros.

- For \( f_s = 0 \), \( f_s = 80 \),
  
  \[
  \Pi(f_d, 0) = \Pi(f_d, 80) = -f_d^2 + 94f_d
  \]

  Maximum achieved at \( f_d = 47 \). Resulting profit = 2,209 euros.

As both profits are less than the calculated maximum of 3,578 euros, this confirms the correct maximum profit calculation.
```

---

```markdown
# Calculus and Algebra

## Profit and Optimization

### Profit Function
The profit of a company, denoted as \( \Pi(K, L) \), in million euros, is calculated as:

\[
\Pi(K, L) = 2Q(K, L) - C(K, L) = 12K^{\frac{1}{3}}L^{\frac{1}{2}} - 4K - 3L
\]

where \( K \) and \( L \) represent capital and labor investments respectively.

### Finding Stationary Points
To find the optimum values of \( K \) and \( L \), we start by identifying the stationary points where \( \nabla\Pi(K, L) = 0 \):

\[
\nabla\Pi(K, L) = \left(4L^{\frac{1}{2}}K^{-\frac{1}{3}} - 4, 6K^{\frac{1}{3}}L^{-\frac{1}{2}} - 3\right) = (0,0)
\]

This system of equations simplifies to:

\[
\begin{cases}
L^{\frac{1}{2}} = K^{\frac{2}{3}} \\
K^{\frac{1}{3}} = 2 \\
\end{cases}
\]

Solving gives us:

\[
\begin{cases}
L = 16 \\
K = 8 \\
\end{cases}
\]

### Classification Using the Hessian Matrix
The Hessian matrix \( \mathcal{H}\Pi(K, L) \) is used to classify the stationary point:

\[
\mathcal{H}\Pi(K, L) = \begin{pmatrix} 
- \frac{8L^{\frac{1}{2}}}{3K^{\frac{5}{3}}} & \frac{2L^{\frac{1}{2}}}{K^{\frac{2}{3}}} \\ 
\frac{2L^{\frac{1}{2}}}{K^{\frac{2}{3}}} & -3K^{\frac{1}{3}}L^{-\frac{3}{2}} 
\end{pmatrix}
\]

Evaluating at \( K = 8 \) and \( L = 16 \), we obtain:

\[
\mathcal{H}\Pi(8, 16) = \begin{pmatrix} 
-\frac{1}{3} & \frac{1}{8} \\ 
\frac{1}{8} & -\frac{3}{32} 
\end{pmatrix}
\]

The Hessian is negative definite because:

1. \( h_{11}(8, 16) = -\frac{1}{3} < 0 \)
2. \( |\mathcal{H}\Pi(8, 16)| = \frac{1}{32} - \frac{1}{64} = \frac{1}{64} > 0 \)

### Conclusion
Thus, the maximum profit is achieved when 8 million euros are invested in capital and 16 million euros are invested in labor. The total profit at these values is:

\[
\Pi(8, 16) = 96 - 32 - 48 = 16 \text{ million euros}
\]

The ROI is approximately 66.67%.

## Stationary Points in Other Contexts

### Example Analysis
1. **Stationary Points**:
   - Determined by the condition \( \nabla f(x, y) = 0 \), given as \( (2(x-2), 4y^3) = (0, 0) \).
   - Solutions: \( x = 2 \) and \( y = 0 \), so the stationary point is \( (2, 0) \).

2. **Hessian Matrix**:
   - For the function \( f(x, y) \), the Hessian matrix is:

   \[
   \mathcal{H}f(x, y) = \begin{pmatrix} 
   2 & 0 \\ 
   0 & 12y^2 
   \end{pmatrix} \Rightarrow \mathcal{H}f(2, 0) = \begin{pmatrix} 
   2 & 0 \\ 
   0 & 0 
   \end{pmatrix}
   \]

   - The top-left value is positive and the determinant is zero \( | \mathcal{H}f(2, 0) | = 0 \), indicating a positive semidefinite matrix.
   - This suggests the stationary point is not a maximum, but further methods are required for proper classification.
```

---

```markdown
# Calculus and Algebra Study Notes

### Surface Plot and Level Curves

- **Objective**: Plot the surface \( z = f(x, y) \) and its level curves.
- Tool: Utilizing Wolfram Alpha for visualization.

#### Visualization Description

- 3D plot and contour plot are displayed.
- Observation: The surface is almost flat around the stationary point (blue zone), with a large area around \((2, 0)\) having a similar level.

### Minimum Values Insight

- **Potential Function Insight**: 
  - \( f(x, y) \geq 0 \) (sum of two powers of even degree).
  - \( f(2,0) = 0 \) indicates \((2,0)\) is a global minimum of \( f \).

### Problem 55

#### a) Tangent Plane at \( P \)
- **Function and Derivatives**:
  - \( f(P) = -\frac{3}{2} \)
  - \( \nabla f(x, y) = (6x, -3e^y) \)
  - \( \nabla f(P) = (3\sqrt{2}, -3) \)

- **Tangent Plane Equation**:
  - \( T(x, y) = -\frac{3}{2} + 3\sqrt{2} \left(x - \frac{1}{\sqrt{2}}\right) - 3y \)

#### b) Second Order Taylor Approximation
- **Computation**:
  - Hessian \( Hf = \begin{pmatrix} 6 & 0 \\ 0 & -3e^y \end{pmatrix} \)
  - \( Hf(P) = \begin{pmatrix} 6 & 0 \\ 0 & -3 \end{pmatrix} \)

- **Taylor Approximation**:
  - \( T(x, y) + \frac{1}{2} \begin{pmatrix} (x - \frac{1}{\sqrt{2}}) \\ y \end{pmatrix}^T \begin{pmatrix} 6 & 0 \\ 0 & -3 \end{pmatrix} \begin{pmatrix} (x - \frac{1}{\sqrt{2}}) \\ y \end{pmatrix} \)
  - Result: \( T(x, y) + 3 \left( x - \frac{1}{\sqrt{2}} \right)^2 - \frac{3}{2}y^2 \)

#### c) Behavior of \( f - T(x, y) \)
- **Local Behavior**:
  - \( f - T(x, y) \) behaves like a hyperbolic paraboloid.
  - \( f(x, y) \) is above the tangent plane for \( x \) near \( 1/\sqrt{2} \) (\( y = 0 \)).
  - \( f(x, y) \) is under the tangent plane for \( x \) near zero (\( y = 1/\sqrt{2} \)).

### Graphical Analysis

- **Hyperbolic Paraboloid**:
  - Depicted in the given 3D graph.
  - Showcases behavior relative to tangent plane in different \( x \) regions.
```
