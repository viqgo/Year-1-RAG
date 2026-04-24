# Unit 4. Applied Problems 02 with solutions

```markdown
# Unit 4: Introduction to Multivariable Calculus

## The Cobb-Douglas Function

In economic modeling, a crucial two-variable function often used to model production processes is the Cobb-Douglas function:

\[ f(x, y) = Ax^a y^b \]

- **Where:**
  - \( A > 0 \), \( a > 0 \), and \( b > 0 \) are constants (parameters of the model).
  - The function's domain: \( D(f) = [0, +\infty) \times [0, +\infty) \).

### Interpretation of \( f(x, y) \)

1. **Production Function:**
   - Represents the **number of units produced**.
   - Often denoted \( Q(x, y) \).
   - \( A \) is called the **total factor productivity**.

2. **Utility Function:**
   - Represents the **economic utility** of input factors \( x \) and \( y \).
   - Denoted \( u(x, y) \).
   - Typically defined with \( A = 1 \).

### Application in Models of Production

- **Input Factors:**
  - \( x \): Capital (assets used as means of production), usually denoted as \( K \).
  - \( y \): Labor (measured in labor time), typically denoted as \( L \).

- **Output Elasticities:**
  - Parameters \( a \) and \( b \) are the respective **output elasticities**, indicating the nature of the input factors and available technology.

### Historical Context

- First applied to economic problems by **Knut Wicksell (1851–1926)** in the 1890s.
- Used to study Swedish agricultural output.

[Further Reading](https://doi.org/10.1080/00708852.1971.10418884)

---
```

---

```markdown
# Calculus and Algebra

## Cobb-Douglas Function

The Cobb-Douglas function is named after Charles W. Cobb and Paul H. Douglas, who applied it in 1927 for estimating production functions.

### Problem Questions

1. **Range of the Cobb-Douglas Function**
   - Function: \( f(x, y) = A x^a y^b \)
   - Interpretation: Analyze how the function acts within the context of a production function.

2. **Plotting Cobb-Douglas Functions**
   - Utilize tools like Wolfram Alpha or Academo 3D Surface Plotter to visualize:
     - \( g(x, y) = \frac{1}{2}\sqrt{xy} \)
     - \( h(x, y) = x^2 \sqrt{y} \)

3. **Roles of Exponents \(a\) and \(b\)**
   - Evaluate:
     - \( \lim_{a \to 0^+} f(x, y) \)
     - \( \lim_{b \to 0^+} f(x, y) \)
   - Interpretation: Understand how variations in \(a\) and \(b\) affect the function when it's a production function.

4. **Scaling of Input Factors**
   - Scaling Condition: Determine when multiplying both \(x\) and \(y\) by a factor \(c\) results in scaling the output by the same factor.
   - **Condition:** Requires \(a + b = 1\) for constant returns to scale.

5. **GDP Model Using Cobb-Douglas Function**
   - Model: \( Q(K, L) = \sqrt{KL} \), where \(K\) is capital and \(L\) is labour.
   - Tasks:
     - Classify the level curves of \( Q(K, L) \) as conic sections.
     - Create a contour plot for \( Q(K, L) \) over the range \((K, L) \in [0,10] \times [0,10]\) with level curves at levels 0, 1, 2, and 3.
```

---

```markdown
## Problem Answers

1. **Production Level Range**  
   \( R(f) = [0, +\infty) \). We cannot have negative production levels.

2. **Graphs Using Wolfram Alpha**  
   a) ![3D Graph A](graph-a-placeholder)  
   b) ![3D Graph B](graph-b-placeholder)

3. **Limits and Production Rates**  
   a)  
   \[
   \lim_{a \to 0^+} f(x, y) = \lim_{a \to 0^+} Ax^a y^b = Ax^0 y^b = Ay^b.  
   \lim_{b \to 0^+} f(x, y) = \lim_{b \to 0^+} Ax^a y^b = Ax^a y^0 = Ax^a.
   \]

   b) **Explanation**  
   - When \( a \) is very low, the input factor \( x \) has a very low effect on the rate of change of the production.
   - When \( b \) is very low, the input factor \( y \) has a very low effect on the rate of change of the production.

4. **Function and Returns to Scale**  
   \[
   f(cx, cy) = A(cx)^a (cy)^b = A c^a x^a c^b y^b = c^{a+b} (Ax^a y^b) = c^{a+b} f(x, y).
   \]  
   Therefore, we get \( f(cx, cy) = cf(x, y) \) (constant returns to scale) when \( a + b = 1 \).

5. **Level Curve Analysis**  
   a) The level curve of level \( m \) of \( Q(K, L) \) is given by \( \frac{K}{L} = m \Rightarrow KL = m^2 \Rightarrow KL - m^2 = 0 \).

   - Since the matrix defining the quadratic part is  
     \[
     \begin{pmatrix} 0 & \frac{1}{2} \\ \frac{1}{2} & 0 \end{pmatrix},
     \]
     whose determinant is negative (in fact, it is equal to \(-\frac{1}{4}\)), the level curve of level \( m \) is a hyperbola.
```

---

```markdown
### Calculus and Algebra Study Notes

#### Graph Analysis

- The graph provided shows three curves, each representing the function behavior for different values of \(\sqrt{KL}\).

- **Axes:**
  - **Horizontal (x-axis):** Represents the variable \( K \).
  - **Vertical (y-axis):** Represents the variable \( L \).

- **Curves:**
  - **Curve 1 (\(\sqrt{KL} = 1\)):** Plotted with a blue line.
  - **Curve 2 (\(\sqrt{KL} = 2\)):** Plotted with an orange line.
  - **Curve 3 (\(\sqrt{KL} = 3\)):** Plotted with a green line.

- **Behavior:**
  - All curves show a decreasing trend as \( K \) increases.
  - The initial values of \( L \) are higher for larger \(\sqrt{KL}\) values.
  - The curves flatten out as \( K \) increases, suggesting a leveling off or asymptotic behavior.

#### Example Usage

- The graph can be used to understand how changes in \( K \) affect \( L \) for different scaling conditions defined by \(\sqrt{KL}\).

- This type of analysis could be applied to economic models where \( K \) and \( L \) represent different inputs or factors, and \(\sqrt{KL}\) acts as a constant product constraint influencing both.

#### Computational Tools

- The calculation and graphing software such as Wolfram Alpha can be used to perform similar analyses and generate plots to visualize relationships between variables.
```
