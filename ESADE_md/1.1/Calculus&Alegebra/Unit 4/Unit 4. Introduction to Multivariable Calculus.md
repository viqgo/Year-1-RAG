# Unit 4. Introduction to Multivariable Calculus

```markdown
# Calculus and Algebra

## Unit 4: Introduction to Multivariable Calculus

### Core Concepts and Explanations

Multivariable calculus extends the principles of calculus to functions of more than one variable. This unit focuses on introducing these concepts and their applications.

### Definitions

- **Function of Multiple Variables**: A function that has two or more input variables. Notated as \( f(x, y, z, \ldots) \), where \( x, y, z, \ldots \) are variables.

- **Partial Derivative**: Represents the derivative of a function with respect to one variable while keeping other variables constant. Denoted by \( \frac{\partial f}{\partial x} \).

- **Gradient**: A vector containing all the partial derivatives of a function. Indicates the direction of the steepest ascent of the function.

### Formulas and Their Meaning

1. **Partial Derivative Notation**:
   \[
   \frac{\partial f}{\partial x}
   \]
   - This calculates the rate at which function \( f \) changes as variable \( x \) changes, with other variables held constant.

2. **Gradient**:
   \[
   \nabla f = \left( \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \ldots, \frac{\partial f}{\partial x_n} \right)
   \]
   - A vector of partial derivatives that points in the direction of the greatest rate of increase of the function.

### Examples

**Example 1: Partial Derivative**

Given a function \( f(x, y) = x^2y + y^3 \), calculate the partial derivative with respect to \( x \):

- \[
  \frac{\partial f}{\partial x} = 2xy
  \]

**Example 2: Gradient**

For function \( f(x, y) = 3x^2 + 2y^2 \), find the gradient:

- \[
  \nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = \left( 6x, 4y \right)
  \]

### Key Arguments or Reasoning

- Understanding how to compute and apply partial derivatives and gradients is crucial for solving optimization problems in multiple dimensions.
- The gradient not only gives the direction of steepest increase but is also perpendicular to level curves (or surfaces) of the function.

### Detailed Descriptions of Graphs, Charts, or Diagrams

No specific graphs, charts, or diagrams provided. However, visualizing:

- **Level Curves or Surfaces**: Contours that represent points of equal function value, useful for visualizing multivariable functions.
- **Gradient**: Arrows pointing perpendicular to level curves indicating direction of maximum increase.

_For further exploration, consider graphical tools and software for plotting multivariable functions and their level curves._
```

---

```markdown
# Contents

## 01. Functions on \(\mathbb{R}\)

- **Recap of functions on 1 variable**: Review the basic properties and behaviors of single-variable functions.
- **The Epsilon-Delta approach to limits**: Understand limits using the formal epsilon-delta definition to ensure precision and rigor in calculus.
- **L'Hôpital's rule for limits**: Apply L'Hôpital's Rule to solve indeterminate forms like \( \frac{0}{0} \) or \( \frac{\infty}{\infty} \).
- **Continuity**: Define and identify points of continuity and discontinuity in functions.
- **Differentiation**: Explore the derivative as a measure of how a function changes as its input changes, including rules and techniques.
- **Taylor polynomials**: Approximate functions using Taylor series for easier computation and understanding of function behavior.

## 02. Functions on \(\mathbb{R}^n\)

- **Basic concepts**: Extend the understanding of functions from \(\mathbb{R}\) to higher dimensions (\(\mathbb{R}^n\)).
- **Level curves and geometric interpretation**: Visualize functions of two variables using level curves and relate them to geometric structures.
- **First and second-order derivatives in \(\mathbb{R}^n\)**: Analyze the behavior of multivariable functions through gradients, Hessians, and their applications.

## 03. Unconstrained Optimization

- **Unconstrained optimization of one-variable functions**: Tackle optimization problems without constraints on single-variable functions, utilizing derivatives.
- **Unconstrained optimization of \(n\)-variable functions**: Extend optimization techniques to multiple variables and explore methods for finding extrema.
- **Taylor approximations, Quadratic forms, and Geometric interpretation**: Use Taylor approximations for local analysis of functions and understand optimization through quadratic forms and visual representation.

> **Do Good. Do Better.**
```

---

```markdown
# 01 Functions on ℝ

## Introduction to Functions on Real Numbers

Functions defined on the set of real numbers (ℝ) are fundamental in calculus and real analysis. When we consider functions on ℝ, it means that both the input and the output are real numbers.

- **Functions in ℝⁿ**: Typically, functions can exist in higher dimensions, ℝⁿ, where `n` represents the number of dimensions. However, for functions on ℝ, we are simplifying to `n = 1`, meaning we are dealing with single-variable functions.

### Basic Concept

- **Definition**: A function `f(x)` on ℝ is a rule that assigns a real number `f(x)` to each real number `x`.
- **Examples**: Common examples include linear functions like `f(x) = mx + b`, quadratic functions like `f(x) = ax² + bx + c`, and more complex functions such as trigonometric functions `f(x) = sin(x)` or exponential functions `f(x) = e^x`.

## Notable Mathematicians in Functions and Calculus

### Images

1. **Isaac Newton (1643-1727)**
2. **Gottfried Wilhelm Leibniz (1646-1716)**

- Both contributed significantly to the development of calculus, which relies heavily on the concept of functions on ℝ.

## Key Takeaway

- **Simplicity**: Functions on ℝ, when seen as functions on ℝⁿ with `n = 1`, are a fundamental starting point. They form the basis for understanding more complex multi-variable functions and are essential for further study in mathematical analysis.

---

"Do Good. Do Better."
```

---

```markdown
# 01. Functions on ℝ. Recap

## Definitions

- **Function** \( f(x) \)
  - A function \( f(x) \) of a real variable \( x \in \mathbb{R} \) is a mathematical rule that assigns a unique real number \( y = f(x) \) to all or some real numbers \( x \).
  - **Representation:** "A function \( f(x) \) that takes values from \( A \subseteq \mathbb{R} \), such that the result is in \( B \subseteq \mathbb{R} \)" 
    - Represented by \( f: A \rightarrow B \) or, generally, \( f: \mathbb{R} \rightarrow \mathbb{R} \).

![Function Diagram](https://link-to-image.png)  
*Diagram showing the process: \( x \) as input, \( f \) as processing, and \( f(x) \) as output.*

- **Image of \( x \)**
  - Where defined, \( y \) is called the image of \( x \).

- **Graph of a Function**
  - The graph of a function \( f(x) \) is the curve in the \( (x, y) \) plane formed by the set of points \( (x, f(x)) \).
  - **Graphing Tips:**
    - To draw the graph of any function, you can create a table of values.
    - Be cautious: the choice of values can be misleading.

---
```

---

```markdown
# 01. Functions on ℝ Recap

## Example: Plot \( f(x) = x^3 - 4x \)

### Core Concepts and Explanations

- **Function Plotting:** Understanding the behavior of mathematical functions by graphically representing them on a coordinate system.

- **Polynomial Function:** This function is a polynomial of degree 3, specifically in the form \( f(x) = ax^3 + bx^2 + cx + d \).
  - Here, \( a = 1 \), \( b = 0 \), \( c = -4 \), and \( d = 0 \).

### Formula and Interpretation

- **Function:** \( f(x) = x^3 - 4x \)

- **Behavior Analysis:**
  - **Roots:** The function crosses the x-axis where \( f(x) = 0 \). For this specific function, \( f(x) = x(x^2 - 4) = 0 \) yields roots at \( x = 0, \pm2 \).
  - **Symmetry:** The function has odd symmetry (symmetric about the origin).

### Key Characteristics

- **Critical Points and Derivatives:**
  - Determining the critical points involves finding the derivative \( f'(x) = 3x^2 - 4 \) and setting it to zero.
  - Critical points occur at \( x = \pm\sqrt{\frac{4}{3}} \).

- **Behavior:**
  - **Inflection Point:** Changes in concavity occur where \( f''(x) = 6x = 0 \), i.e., at \( x = 0 \).
  - **Asymptotic Behavior:** No asymptotes for polynomials.

### Graph Description

- **Axes:**
  - **Horizontal (x-axis):** Values where the function is evaluated.
  - **Vertical (y-axis):** Values of the function \( f(x) \).

- **Curve Characteristics:**
  - The curve passes through the origin (0, 0), dips down and peaks up between and beyond the roots (-2, 0, and 2).

- **Graphical Features:**
  - **Dashed Lines:** Indicate reference lines or guides, possibly symmetry or grid lines.
  - **Solid Line (Blue):** Represents the function itself.

The plot visually illustrates the function’s behavior across the real numbers, demonstrating its increase and decrease around critical points and crossing points at specific roots.
```

---

```markdown
# 01. Functions on ℝ. Recap

## Definitions

- **Domain** of a function \( f(x) \), denoted as \( D(f) \), is the set of real numbers \( x \) for which the function is mathematically defined.
  - Formula: \( D(f) = \{ x \in \mathbb{R} \mid \exists f(x) \} \)
  - **Note:** Be aware of the **contextual domain**!

- **Range** of a function \( f(x) \), denoted as \( R(f) \), is the set of all images of \( D(f) \).
  - Formula: \( R(f) = \{ y \in \mathbb{R} \mid y = f(x) \text{ for } x \in D(f) \} \)
  - **Note:** Be aware of the **contextual range**!

## Diagram Description

- The graph illustrates the function \( f(x) \) plotted on a coordinate plane.
- \( D(f) \): The domain, shown on the x-axis, represents the input values where \( f(x) \) is defined.
- \( R(f) \): The range, shown along the vertical axis (y-axis), represents the resulting output values from \( f(x) \).
- Dashed lines indicate the extent of both the domain and range within their respective axes.
- The curve \( f(x) \) visually demonstrates how input values map to output values within defined domain and range limits.

_Remember to consider the **contextual** implications of both domain and range when analyzing functions._
```

---

```markdown
# Functions on ℝ: Recap

## Definitions

A function \( f: \mathbb{R} \rightarrow \mathbb{R} \) is said to be:

### Increasing on a Given Interval \( I \)

- **Increasing:** For all \( x, y \in I \), if \( x < y \) then \( f(x) \leq f(y) \).
- **Strictly Increasing:** For all \( x, y \in I \), if \( x < y \) then \( f(x) < f(y) \).

### Decreasing on a Given Interval \( I \)

- **Decreasing:** For all \( x, y \in I \), if \( x < y \) then \( f(x) \geq f(y) \).
- **Strictly Decreasing:** For all \( x, y \in I \), if \( x < y \) then \( f(x) > f(y) \).

### Increasing at a Point \( x = x_0 \)

A function \( f(x) \) is said to be (strictly) increasing at \( x = x_0 \) if there exists an interval \( I \) (possibly very small) centered at \( x_0 \) such that \( f(x) \) is (strictly) increasing at \( I \).

- **Equivalently:** There exists \( \delta > 0 \) such that \( f(x) \) is (strictly) increasing on \( (x_0 - \delta, x_0 + \delta) \).

  - **Note:** An interval is an open ball in \( \mathbb{R}^n \), when \( n = 1 \).

### Decreasing at a Point \( x = x_0 \)

A function \( f(x) \) is said to be (strictly) decreasing at \( x = x_0 \) if there exists \( \delta > 0 \) such that \( f(x) \) is (strictly) decreasing on \( (x_0 - \delta, x_0 + \delta) \).
```

---

```markdown
# 01. Functions on ℝ. Limits

## Definitions: Lateral Limits

- **Limit of a function from the left**  
  We say that the **limit of a function** \( f: \mathbb{R} \rightarrow \mathbb{R} \) when \( x \) approaches \( a \) from the left is equal to \( l \in \mathbb{R} \),  
  \[
  \lim_{x \to a^-} f(x) = l
  \]  
  if \(\forall \epsilon > 0, \exists \delta > 0 | 0 < a - x < \delta \Rightarrow |f(x) - l| < \epsilon\).

  - **Interpretation:** Roughly speaking, "I can get as close to \( l \) as I want to, by taking values for \( x \) close enough to \( a \) but lower than \( a \)."

- **Extension to Infinity**  
  We can extend the definition to \( l = +\infty \) and to \( l = -\infty \):
  - \[
    \lim_{x \to a^-} f(x) = +\infty \iff \forall \epsilon > 0, \exists \delta > 0 | 0 < a - x < \delta \Rightarrow f(x) > \epsilon
    \]
  - \[
    \lim_{x \to a^-} f(x) = -\infty \iff \forall \epsilon > 0, \exists \delta > 0 | 0 < a - x < \delta \Rightarrow f(x) < -\epsilon
    \]

- **Limit of a function from the right**  
  We say that the **limit of a function** \( f: \mathbb{R} \rightarrow \mathbb{R} \) when \( x \) approaches \( a \) from the right is equal to \( r \in \mathbb{R} \),  
  \[
  \lim_{x \to a^+} f(x) = r
  \]  
  if \(\forall \epsilon > 0, \exists \delta > 0 | 0 < x - a < \delta \Rightarrow |f(x) - r| < \epsilon\).

  - **Suggestion:** We can extend the definition to \( l = +\infty \) and to \( l = -\infty \) (do it).
```

---

```markdown
# 01. Functions on ℝ. Limits

## Definition

- **Limit Concept**: 
  - When \( \lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L \), we say that the **limit of** \( f \) **when** \( x \) **approaches** \( a \) **is equal to** \( L \).
  - Notation: \( \lim_{x \to a} f(x) = L \)

- **Formal Definition**:
  - \( \forall \epsilon > 0, \exists \delta > 0 \mid 0 < |a - x| < \delta \Rightarrow |f(x) - L| < \epsilon \).

- **Limit Non-Existence**:
  - If the above condition is not met, we say the limit **does not exist**.

## Worth Noting

- \( \lim_{x \to a} f(x) \) explains how \( f(x) \) behaves **as** \( x \) **approaches** \( a \), **not** \( f(a) \).

- **When finding** \( \lim_{x \to a} f(x) \), the value of \( f(a) \) or whether \( f \) is defined at \( a \) **is not considered**.
```

---

```markdown
# 01. Functions on ℝ: Limits

## Properties

If \( \lim_{x \to a} f(x) = l_1 \), \(\lim_{x \to a} g(x) = l_2 \), with \( l_1, l_2 \in \mathbb{R} \), then:

- **Sum of Limits**
  \[
  \lim_{x \to a} (f(x) + g(x)) = l_1 + l_2
  \]
  - This works when \( l_1 = \pm \infty \) as well.

- **Product of Limits**
  \[
  \lim_{x \to a} f(x) \cdot g(x) = l_1 l_2
  \]
  - This works when \( l_1 = \pm \infty \) and/or \( l_2 = \pm \infty \), except when the other limit is zero.

- **Quotient of Limits**
  \[
  \lim_{x \to a} \frac{f(x)}{g(x)} = \frac{l_1}{l_2}, \text{ if } l_2 \neq 0
  \]
  - This works when only \( l_1 \) or \( l_2 \) are equal to \( \pm \infty \).

- **Exponential Limits**
  \[
  \lim_{x \to a} (f(x))^{g(x)} = l_1^{l_2}, \text{ if } l_1 > 0.
  \]

- **Note:** Just to think about it: What happens with \( f \circ g \) and limits?
```

---

```markdown
# 01. Functions on ℝ. Limits

## 🔎 Worth Noting

### Useful Limits

If 

\[
\lim_{x \to a} f(x) = 0, \quad \lim_{x \to a} g(x) = +\infty, \quad \lim_{x \to a} h(x) = k \neq 0,
\]

then:

- **Limit of \( h(x)g(x) \):**

  \[
  \lim_{x \to a} h(x)g(x) = 
  \begin{cases} 
  +\infty & \text{if } k > 1 \\ 
  0 & \text{if } 0 < k < 1 
  \end{cases}
  \]

  (The limit does not exist for negative values of \( k \))

- **Limit of \( g(x)h(x) \):**

  \[
  \lim_{x \to a} g(x)h(x) = 
  \begin{cases} 
  +\infty & \text{if } k > 0 \\ 
  0 & \text{if } k < 0 
  \end{cases}
  \]

- **Limit of \( f(x)^{h(x)} \):**

  \[
  \lim_{x \to a} f(x)^{h(x)} = 
  \begin{cases} 
  0 & \text{if } k > 0 \\ 
  ? & \text{if } k < 0 
  \end{cases}
  \]

  (Watch out for the negative values of \( f(x) \))

- **Limit of \( \frac{g(x)}{h(x)} \):**

  \[
  \lim_{x \to a} \frac{g(x)}{h(x)} = 
  \begin{cases} 
  +\infty & \text{if } k > 0 \\ 
  -\infty & \text{if } k < 0 
  \end{cases}
  \]
  
  But \( \lim_{x \to a} \frac{h(x)}{f(x)} = ? \)

- **Limit of \( \frac{h(x)}{g(x)} \):**

  \[
  \lim_{x \to a} \frac{h(x)}{g(x)} = 0
  \]
```

---

```markdown
# 01. Functions on ℝ. Limits and L'Hôpital's Rules

## Core Concepts and Explanations

### Limits Involving Indeterminate Forms
- The focus is on finding limits of the form:

  \[
  \lim_{{x \to a}} \frac{f(x)}{g(x)} = \frac{\infty}{\infty} \text{ or } \frac{0}{0}
  \]

- These forms are known as indeterminate forms, which often require special techniques to solve.

### L'Hôpital's Rule
- A mathematical rule for finding limits of indeterminate forms using derivatives.

#### Condition
- If:

  \[
  \left| \lim_{{x \to a}} f(x) \right| = \left| \lim_{{x \to a}} g(x) \right| = \infty \text{ (or 0)},
  \]

- Then:

  \[
  \lim_{{x \to a}} \frac{f(x)}{g(x)} = \lim_{{x \to a}} \frac{f'(x)}{g'(x)}
  \]

## Example

### Given
- \(\lim_{{x \to 0}} (e^x - e^{-x}) = 0\) 
- \(\lim_{{x \to 0}} \sin(x) = 0\)

### Using L'Hôpital's Rule: 
1. Apply the rule to:

   \[
   \lim_{{x \to 0}} \frac{e^x - e^{-x}}{\sin(x)} = \lim_{{x \to 0}} \frac{e^x + e^{-x}}{\cos(x)}
   \]

2. The resulting limit is:

   \[
   = 2
   \]

- **Note:** Calculating derivatives is part of the process:  
  "WAIT! Derivative? Just hold on."

## Historical Context
- How a rich, noble person from the XVII century could gain recognition in mathematics:
  - Study mathematics rigorously.
  - Publish accessible notes on mathematical concepts.
  - Gain popularity, despite traditionalists' criticism.

---

This guide provides an overview of L'Hôpital's Rule, conditions under which it can be applied, and an example demonstrating its use. Additionally, it offers a humorous anecdote about historical figures in mathematics.
```

---

```markdown
## 01. Functions on ℝ. Asymptotes

### Definition

- A given function \( f : \mathbb{R} \rightarrow \mathbb{R} \) has a **horizontal asymptote** at \( y = a \in \mathbb{R} \) if:

  \[
  \lim_{x \to +\infty} f(x) = a
  \]

  or 

  \[
  \lim_{x \to -\infty} f(x) = a
  \]

- A given function \( f : \mathbb{R} \rightarrow \mathbb{R} \) has a **vertical asymptote** at \( x = a \in \mathbb{R} \) if:

  \[
  \lim_{x \to a^-} f(x) = \pm\infty
  \]

  or 

  \[
  \lim_{x \to a^+} f(x) = \pm\infty.
  \]

### Diagram Description

- **Graphical Representation**: The diagram shows a function with variations suggesting it has horizontal and vertical asymptotes. The vertical asymptotes are indicated by dashed vertical lines where the function values approach infinity. Horizontal dashed lines show where the function levels off, indicating horizontal asymptotes.

```

---

```markdown
# 01. Functions on ℝ: Continuity

## Definition

- A function \( f: \mathbb{R} \rightarrow \mathbb{R} \) is **continuous at \( x = a \)**, for a given \( a \in D(f) \), if the following 2 conditions hold:
  - \( \lim_{x \to a} f(x) \) exists
  - \( f(a) = \lim_{x \to a} f(x) \)

- \( f: \mathbb{R} \rightarrow \mathbb{R} \) is **continuous at an interval \( I \)** if \( f(x) \) is continuous at \( x = a \), \( \forall a \in I \).

- If \( f: \mathbb{R} \rightarrow \mathbb{R} \) is not continuous at \( x = a \), it will be said that it is **discontinuous at \( x = a \)**.

### Causes of Discontinuity

- **First condition is not met (jump discontinuity) at \( x = a \)** if 

  \( l_1 = \lim_{x \to a^-} f(x) \neq \lim_{x \to a^+} f(x) = l_2 \) 

  or **infinite discontinuity** if either lateral limit when \( x \to a \) is \( \pm\infty \)

- **Second condition is not met (removable discontinuity) at \( x = a \)**

```

---

```markdown
# 01. Functions on ℝ. Continuity

## Example

- **Identify the points of discontinuity of \( f(x) \)**
- **Classify them**

## Graph Analysis

The graph of the function \( f(x) \) is provided on the right. The areas of interest include:

- A horizontal segment corresponding to part of the function \( f(x) = 1 \) from \( x < 0 \).
- A distinct break where the graph jumps vertically at \( x = 0 \), indicating a potential discontinuity.
- The graph then shows a curve approaching but not touching any point at \( x = 2 \), suggesting it is undefined or discontinuous at that point.
- Following this, a straight line segment starts above \( x = 2 \), but without a solid point at \( x = 2 \) itself, indicating discontinuity.

### Points of Discontinuity

1. **At \( x = 0 \):** 
   - **Type:** **Jump Discontinuity**
   - **Reasoning:** The function jumps from \( y = 1 \) to a higher point along the curve starting immediately after \( x = 0 \).

2. **At \( x = 2 \):**
   - **Type:** **Removable Discontinuity**
   - **Reasoning:** An open circle is present, indicating \( f(x) \) is not defined at \( x = 2 \) despite approaching a consistent value from both sides.
```

---

```markdown
# Functions on ℝ: Differentiability

## Definition

- **Continuous Function**: Let \( f(x) \) be a continuous function at \( x = a \).

- **Derivative of \( f(x) \) at \( x = a \)**:

  - Notation: \( f'(a) \), \( \left( \frac{df(x)}{dx} \big|_{x=a}, \frac{df(a)}{dx} \right) \)
  
  - **Definition**: The derivative is defined as:

    \[
    \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}
    \]

    whenever it exists.

- **Interpretation**: 

  - \( f'(a) \) can be seen as the limit ratio of the increase in \( f \) due to an increase in \( x \), i.e., the **slope of the tangent line** to \( f(x) \) at \( x = a \).

- **Stationary Point**:

  - A stationary point of \( f(x) \) is a point \( a \) such that \( f'(a) = 0 \).

## Diagram Explanation

- **Graph Layout**:

  - **Red Curve**: Represents the function \( f(x) \).

  - **Black Point**: Indicates the point \( x = a \).

  - **Green Line**: Represents the tangent line to the curve at \( x = a \).

- **Visualization of Derivative**:

  - **\( d\!f(a) \)**: Represents the change in \( f(x) \).
  
  - **\( d\!x \)**: Represents the change in \( x \).

  - The derivative \( f'(a) \) is represented as the ratio \( \frac{d\!f(a)}{d\!x} \).
```

---

```markdown
# Functions on ℝ: Differentiability

## Properties

- **Power Rule:**  
  ∀ k ∈ ℝ, \( k' = 0 \) and \((x^k)' = kx^{k-1}\)

- **Trigonometric Functions:**  
  \((\sin x)' = \cos x\) and \((\cos x)' = -\sin x\)

- **Exponential Functions:**  
  If \(a > 0\), \((a^x)' = a^x \ln a\)

- **Logarithmic Functions:**  
  If \(a > 0\), \((\log_a x)' = \frac{1}{x \ln a}\)

- **Linear Combination:**  
  \((af(x) + bg(x))' = af'(x) + bg'(x)\)

- **Product Rule:**  
  \((f(x)g(x))' = f'(x)g(x) + f(x)g'(x)\)

- **Quotient Rule:**  
  \(\left(\frac{f(x)}{g(x)}\right)' = \frac{f'(x)g(x) - f(x)g'(x)}{g^2(x)}\), if \(g(x) \neq 0\)

- **Chain Rule:**  
  \((f(g(x)))' = f'(g(x))g'(x)\)

## Examples

- **Power Function:**  
  \((x^{-2.9})' = -2.9x^{-3.9}; \quad (\sqrt{x})' = \frac{1}{2\sqrt{x}}\)

- **Exponential Functions:**  
  \((3^x)' = 3^x \ln 3; \quad (e^x)' = e^x\)

- **Logarithmic Functions:**  
  \((\log_2 x)' = \frac{1}{x \ln 2}; \quad (\ln x)' = \frac{1}{x}\)

- **Sum and Product:**  
  \((\cos x + 2x^2)' = 4x - \sin x\)

- **Logarithmic Product:**  
  \((3x \ln x)' = 3 \ln x + \frac{3x}{x} = 3(\ln x + 1)\)

- **Tangent Function:**  
  \((\tan x)' = \frac{1}{\cos^2 x}\)

- **Composite Function:**  
  \((\sin(e^{-5x}))' = -5 \cos(e^{-5x}) e^{-5x}\)
```

---

```markdown
# Functions on ℝ: Differentiability

## The Absolute Value

- **Function Definition**:
  - \( f(x) = |x| = \begin{cases} 
    -x & \text{if } x < 0 \\ 
    +x & \text{if } x \geq 0 
    \end{cases} \)

- **Derivative**:
  - \( f'(x) = \begin{cases} 
    -1 & \text{if } x < 0 \\ 
    \text{undefined} & \text{if } x = 0 \\ 
    +1 & \text{if } x > 0 
    \end{cases} \)

- **Graph Description**:
  - The graph of \( f(x) = |x| \) consists of two linear segments forming a "V" shape.
  - For \( x < 0 \), the slope is -1, descending left-to-right.
  - For \( x \geq 0 \), the slope is +1, ascending left-to-right.
  - The vertex of the graph is at the origin (0,0), where the function is not differentiable.

## The Floor Function

- **Function Definition**:
  - \( f(x) = \lfloor x \rfloor \) is the greatest integer less than or equal to \( x \).

- **Derivative**:
  - \( f'(x) = \begin{cases} 
    0 & \text{if } x \notin \mathbb{Z} \\ 
    \text{undefined} & \text{if } x \in \mathbb{Z} 
    \end{cases} \)

- **Graph Description**:
  - The graph of \( f(x) = \lfloor x \rfloor \) is a step function.
  - Each step is constant between integer values of \( x \), jumping at integer points.
  - The derivative is zero between integers, indicating a flat, constant section.
  - At each integer point, the function is not differentiable due to the jump.

```

---

```markdown
# 01. Functions on ℝ. Implicit Derivatives

## Procedure to Calculate

- **Implicit Differentiation:** Used when a curve is given by an equation that is difficult to express as \( y = f(x) \).
  
### Derivatives of Functions:
- We can find the derivative of any differentiable function \( f: \mathbb{R} \to \mathbb{R} \), which is the slope of the tangent line to the curve \(\{(x,y) \in \mathbb{R}^2 | y = f(x)\}\).

### Implicit Derivation Example:
- **Equation:** \(\{(x,y) \in \mathbb{R}^2 | x \sin(y) - y + 3x + 2 = 0\}\)
- **Task:** Find the tangent line of the curve at \( x = 0 \).

### Solution: Implicit Derivative of the Equation
- **Expression:** Use the fact that \( y = f(x) \).
- **Differentiation:** Differentiate both sides of the equation with respect to \( x \).
- **Tools:** Use the chain rule to aid in differentiation.

### Graph Description:
- The graph shows a plot of the implicit function, highlighting how it is not straightforward to express \( y \) directly as a function of \( x \).
```

---

```markdown
# Functions on ℝ: Implicit Derivatives

## Example

### Problem
Determine the tangent line at \( x = 0 \) for the curve defined by:

\[ 
\{(x, y) \in \mathbb{R}^2 | x \sin(y) - y + 3x + 2 = 0\}
\]

### Solution Steps

1. **Identify Point on Curve:**

   At \( x = 0 \), solve:

   \[
   -y + 2 = 0 \implies y = 2
   \]

2. **Differentiate Implicitly:**

   Given equation:

   \[
   x \sin(y) - y + 3x + 2 = 0
   \]

   Differentiate:

   \[
   (x \sin(y) - y + 3x + 2 = 0)' = (0)'
   \]

   Resulting Expression:

   \[
   \sin(y) + x \cos(y) y' - y' + 3 = 0
   \]

   Rearrange for \( y' \):

   \[
   y' (x \cos(y) - 1) = -3 - \sin(y)
   \]

3. **Evaluate at Specific Point:**

   For \( x = 0 \) and \( y = 2 \):

   \[
   (x \cos(y) - 1) \neq 0
   \]

   So, near \( (0, 2) \):

   \[
   y' = \frac{-3 - \sin(y)}{x \cos(y) - 1}
   \]

4. **Determine Tangent Line:**

   Using evaluated \( y' \):

   \[
   y = 2 + \frac{-3 - \sin(2)}{-1}x = 2 + (3 + \sin(2))x
   \]

5. **Additional Note:**

   A vector of form \( (1, y') \) lies on the tangent line.

### Diagram Explanation

- The plot shows the curve and the tangent line \( y = 2 + (3 + \sin(2))x \) at the point \( (0, 2) \).
```

---

```markdown
# 01. Functions on ℝ. Higher Order Derivatives

## Definitions

- **Second Derivative**: 
  - The second derivative of \( f(x) \), denoted as \( f''(a) \) or \( f^{(2)}(a) \), is the derivative of the derivative of \( f(x) \) at \( x = a \).
  - Formula: 
    \[
    f''(a) = \left. \frac{d}{dx} \left( \frac{df(x)}{dx} \right) \right|_{x=a} = \left. \frac{d^2(f(x))}{dx^2} \right|_{x=a}
    \]

- **Nth Derivative**:
  - The \( n^{th} \) derivative of \( f(x) \) at \( x = a \), denoted \( f^{(n)}(a) \), is given by:
    \[
    \left. \frac{d^n(f(x))}{dx^n} \right|_{x=a}
    \]

- **Tangent Line**:
  - The tangent line to a function \( f(x) \) at \( x = a \) (also known as the linear approximation) is represented as:
    \[
    y = f(a) + f'(a)(x - a)
    \]
  - This line is as close as desired to \( f(x) \): 
    - \(\forall \epsilon > 0, \exists \delta > 0\) such that \(|x - a| < \delta \Rightarrow |f(x) - L(x)| < \epsilon\)
  - For small intervals \((a - \delta, a + \delta)\), the difference between \( f(x) \) and \( L(x) \) is negligible.
  - Applications:
    - Marginality, elasticity, and linear models are based on this concept.

## Key Questions

- **Can We Find Better Approximations?**
  - Consider using higher-order derivatives for better approximations, allowing for wider intervals.
  - Answer: Yes.
```

---

```markdown
# 1. Functions on ℝ. Approximate Functions

## Approximations

- Let \( f: \mathbb{R} \rightarrow \mathbb{R} \) be a function which is "well known", at a given point \( a \).
- Approximate \( f \) using a polynomial of degree \( n \):

  \[
  p(x) = p_0 + p_1(x-a) + p_2(x-a)^2 + p_3(x-a)^3 + \cdots + p_n(x-a)^n
  \]

### Core Concepts

1. **Constant Polynomial Approximation:**
   - \( p(a) = f(a) \)
   - Since \( p(a) = p_0 \), it follows that \( p_0 = f(a) \).
   - The horizontal line \( p(x) = p(a) \) serves as an approximation.

2. **Linear Polynomial Approximation (Tangent Line):**
   - \( p(a) = f(a) \) and \( p'(a) = f'(a) \)
   - Derivative Calculation: 
     
     \[
     p'(x) = p_1 + 2p_2(x-a) + 3p_3(x-a)^2 + \cdots + np_n(x-a)^{n-1} \Rightarrow p'(a) = p_1
     \]

   - Since \( p_1 = f'(a) \), the tangent line 

     \[
     p(x) = f(a) + f'(a)(x-a)
     \]

   is an approximation.

3. **Quadratic Polynomial Approximation (Parabola):**
   - \( p(a) = f(a) \), \( p'(a) = f'(a) \), and \( p''(a) = f''(a) \)
   - Second Derivative Calculation:

     \[
     p''(x) = 2p_2 + 6p_3(x-a) + \cdots + (n-1)np_n(x-a)^{n-2} \Rightarrow p''(a) = 2p_2
     \]

   - Since \( p_2 = \frac{f''(a)}{2} \), the parabola 

     \[
     p(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2}(x-a)^2
     \]

   is such an approximation.
```

---

```markdown
# 01. Functions on ℝ. Approximate Functions

## Approximations

- **Objective:** Approximate a function \( f: \mathbb{R} \rightarrow \mathbb{R} \) at a given point \( a \) using a polynomial.

- **Polynomial Approximation:**
  - **General Form:**
    \[
    p(x) = p_0 + p_1(x-a) + p_2(x-a)^2 + p_3(x-a)^3 + \cdots + p_n(x-a)^n
    \]
  
  - **Conditions:**
    - \( p(a) = f(a) \)
    - \( p'(a) = f'(a) \)
    - \( p''(a) = f''(a) \)
    - \( p^{(3)}(a) = f^{(3)}(a) \)

- **Cubic Approximation:**
  - The derivative of the polynomial:
    \[
    p^{(3)}(x) = 6p_3 + \cdots + (n-2)(n-1)np_n(x-a)^{n-3}
    \]
  - For \( p^{(3)}(a) = 3! p_3 \), solve:
    \[
    p_3 = \frac{f^{(3)}(a)}{3!}
    \]
  - **Cubic Polynomial:**
    \[
    p(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2}(x-a)^2 + \frac{f^{(3)}(a)}{3!}(x-a)^3
    \]
  - This is one such approximation.

- **Higher-Degree Derivatives:**
  - **General Case for \( n \):**
    \[
    p^{(n)}(x) = n! p_n \implies p^{(n)}(a) = n! p_n
    \]
    - Solve for \( p_n \):
      \[
      p_n = \frac{f^{(n)}(a)}{n!}
      \]
  - **Polynomial Form:**
    \[
    p(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2}(x-a)^2 + \frac{f^{(3)}(a)}{3!}(x-a)^3 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n
    \]
  - This polynomial provides an approximation of function \( f \).

*Note:* These polynomial expansions are based on the **Taylor Series** concept, which approximates functions via derivatives at a point.
```

---

```markdown
# Functions on ℝ: Approximate \( \sin x + \cos x \), \( a = \frac{\pi}{2} \)

## Function and Derivatives
- **Function Definition:**
  \[
  f(x) = \sin x + \cos x
  \]

- **Function Value at \( a = \frac{\pi}{2} \):**
  \[
  f\left(\frac{\pi}{2}\right) = 1
  \]

- **First Derivative:**
  \[
  f'(x) = \cos x - \sin x
  \]

- **First Derivative Value at \( a = \frac{\pi}{2} \):**
  \[
  f'\left(\frac{\pi}{2}\right) = -1
  \]

- **Second Derivative:**
  \[
  f''(x) = -\sin x - \cos x
  \]

- **Second Derivative Value at \( a = \frac{\pi}{2} \):**
  \[
  f''\left(\frac{\pi}{2}\right) = -1
  \]

- **Third Derivative:**
  \[
  f'''(x) = -\cos x + \sin x
  \]

- **Third Derivative Value at \( a = \frac{\pi}{2} \):**
  \[
  f'''\left(\frac{\pi}{2}\right) = 1
  \]

## Graph Analysis
- **Description:**
  The graph showcases the function \( f(x) = \sin x + \cos x \) along with its derivatives centered around \( x = \frac{\pi}{2} \). It visualizes the behavior of the function and its approximations via derivatives.

- **Visualization Features:**
  - The red curve represents the original function \( f(x) \).
  - The behavior of the function is further interpreted through various tangent and secant lines.
  - Tangent lines visualize the slope and curve behavior at specific points, demonstrating the concept of instantaneous rate of change as represented by derivatives.
```

---

```markdown
# Functions on \(\mathbb{R}\): Taylor Polynomials

## Definition: Taylor Polynomials

- **Taylor polynomial of degree \(n\), \(P_n(x)\):**  
  A polynomial that approximates a given function \(f(x)\) around the point \(x = a\), provided that the first \(n\) derivatives of \(f(x)\) exist at \(a\).

- **Formula:**  
  \[
  P_n(x) = \sum_{i=0}^{n} \frac{1}{i!} f^{(i)}(a) (x - a)^i
  \]  
  - \(f^{(i)}(a)\): \(i\)-th derivative of \(f\) evaluated at \(a\).
  - \(i!\): Factorial of \(i\).
  - \((x - a)^i\): \(x\) shifted by \(a\) and raised to the \(i\)-th power.

## Taylor’s Theorem

- **Statement:**  
  If \(f(x)\) is infinitely differentiable, then:
  \[
  \lim_{n \to \infty} P_n(x) = f(x), \quad \text{for } x \text{ close to } a.
  \]
  - Implies that higher degree polynomials provide better approximations.

- **Notes:**
  - **Approximation Quality:**  
    The more derivatives calculated, the closer the approximation of \(f(x)\) when \(x\) is near \(a\).
  - **Simplicity with \(P_1(x)\):**  
    Often, the tangent line (linear approximation) and simple polynomials close to \(P_1(x)\) enable rough estimation of \(f(x)\) around \(x = a\).
```

---

```markdown
# 01. Functions on ℝ. Taylor Polynomials

## Sketch of a Function

- **Let** \( P_n(x), n > 1 \) **be the first Taylor polynomial different from** \( P_1(x) \).

### Diagram: Behavior Analysis

1. **Columns Signification:**
   - **Sign of** \( P_n(x) - P_1(x) \):
     - \(\{+ \text{ if } x < a, + \text{ if } x > a\}\)
     - \(\{- \text{ if } x < a, - \text{ if } x > a\}\)
     - \(\{+ \text{ if } x < a, - \text{ if } x > a\}\)
     - \(\{- \text{ if } x < a, + \text{ if } x > a\}\)

2. **Rows: Derivative at Point \( a \):**
   - **\( f'(a) > 0 \)**:
     - \( f \) increases, tangent line \( L \) below \( f \) when \( x = a \) on the left, and above on the right.
   
   - **\( f'(a) = 0 \)**:
     - \( f \) tangent horizontal, behavior depends on polynomial degree \( n \).

   - **\( f'(a) < 0 \)**:
     - \( f \) decreases, tangent line \( L \) above \( f \) when \( x = a \) on the left, and below on the right.

3. **Graph Representation:**
   - Red curve represents the function \( f \).
   - Green line \( L \) represents the tangent at point \( x = a \).
   - Placed black dot represents the point of tangency \( x = a \).

### Core Concepts Explained:
- **Taylor Polynomials:** Representation of a function as an infinite sum of terms, calculated from the values of its derivatives at a single point. The first non-linear Taylor polynomial provides insights into the initial curvature of the function.
- **Sign Analysis:** Evaluates the difference between Taylor expansions to understand behavior and convergence characteristics around the expansion point.
- **Derivative Impact:** Shows influence on the slope and behavior of tangent compared to the function curve at the expansion point.

### Key Takeaways:
- **Tangent Line vs. Function Curve:**
  - The first derivative \( f'(a) \) indicates increasing or decreasing nature.
  - The sign of the Taylor polynomial difference provides insights into which regions \( P_n(x) \) approximates \( f(x) \) more closely.
- **Understanding Function Behavior:**
  - Provides a sketch of how the actual function \( f(x) \) behaves around point \( a \).
  - Different scenarios help in visualizing aspects of function growth and curvature shifts.

```

---

```markdown
# 01. Functions on ℝ. Taylor Polynomials

## Examples

- **Problem 1:**
  - Let \( h(x) \) be such that:
    - \( h(1) = 2 \)
    - \( h'(1) = 3 \)
    - \( h''(1) = h'''(1) = h^{(4)}(1) = 0 \)
    - \( h^{(5)}(1) = 4 \)
  - Find \( P_5(x) \) and sketch the graph of \( h(x) \) in a vicinity of \( x = 1 \).
    - **Solution:**
      - \( P_5(x) = 2 + 3(x - 1) + \frac{4}{120} (x - 1)^5 \)

- **Diagram Interpretation:**
  - The function \( h(x) \), represented in red, is approximated by its Taylor polynomial around \( x = 1 \).
  - \( L \) is the tangent line at the point \( x = 1 \).

- **Problem 2:**
  - Sketch a function \( g(x) \) around \( x = -2 \) knowing that:
    - \( g(-2) = 2 \)
    - \( g'(-2) = g''(-2) = g'''(-2) = g^{(4)}(-2) = 0 \)
    - \( g^{(5)}(-2) = -2 \)
  - **Solution:**
    - \( P_5(x) = 2 - \frac{2}{120} (x + 2)^5 \)

- **Diagram Interpretation:**
  - The function \( g(x) \), in red, is approximated around \( x = -2 \).
  - \( L \) represents the linear approximation at \( x = -2 \).

---

**Core Concepts:**

- **Taylor Polynomials:**
  - A Taylor polynomial of degree \( n \) approximates a function \( f(x) \) around a point \( a \).
  - Formula: 
    \[
    P_n(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \ldots + \frac{f^{(n)}(a)}{n!}(x-a)^n
    \]

- **Application:**
  - Used to approximate complex functions using polynomials.
  - Provides insights into the behavior of functions near a specific point.

```

---

```markdown
# 02 Functions on ℝⁿ

---

## Core Concepts

Functions on ℝⁿ involve applying mathematical functions to n-dimensional real space. These functions take vectors as inputs and produce outputs based on specific rules or calculations.

### Key Points
- Functions on ℝⁿ extend the concept of real-valued functions to n-dimensional spaces.
- They are foundational in multivariable calculus and linear algebra.

### Considerations
- When discussing functions on ℝⁿ, it is essential to understand the properties of the space ℝⁿ itself, which is the set of all n-tuples of real numbers.

---

## Definitions

**ℝⁿ**: The n-dimensional Euclidean space composed of all ordered tuples of n real numbers.

### Function

A function \( f : ℝⁿ \to ℝ \) maps an n-dimensional vector to a real number.

#### Example
For a function \( f(x, y, z) = x^2 + y^2 + z^2 \):
- **Input**: A vector in ℝ³, such as \( (x, y, z) \).
- **Output**: A real number computed as the sum of the squares of the components.

---

## Illustration

### Diagram Description

There is an image of Leonhard Euler, highlighting the historical context of mathematical functions. Euler made significant contributions to the field that are relevant to understanding functions on ℝⁿ.

---

## Notable Mathematicians

- **Leonhard Euler (1707-1783)**: Pioneer in the study of calculus and mathematical functions. His work laid the groundwork for modern mathematical analysis.

---

## Summary

Understanding functions on ℝⁿ is crucial for studying higher-dimensional spaces and applying mathematical concepts to real-world scenarios involving multiple variables.

---
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \)

### Definitions

- A **function** \( f(X) \) of a vector \( X \in \mathbb{R}^n \) is a mathematical rule that assigns a **unique** real number \( y = f(X) \) to all or some vectors \( X \).

  - "A function \( f(X) \) that takes values from \( A \subseteq \mathbb{R}^n \), such that the result is in \( B \subseteq \mathbb{R} \)" is represented by \( f: A \rightarrow B \) or, generally, \( f: \mathbb{R}^n \rightarrow \mathbb{R} \).

- Where defined, \( y \) is called the **image** of \( X \).

- The **graph** of a function \( f(X) \) is the hypersurface in the \( n + 1 \)-dimensional space formed by the set of points \( (X, f(X)) \).
  - If you want to plot the graph on a paper, though, \( n \) cannot be larger than 3.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \)

### Examples

- **Function 1:**

  \[
  f(x, y) = x^2 + y^2
  \]

  - **Description:** This function represents a 3D surface, specifically a paraboloid. The shape is a smooth upward-facing bowl where the value of \( z \) increases as \( x \) and \( y \) move away from zero.
  - **Graph Analysis:**
    - **Axes:**
      - \( x \)-axis: horizontal and displayed in blue.
      - \( y \)-axis: horizontal and displayed in purple.
      - \( z \)-axis: vertical.
    - **Surface:** The surface color transitions from blue at the lowest values of \( z \) to red at the highest.

- **Function 2:**

  \[
  f(x, y) = e^x + e^y
  \]

  - **Description:** This is an exponential surface. The function increases rapidly as \( x \) or \( y \) increase.
  - **Graph Analysis:**
    - **Axes:**
      - \( x \)-axis: horizontal and displayed in blue.
      - \( y \)-axis: horizontal and displayed in purple.
      - \( z \)-axis: vertical.
    - **Surface:** Similar to the paraboloid with colors from blue (low \( z \) values) to red (high \( z \) values), showing exponential growth along the plane.

### Key Concepts:

- **Functions on \( \mathbb{R}^n \):** Mapping from \( n \)-dimensional space to real numbers. The dimension \( n \) in this context is 2, with the functions defined over \( x \) and \( y \).

- **Visual Representation:** 3D plots can be used to visualize and understand the behavior of these functions over a region in 2D space, aiding comprehension of how outputs change with inputs.

Both examples illustrate fundamental concepts in multivariable calculus, essential for understanding the geometric nature of functions in multiple dimensions.
```

---

```markdown
## 02. Functions on $\mathbb{R}^n$

### Examples

#### Function Examples

1. **Function**: $f(x, y) = x^3 - 3y^2$

   - **Description**: This function is a polynomial in variables $x$ and $y$. The graph shows how $z$ (the output) changes with $x$ and $y$. 
   
   - **Graph Characteristics**:
     - The graph curves downward in the $y$-direction due to the $-3y^2$ term.
     - The $x^3$ term causes the graph to rise sharply along the $x$-direction, showing cubic growth.

2. **Function**: $f(x, y) = e^{-x^2 - y^2}$

   - **Description**: This is a Gaussian function centered at the origin, often used to model bell-shaped surfaces.
   
   - **Graph Characteristics**:
     - The graph has a peak at the origin (0, 0).
     - The surface rapidly falls off as $x$ and $y$ move away from the origin.
     - The negative exponent indicates that the function values decrease quickly as the distance from the origin increases.

### Visualization

- **Plots**: Both graphs are 3D surface plots which help visualize how the function values ($z$) vary based on inputs ($x$, $y$).
  - **Axes**:
    - $x$ and $y$ are the horizontal axes.
    - $z$ is the vertical axis representing the function value.

- **Interpretation**: 
  - The shape of each plot provides insight into the behavior of the functions.
  - Understanding these functions helps in analyzing systems modeled by such equations in various fields like physics, engineering, and economics.
```

---

```markdown
## 02. Functions on \(\mathbb{R}^n\)

### Definitions

- **Domain**: The domain of a function \(f(X)\), denoted as \(D(f)\), is the set of vectors \(X \in \mathbb{R}^n\) for which the function is mathematically defined.
  - **Formula**: \(D(f) = \{X \in \mathbb{R}^n \mid \exists f(X)\}\)
  - **Note**: Be aware of the **contextual domain**!

- **Range**: The range of a function \(f(X)\), denoted as \(R(f)\), is the set of all images of \(D(f)\).
  - **Formula**: \(R(f) = \{y \in \mathbb{R} \mid y = f(X) \text{ for } X \in D(f)\}\)
  - **Note**: Be aware of the **contextual range**!

### Diagram Description

- The diagram on the right represents a three-dimensional graph of a function \(f(x, y)\).
- **Axes**: 
  - \(x\)-axis and \(y\)-axis define the base plane in \(\mathbb{R}^2\).
  - \(z\)-axis depicts the function values, illustrating the range \(R(f)\).
- **Context**:
  - The purple shaded area represents the domain \(D(f)\).
  - The colored surface above the domain shows the values of the function, representing the range \(R(f)\).

Remember to consider the contextual meanings of domain and range, as different scenarios might apply different constraints or interpretations.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \)

### Example: \( \sqrt{xy} \)

- **Domain** \( D(f) = [0, \infty) \times [0, \infty) \)
- **Range** \( R(f) = [0, \infty) \)

A function \( f(x, y) = \sqrt{xy} \) has the following characteristics:
  - **Domain**: The set of all pairs \((x, y)\) where both \( x \) and \( y \) are non-negative.
  - **Range**: The non-negative real numbers.

The graph visualizes \( f(x, y) = \sqrt{xy} \), showing the domain and range.

### Exercise

- **Task**: Describe and plot the domain of the following functions:

1. **Function**: \( f(x, y) = \sqrt{4 - x^2 - y} \)
   - **Domain considerations**:
     - The expression inside the square root must be non-negative.
     - \( 4 - x^2 - y \geq 0 \).

2. **Function**: \( g(x, y) = \frac{1}{\ln(x-y)} \)
   - **Domain considerations**:
     - The argument of the logarithm must be positive.
     - \( x - y > 0 \).
     - The expression in the denominator cannot be zero.

3. **Ranges**: What are \( R(f) \) and \( R(g) \)?

#### Graphical Representation

- **Graph for \( f(x, y) = \sqrt{xy} \):**
  - Diagram shows both the domain \( D(f) \) and the 3D surface plot for \( f(x, y) = \sqrt{xy} \).

This exercise requires understanding the nature of the square root and logarithmic functions in two variables and involves plotting regions that satisfy the conditions for each respective function.
```

---

```markdown
# Functions on ℝⁿ - Level Hypersurfaces

## Definition

- **Level surface of level k**:
  - For a function \( f: \mathbb{R}^n \rightarrow \mathbb{R} \), the level surface of level \( k \) is the set of all \( X \in \mathbb{R}^n \) such that \( f(X) = k \).
  - \( k \) can be any real number.
  - Generally, a level surface of level \( k \) is a hypersurface of \( \mathbb{R}^n \), i.e., an \( (n-1) \)-dimensional surface in \( \mathbb{R}^n \).

- **Level curve of level k**:
  - For a function \( f: \mathbb{R}^2 \rightarrow \mathbb{R} \), the level curve of level \( k \) is \(\{(x, y) \in \mathbb{R}^2 | f(x, y) = k\}\).
  - A given level curve will be a curve on the \( \mathbb{R}^2 \) plane.
  - It could be just a set of points, or may not exist at all.
  - In general, the number of level curves of a function is infinite.

- **Map of level curves (Contour Plot)**:
  - A map of level curves (also called a "contour plot") of \( f(x, y) \) is a plot showing some level curves for a few equidistant values of \( k \).
```

---

```markdown
# 02. Functions on \( \mathbb{R}^n \). Level Curves (\( n = 2 \))

## Note
- **In topography, level curves are equal elevation curves.**
- **Topographical maps are examples of contour plots.**

### Core Concepts
- **Level curves** represent points of equal function value. In topography, they indicate areas of equal elevation on a map.

### Explanation

Level curves, also known as contour lines, are used extensively in mapping terrain. When dealing with functions of two variables, a level curve is a curve along which the function has a constant value. This is akin to how a contour line on a map represents a constant elevation.

### Examples

1. **Topographical Maps**: The map segment from the south side of Montserrat, north-east of Collbató, illustrates how level curves are used to indicate elevation changes in terrains. 

   - The lines, labeled with elevations (e.g., 859 m, 775 m), show connected points that have the same height above sea level.

2. **Images and Diagrams**:
   - The photograph shows the actual terrain corresponding to the topographical representation.
   - The diagram on the right illustrates how 3D terrain is translated into level curves. Each horizontal slice represents a different elevation (e.g., 500 m, 600 m, etc.), and the corresponding contour lines are drawn on a plan view.

3. **Visual Breakdown**:
   - **Diagram Sections**:
     - **1**: Represents the terrain at various altitudes.
     - **2**: Displays the corresponding levels as contour lines on a map.
     - **3**: Merges the contour lines to generate a topographical map, similar to real-world map reading.

### Key Takeaways
- The concept of level curves is crucial in many fields, especially geography and engineering, for visualizing surfaces on a plane.
- Understanding how to interpret and create these curves is essential for analyzing physical landscapes and designing based on elevation data.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). Level curves (\( n = 2 \))

### Note:
- **Level Curves**: In different fields, level curves have various names and applications:

  - **Meteorology**:
    - **Isobar Curves**: Represent level curves of atmospheric pressure.
    - **Isotherm Curves**: Represent level curves of temperature.
  
  - **Production Theory**:
    - **Isoquant Curves**: Used when a two-variable function is a production function.
  
  - **Utility Theory**:
    - **Indifference Curves**: Used when a two-variable function is an economic utility function.

### Diagrams and Memes:
- **Meme**: Shows someone choosing between equally useful options, illustrating decision-making processes.
  
- **Cartoon**: Features a relaxed character with the caption "My level of concern: zero, absolutely zero", humorously indicating indifference.

- **Meteorological Map**: Displays a weather map with colored isobars, illustrating areas of equal pressure and their significance in weather prediction.
```

---

```markdown
# 02. Functions on \( \mathbb{R}^n \). Level Curves

## Example

- **Function:** 
  - \( f(x, y) = x + y \)

## Explanation

### Graphical Representation:

- **3D Plot:** 
  - The graph on the left shows the surface representation of the function \( f(x, y) = x + y \). 
  - It depicts a plane in the 3D space extending along the x, y, and z axes. The color gradient indicates the change in the sum of \( x \) and \( y \).

- **Level Curves:**
  - The graph on the right highlights the level curves for different values of \( k \).
  - **Level Curve Equation:** 
    - \( x + y = k \)
  - **Lines Depicted:**
    - \( k = 0 \) (green)
    - \( k = 1 \) (yellow-green)
    - \( k = 2 \) (yellow)
    - \( k = 3 \) (orange)
    - \( k = -1 \) (dark blue)
    - \( k = -2 \) (blue)
    - \( k = -3 \) (purple)

### Key Points:

- **Level Curves Definition:**
  - Level curves are lines on the xy-plane, where the function \( f(x, y) \) is constant, meaning \( f(x, y) = k \).

- **Interpreting Level Curves:**
  - Each line on the right plot represents a different constant value \( k \) for \( f(x, y) \).
  - As \( k \) changes, the line shifts parallelly across the plane, maintaining the same slope.
  - The red arrow indicates the direction and trend of increasing \( k \).

Understanding the relationship and representation of functions in multiple dimensions is crucial for analyzing graphical data and modeling real-world scenarios using mathematics.
```

---

```markdown
## 02. Functions on ℝⁿ. Level curves (n = 2)

### Example

- Consider the contour plot of some function \( f(x, y) \), shown on the right.

#### Questions and Solutions:

1. **What is the image of \((-1,0)\)?**

   - Check where the point \((-1, 0)\) lies on the contour plot.
   - Identify the closest contour line and its corresponding \( k \) value.
   - In this plot, \((-1, 0)\) is on the **\( k = 3 \)** line.

2. **Solve the equation \( f(1,y) = 4 \).**

   - Locate \( x = 1 \) on the plot.
   - Find where this line intersects the contour \( k = 4 \).
   - These intersections provide possible values for \( y \).
   - In this plot, \( y = 0.5 \) and \( y = 1.5 \).

3. **Determine the maximum value of \( f \) when \( x = 2 \). What is the corresponding \( y \) value?**

   - Observe the line \( x = 2 \).
   - Identify its intersection with the highest \( k \) contour.
   - Here, the maximum is \( k = 1 \), and it crosses \( y = 2 \).

### Diagram Explanation:

- The contour plot visualizes different levels of \( k \), representing constant values of \( f(x, y) \).
- Key contour lines depicted:
  - **\( k = 1 \):** Outer Blue
  - **\( k = 2 \):** Green
  - **\( k = 3 \):** Brown
  - **\( k = 4 \):** Red (two separate closed elliptical curves)
- Each line indicates positions where \( f(x, y) = k \).
- Used to deduce the value of \( f(x, y) \) at specific points and analyze changes as parameters vary.

```

---

```markdown
## Functions on ℝⁿ. Level Curves (n = 2) and Conic Sections

### Core Concepts and Explanations

- **Level Curves and Slope:**
  - Level curves that are closer together indicate a steeper slope of the function compared to those further apart.

- **Local Maximum and Minimum:**
  - A point \( P \) is a local maximum if the level curves around \( P \) are at a lower level than \( P \).
    - Conversely, \( P \) is a local minimum if the level curves around \( P \) are at a higher level than \( P \).
  - "Around \( P \)" means within an open ball centered at \( P \) with radius \( \delta \), for some \( \delta > 0 \).

### Level Curves and Conic Sections

- Level curves can sometimes be conic sections. Proper classification of conics is crucial.

### Examples

- **Level Curves of Specific Functions:**
  - For \( G(x,y) = e^{-x^2-y^2} \), determine the level curves.
  - For \( L(x,y) = \ln(xy) \), identify the level curves.

### Important Formulas

1. **Function G(x, y):** \( e^{-x^2-y^2} \)
   - Characterized by exponential decay.
  
2. **Function L(x, y):** \( \ln(xy) \)
   - Logarithmic relationship between \( x \) and \( y \).

### Further Study

- Review Lecture slides 48-58 and Practice Problem no 32 in Unit 3 for detailed classification techniques of conic sections.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). Differentiability

### Definition

- **Function:** Let \( f: \mathbb{R}^n \rightarrow \mathbb{R} \) be a continuous function at \( X = A \).

- **Partial Derivative:** 
  - The partial derivative of \( f(X) \) with respect to \( x_i \) at \( X = A \) is denoted as \( \frac{\partial f(A)}{\partial x_i} \) (also written as \( f'_{x_i}(A) \)).

#### Formula

- \( f'_{x_i}(A) = \lim_{h \to 0} \frac{f(a_1, \ldots, a_{i-1}, a_i + h, a_{i+1}, \ldots, a_n) - f(A)}{h} \)

### Explanation

- **Concept:**
  - It represents the derivative when all variables are treated as constants except one.
  - It defines the slope of the tangent line to the graph of the 1-dimensional function:
    \[
    F(x_i) = f(a_1, \ldots, a_{i-1}, x_i, a_{i+1}, \ldots, a_n)
    \]

### Diagram Explanation

- **3D Plot Descriptions:**
  - Illustrates a 3D function graph \( f(x, y) \).
  - **Axes:**
    - \( x \)-axis is labeled for different values along which \( x = a \).
    - \( y \)-axis is labeled for different values along which \( y = b \).
  - **Tangent Lines:**
    - Blue line represents the slope \( f'_{x}(a, b) \).
    - Magenta line represents the slope \( f'_{y}(a, b) \).
  - Point \( (a, b) \) marks the position on the graph where partial derivatives are calculated.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). Differentiability

### Examples

- **Find all the partial derivatives of the following functions:**

  1. **Function:** 
     \[
     f(x, y, z) = x^2 + xy - z^2
     \]

  2. **Function:**
     \[
     k(x, y) = x \ln(y)
     \]

  3. **Function:**
     \[
     g(x, y) = e^{-x^2-y^2}
     \]

  4. **Function:**
     \[
     m(x_1, \ldots, x_n) = \sqrt{\sum_{i=1}^n x_i^2}
     \]

  5. **Function:**
     \[
     a(x, y, z, t) = xt - tz
     \]

- **Additional Example:**

  - Suppose a company’s production is modeled by the Cobb-Douglas function:
    \[
    f(K, L) = \sqrt{KL}
    \]
    where \( K = 16 \) units of capital and \( L = 9 \) units of labor.

  - If the company can decide to invest into either one unit of capital or one unit of labor, use the **marginal** production of capital and of labor to recommend what the company should choose.

- **Cobb-Douglas Function:** 
  - A production function that captures the relationship between inputs (capital and labor) and the output produced. 

- **Marginal Production:**
  - Refers to the additional output that can be produced by using one more unit of input while keeping other inputs constant.
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). The Chain Rule

### The Chain Rule on \( \mathbb{R}^n \)

- **Let \( F, f, g_1, \ldots, g_n \) be functions on \( \mathbb{R}^n \),**  
  - \( A = (a_1, \ldots, a_n) \) and \( B = (b_1, \ldots, b_n) \) be points such that \( a_i = g_i(B) \), \( i = 1 \ldots n \).
  - Let \( F(x_1, \ldots, x_n) = f(g_1, \ldots, g_n) \).  
- **Then,**

  \[
  \frac{\partial F(B)}{\partial x_i} = \sum_{j=1}^{n} \left( \frac{\partial f(A)}{\partial g_j} \frac{\partial g_j(B)}{\partial x_i} \right)
  \]

### Example

- **Given**:  
  \[
  F(x, y) = 3 \sin(xy) + 2 \ln(\cos(x + y))
  \]
  **Calculate**: \( F'_x(0, 2\pi) \)

- **Solving Using**:  
  - \( f(g_1, g_2) = 3 \sin(g_1) + 2 \ln(g_2) \)
  - \( g_1(x, y) = xy \)
  - \( g_2(x, y) = \cos(x + y) \)

- **Conditions and Partial Derivatives**:  
  - \( g_1(0, 2\pi) = 0 \)
  - \( g_2(0, 2\pi) = 1 \)

  \[
  f'_{g_1}(g_1, g_2) = 3 \cos(g_1)
  \]
  \[
  f'_{g_2}(g_1, g_2) = \frac{2}{g_2}
  \]
  \[
  f'_{g_1}(0, 1) = 3
  \]
  \[
  f'_{g_2}(0, 1) = 2
  \]

- **Partial Derivatives of \( g \)**:  
  - \( g'_1(x, y) = y \)
  - \( g'_2(x, y) = -\sin(x + y) \)

  \[
  g'_1_x(0, 2\pi) = 2\pi \quad \text{and} \quad g'_2_x(0, 2\pi) = 0
  \]

- **Substitute to Find \( F'_x(0, 2\pi) \)**:  
  \[
  F'_x(0, 2\pi) = 3 \cdot 2\pi + 2 \cdot 0 = 6\pi
  \]
```

---

```markdown
# Functions on ℝⁿ: The Chain Rule

## Exercise

**Objective:**

Calculate \( F_x'(1,2,1) \) for a given function.

**Given Functions:**

- \( F(x,y,z) = f(g_1, g_2, g_3) \)
- \( f(g_1, g_2, g_3) = g_1g_2 + \ln(g_3) - g_2^2 \)
- \( g_1(x,y,z) = x + y + z \)
- \( g_2(x,y,z) = y - 3 \)
- \( g_3(x,y,z) = y + e^x \)

**Given Values:**

- \( g_1(1,2,1) = 4 \)
- \( g_2(1,2,1) = -1 \)
- \( g_3(1,2,1) = 2 + e \)

**Derivatives:**

- \( f'_{g_1} (g_1,g_2,g_3) = g_2 \)
- \( f'_{g_2} (g_1,g_2,g_3) = g_1 - 2g_2 \)
- \( f'_{g_3} (g_1,g_2,g_3) = \frac{1}{g_3} \)

**Derivative Values:**

- \( f'_{g_1} (4, -1, 2 + e) = -1 \)
- \( f'_{g_2} (4, -1, 2 + e) = 6 \)
- \( f'_{g_3} (4, -1, 2 + e) = \frac{1}{2+e} \)

**Partial Derivatives:**

- \( g'_{1x} (x,y,z) = 1 \)
- \( g'_{2x} (x,y,z) = 0 \)
- \( g'_{3x} (x,y,z) = e^x \)

**Partial Derivative Values:**

- \( g'_{1x} (1,2,1) = 1 \)
- \( g'_{2x} (1,2,1) = 0 \)
- \( g'_{3x} (1,2,1) = e \)

**Calculation:**

\[ 
\frac{\partial F_{(1,2,1)}}{\partial x} = (-1) \cdot 1 + 6 \cdot 0 + \frac{1}{2+e} \cdot e = -\frac{2}{2+e}. 
\]
```

---

```markdown
## 02. Functions on ℝⁿ. The Tangent Hyperplane

### Definitions

- **Tangent Hyperplane**: The tangent hyperplane of \( f(X) \) at \( A = (a_1, \ldots, a_n) \) is given by:

  \[
  T(X) = f(A) + f'_1(A)(x_1 - a_1) + \cdots + f'_n(A)(x_n - a_n).
  \]

  - It represents the linear approximation to \( f \) around \( A \): \( f(X) \approx T(X) \), for \( X \) close to \( A \).
  - For \( n = 2 \), this is referred to as the *tangent plane*:

    \[
    T(x, y) = f(a, b) + f'_x(a, b)(x - a) + f'_y(a, b)(y - b)
    \]

### Example

- **Find the tangent hyperplane at \( (3,0,2) \) for \( f(x,y,z) = 3x - y^2 x - 3 \sin(y) \ln(z) \):**

  - Derivatives:

    - \( f'_x(x,y,z) = 3 - y^2 \)

    - \( f'_y(x,y,z) = -2xy - 3 \cos(y) \ln(z) \)

    - \( f'_z(x,y,z) = -\frac{3 \sin(y)}{z} \)

  - Evaluate at \( (3,0,2) \):

    - \( f'_x(3,0,2) = 3 \)

    - \( f'_y(3,0,2) = -3 \ln(2) \)

    - \( f'_z(3,0,2) = 0 \)

    - \( f(3,0,2) = 9 \)

  - Tangent hyperplane:

    \[
    T(x, y, z) = 9 + 3(x - 3) - 3 \ln(2) y
    \]
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). The Gradient Vector

### Definition

- **Gradient Vector**: The gradient vector of \( f(x_1, ..., x_n) \) at a given point \( A = (a_1, ..., a_n) \), \( \nabla f(A) \), is the vector whose \( i^{th} \) component is \( \frac{\partial f(A)}{\partial x_i} \).
  
  \[
  \nabla f(A) = \left( \frac{\partial f(A)}{\partial x_1}, ..., \frac{\partial f(A)}{\partial x_n} \right)
  \]

- **Stationary Point**: A stationary point of \( f \) is a point \( A \) such that \( \nabla f(A) = 0_n \).

### Note

- Each component of \( \nabla f(A) \) is the instantaneous rate of change of function \( f \) when only one variable is "varied".
- Consideration: What if some variables are changing at once, e.g., on a given direction?

### Fun Facts

- Using the Euclidean dot product, we observe that:

  \[
  \nabla f(A) \cdot (0, ..., 0, 1^{i}, 0, ..., 0) = \frac{\partial f(A)}{\partial x_i}
  \]

- Moreover:

  \[
  \nabla f(A) \cdot (0, ..., 0, a^{i}, 0, ..., 0, b^{j}, 0, ..., 0 ) = a \frac{\partial f(A)}{\partial x_i} + b \frac{\partial f(A)}{\partial x_j}
  \]
```

---

```markdown
## 02. Functions on \( \mathbb{R}^n \). Directional Derivatives

### Core Concepts

- **Objective**: Calculate the total effect on \( f \) of an infinitesimal movement in a given direction using Euclidean dot products.

### Key Explanations

- **Infinitesimal Movement**: Define what “infinitesimal movement on a given direction” stands for to evaluate its effect on \( f \).

- **Independence from Vectors**: Ensure the total effect on \( f \) is independent of the specific vector chosen for the movement.

### Examples

- **Comparison of Vectors**:
  - Vector \( V = \begin{pmatrix} -1 \\ 1 \end{pmatrix} \).
  - Vector \( W = \begin{pmatrix} 50 \\ -50 \end{pmatrix} \).
  - The total effect on \( f: \mathbb{R}^2 \rightarrow \mathbb{R} \) is the same for both vectors.

### Key Arguments and Reasoning

- **Direction on the \( i^{th} \) Axis**: 
  - When movement is along the \( i^{th} \) axis (all variables except \( x_i \) remain constant), use the unit vector \( (0, ..., 0, 1^i, 0, ..., 0) \).

- **Normalization of Vectors**:
  - Use the normal vector of a given direction. Achieve this by dividing each component of the direction vector by the norm of the vector.
```

---

```markdown
# 02. Functions on \( \mathbb{R}^n \). Directional Derivatives

## Definition

- The **directional derivative** of a function \( f: \mathbb{R}^n \rightarrow \mathbb{R} \) at a point \( A \in D(f) \), in the direction given by the vector \( V \in \mathbb{R}^n \), denoted \( f'_V(A) \), represents the instantaneous rate of change of \( f \) due to an infinitesimal movement from \( A \) in the direction of \( V \). It is defined as:

  \[
  f'_V(A) = \frac{1}{\|V\|} \nabla f(A) \cdot V
  \]

- Using the notation \( \hat{V} = \frac{V}{\|V\|} \), we have:

  \[
  f'_V(A) = \nabla f(A) \cdot \hat{V}
  \] 

  (This formulation is analogous to projections.)

## Example

- Calculate the directional derivative of \( f(x,y,z) = xz - yx + y^2 \) at \( A = (1, 2, 3) \) in the direction of \( V = \left( -3, 2\sqrt{6}, 4 \right)^T \).

  - Gradient of \( f \):

    \[
    \nabla f(x, y, z) = (z - y, -x + 2y, x)
    \]

  - Evaluate at \( (1, 2, 3) \):

    \[
    \nabla f(1, 2, 3) = (1, 3, 1)
    \]

  - Magnitude of \( V \):

    \[
    \|V\| = 7
    \]

  - Unit vector \( \hat{V} \):

    \[
    \hat{V} = \left( -\frac{3}{7}, \frac{2\sqrt{6}}{7}, \frac{4}{7} \right)^T
    \]

  - Directional derivative \( f'_V \):

    \[
    f'_V = \frac{1 + 6\sqrt{6}}{7}
    \]
```

---

```markdown
# Study Notes

## Core Concepts and Explanations

This page features an exploration of multivariable calculus, specifically focusing on contour plots and gradient vectors.

## Definitions

- **Contour Plot**: A graphical representation where each curve connects points with the same value of a function of two variables, typically used to show level curves of a surface.

- **Gradient Vector**: Denoted as ∇f(x, y), it's a vector giving the direction of the steepest ascent of a function. Formally, ∇f(x, y) = (∂f/∂x, ∂f/∂y).

## Formulas and Their Meaning

1. **Function Definition**:
   \[
   f(x, y) = 2x^2 - \sin(y) + \frac{1}{2}xy^2 + y - 2
   \]
   - This is the multivariable function being analyzed.

2. **Gradient of f(x, y)**:
   \[
   ∇f(x, y) = (4x + \frac{y^2}{2}, -\cos(y) + xy + 1)
   \]
   - Represents the rate of change of the function in space.

3. **Function and Gradient Evaluation at Specific Points**:
   - \( f(0, π) = π - 2 \)
   - \( ∇f(0, π) = \left(\frac{π^2}{2}, 2\right) \)

4. **Example Vectors and Their Directional Derivatives**:
   - **Vector V**: \( V = (1,1) \), Unit vector: \( \hat{V} = \left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right) \)
   - **Directional Derivative at (0, π)**:
     \[
     f'_{V}(0, π) = \frac{π^2 + 4}{2\sqrt{2}}
     \]

   - **Vector W**: \( W = (2,-1) \), Unit vector: \( \hat{W} = \left(\frac{2}{\sqrt{5}}, \frac{-1}{\sqrt{5}}\right) \)
   - **Directional Derivative at (0, π)**:
     \[
     f'_{W}(0, π) = \frac{π^2 - 2}{\sqrt{5}}
     \]

5. **Point**:
   - \( O = \left(1, -\frac{π^2}{4}\right) \)
   - **Direction**:
     \[
     \hat{O} = \left(\frac{1}{\sqrt{π^4 + 16}}, -\frac{π^2}{\sqrt{π^4 + 16}}\right)
     \]
   - **Directional Derivative**:
     \[
     f'_{O}(0, π) = 0
     \]

## Detailed Descriptions of Graphs

The graph illustrates a contour plot of the function f(x, y) for different constant values. Each curve corresponds to a different level set of the function, reflecting values from \( π - 8 \) to \( π + 4 \).

### Observations:

- The **contour lines are color-coded** demonstrating specific function values.
- The **black curves** likely highlight critical points or specific gradient-related paths.
- Arrows indicate the **directions and gradients** from different points aligning with evaluated vectors.
```

---

```markdown
## 02. Functions on ℝⁿ. Directional Derivatives and Level Curves (n = 2)

### Worth Noting

- **What are the directions with null directional derivatives?**
  - The direction to follow if we want to walk on a mountain without going up or down.
  - The direction of the level curve we are in (i.e., the direction of the tangent line to that level curve).
    - Example directions:
      - (1, y')
      - (0, 1), when the tangent line is vertical

- **For a curve given by \( f(x, y) = 0 \), \( y' \) can be calculated by means of implicit differentiation.**

- **Important Property**
  - Prove it using the chain rule: at any point \( (a, b) \) on the curve, 

\[
y'(a, b) = -\frac{f'_x(a, b)}{f'_y(a, b)}
\]
```

---

```markdown
## Functions on \( \mathbb{R}^n \). Directional Derivatives and Level Curves (\( n = 2 \))

### Theorem of Orthogonality

- The gradient vector of a two-variable function \( f: \mathbb{R}^2 \to \mathbb{R} \) at a given point \( A = (a, b) \), denoted \( \nabla f(a, b) \), is orthogonal to the tangent line to the level curve \( f(x, y) = f(a, b) \) for all \( A \in D(f) \).

### Proof

- Consider the vector \( \left( \begin{array}{c} 1 \\ y'(a, b) \end{array} \right) \), where \( y'(a, b) = -\frac{f'_x(a, b)}{f'_y(a, b)} \), is on the tangent line to the level curve \( f(x, y) = f(a, b) \).

- We have:

  \[
  \nabla f(a, b) \cdot \left( \begin{array}{c} 1 \\ y' \end{array} \right) = f'_x(a, b) - f'_y(a, b) \frac{f'_x(a, b)}{f'_y(a, b)} = 0
  \]

- This shows that the gradient vector is orthogonal to the tangent line at the given point.

```

---

```markdown
## 02. Functions on \(\mathbb{R}^n\). Higher-order Partial Derivatives

### Definition

- **Second-order partial derivatives** of \( f: \mathbb{R}^n \to \mathbb{R} \) are the \( n^2 \) derivatives obtained from differentiating each of the \( n \) partial derivatives, with respect to the \( n \) variables:

  \[
  f''_{x_i x_j} = \frac{\partial^2 f}{\partial x_i \partial x_j} = \frac{\partial}{\partial x_i} \left( \frac{\partial f}{\partial x_j} \right)
  \]

### Clairaut’s Theorem

- **Theorem**: Under certain conditions, the mixed partial derivatives are equal:

  \[
  \frac{\partial^2 f}{\partial x_i \partial x_j} = \frac{\partial^2 f}{\partial x_j \partial x_i}
  \]

### Example Function

- Consider \( f(x, y) = x^2 y^2 \).

  - First partial derivatives:
    - \( f'_x = 2x \cdot y^2 \)
    - \( f'_y = x^2 \cdot 2y \)

  - Second partial derivatives:
    - With respect to \( x \):
      - \( f''_{xx} = 2 \cdot y^2 \)
      - \( f''_{xy} = 2x \cdot 2y = 4xy \)
    - With respect to \( y \):
      - \( f''_{yx} = 2x \cdot 2y = 4xy \)
      - \( f''_{yy} = x^2 \cdot 2 \)

### Graphical Representation

- The surface plot of \( f(x, y) = x^2 y^2 \) shows how the function behaves over the \( xy \)-plane. 
- The plot highlights the curvature and where the rates of change (derivatives) vary with respect to \( x \) and \( y \).
```

---

```markdown
## Functions on \( \mathbb{R}^n \). Higher-order partial derivatives

### Definition

- **Hessian Matrix**: For a function \( f : \mathbb{R}^n \rightarrow \mathbb{R} \), the Hessian matrix \( \mathcal{H}_f \) is a symmetric \( (n \times n) \) matrix defined as:
  \[
  h_{i,j} = f_{x_ix_j}''
  \]

- **Significance**: The Hessian matrix is as crucial for optimization in \( \mathbb{R}^n \) as the second derivative is for functions on \( \mathbb{R} \).

  - **Optimization Conditions**:
    - "First derivative is zero and second derivative is positive leads to a minimum."
    - "Gradient vector is a null vector and Hessian matrix is positive definite implies a minimum."

### Example

- Given function:
  \[
  g(a, b, c) = a^2 - \frac{\sqrt{b}}{c}
  \]

- Hessian Matrix for \( g \):
  \[
  \mathcal{H}_g(a, b, c) = 
  \begin{pmatrix}
  2 & 0 & 0 \\
  0 & \frac{1}{4cb\sqrt{b}} & \frac{1}{2\sqrt{bc^2}} \\
  0 & \frac{1}{2\sqrt{bc^2}} & -\frac{2\sqrt{b}}{c^3} \\
  \end{pmatrix}
  \]

- Evaluating Hessian at \( (1, 4, -1) \):
  \[
  \mathcal{H}_g(1, 4, -1) = 
  \begin{pmatrix}
  2 & 0 & 0 \\
  0 & -\frac{1}{32} & \frac{1}{4} \\
  0 & \frac{1}{4} & 4 \\
  \end{pmatrix}
  \]
```

---

```markdown
# 02. Functions on \( \mathbb{R}^n \). Taylor Polynomials

## Definition: Taylor Polynomial of Degree 2

- **Taylor Polynomial of Degree 2**, \( P_2(X) \), around the point \( A \in \mathbb{R}^n \), for a given function \( f: \mathbb{R}^n \rightarrow \mathbb{R} \), provided its first two derivatives at \( A \) exist, is defined as:

  \[
  P_2(A) = f(A) + \nabla f(A) \cdot (X - A) + \frac{1}{2} (X - A)^T Hf(A)(X - A)
  \]

### Key Points:
- It’s a generalization of a Quadratic form (refer to Unit 3, slides 48 to 58).
- In \( \mathbb{R}^2 \), a Taylor polynomial of degree 2 is a conic section.

### Diagrams and Definitions:

Below is a diagram illustrating the sign of the difference between Taylor polynomials \( P_n(x) - P_1(x) \) and its relation to the derivative at point \( a \):

|                        | sign \((P_n(x) - P_1(x))\)    |                            |
|------------------------|-------------------------------|----------------------------|
| \( f'(a) > 0 \)        | \({+ \text{ if } x < a}\)     | \({- \text{ if } x > a}\)  |
|                        | ![Graph 1](sample-chart1)     |                            |
| \( f'(a) = 0 \)        | \({+ \text{ if } x = a}\)     | \({x = a}\)                |
|                        | ![Graph 2](sample-chart2)     |                            |
| \( f'(a) < 0 \)        | \({- \text{ if } x < a}\)     | \({+ \text{ if } x > a}\)  |
|                        | ![Graph 3](sample-chart3)     |                            |

- Each graph illustrates the behavior of function \( f \) and its linear approximation \( L \) around \( x = a \).

Practice this by solving **Practice Problem № 32, Unit 3** to understand the applications in \( \mathbb{R}^2 \).

```

---

```markdown
## 03 Unconstrained Optimization

### Core Concepts

- **Unconstrained Optimization**: Focuses on optimizing a function without any constraints.

### Objectives

- **Minimize Cost**: Decrease expenses to improve efficiency and profitability.
- **Maximize Profits**: Enhance revenue through strategic optimization of resources.

### Definitions

- **Optimization**: The process of making something as effective or functional as possible.

### Key Arguments

1. **Importance of Optimization**: 
   - Ensures resource efficiency.
   - Drives cost-effectiveness.
   - Maximizes financial returns.

2. **Strategies for Optimization**:
   - Streamline operations.
   - Adopt cost-saving technologies.
   - Implement performance metrics for continuous improvement.

### Concepts Explanation

- **Function Optimization**: 
  - **Objective Function**: The function you are trying to optimize (e.g., profit as a function of production).
  - **Gradient Descent**: A method to find the local minimum of a function. Initialize at a point and iterate in the steepest descent direction.
  - **Critical Points**: Points where the gradient (slope) of the function is zero. They can be potential minima or maxima.

### Examples

- **Profit Maximization**:
  - Define a profit function: \( P(x) = Revenue(x) - Cost(x) \)
  - Identify x values where the derivative \( \frac{dP}{dx} = 0 \) (Critical Points).
  - Determine whether they represent minima or maxima using second derivatives or other methods.

---

### Motivation and Encouragement

- **Do Good. Do Better**: Emphasizes continuous improvement and ethical considerations in optimization efforts.
```

---

```markdown
# 03. Unconstrained Optimization. Recap

## Note: Optimize Real Functions \( f: \mathbb{R} \to \mathbb{R} \)

### Core Concepts

- **The Golden Rule**: 
  - "Calculate the derivative and make the result equal to zero"
  
- **Finding Stationary Points**:
  - Equivalent to the Golden Rule: "Find the Stationary points"

### Definitions and Formulas

- **Stationary Point**:
  - A stationary point of \( f(x) \) is any point \( x = x_* \) having a horizontal tangent line, i.e., satisfying \( f'(x_*) = 0 \).

### Diagram Explanation

- The graph displays the function \( \pi(t) \).
- Key points on the graph:
  - At \( t = 78 \), we have \( \pi'(78) = 0 \) indicating a stationary point with a horizontal tangent.
  - Another stationary point is at \( t = 255 \) with \( \pi'(255) = 0 \).

### Key Arguments

- Stationary points are critical for understanding the optimization of real functions, as they indicate points where the function does not increase or decrease, leading to potential minima, maxima, or points of inflection.
```

---

```markdown
# 03. Unconstrained Optimization: Recap

## Definitions

- A point \( x = x_* \in D(f) \) is an **extreme point** (or extremum) of \( f \) if it is any of the following:

  - **Local (or relative) maximum**:
    \[
    \exists \delta > 0 \quad f(x_*) \geq f(x) \quad \forall x \in D(f) \cap (x_* - \delta, x_* + \delta).
    \]

  - **Local (or relative) minimum**:
    \[
    \exists \delta > 0 \quad f(x_*) \leq f(x) \quad \forall x \in D(f) \cap (x_* - \delta, x_* + \delta).
    \]

- A local maximum corresponding to the largest image in the range (if it exists) is called a **global maximum**, and a local minimum corresponding to the smallest image in the range (if it exists) is called a **global minimum**.
```

---

```markdown
# Unconstrained Optimization: Recap

## Core Concepts

- **Extreme Points**: These include stationary points, domain endpoints, or points of non-differentiability. 
  - Note: A maximum or minimum is not necessarily a stationary point.

## Key Definitions

- **Stationary Point**: A point at which the derivative is zero.
- **Local Maximum/Minimum**: The highest/lowest point in a small surrounding area.
- **Global Maximum/Minimum**: The highest/lowest point over the entire domain.

## Graph Explanation

- A graph of the function \( \pi(t) \) is depicted with the following key points:
  - **Local Minimum at \( t = 0 \)**
  - **Local Maximum at \( t = 78 \)**
  - **Global Minimum at \( t = 255 \)**
  - **Global Maximum at \( t = 365 \)**

- The curve has variations that show how maxima and minima can occur at different points within the domain.

## Mathematical Problem

- **Function**: The profit \( \pi(x) \) given by the formula:
  \[
  \pi(x) = -2.5x^2 + 47.5x - 85
  \]

- **Domain of \(\pi\)**: 
  \[
  D(\pi) = (0, 188.89)
  \]

- **Objective**: Optimize \(\pi(x)\).

## Explanation

- The function \( \pi(x) = -2.5x^2 + 47.5x - 85 \) is quadratic, indicating a parabola with its concave opening downwards.
- The task involves finding points of optimization (either minimum or maximum) within the given domain of \( D(\pi) \).

Remember to explore the derivative of \( \pi(x) \) to find the critical points for optimization.
```

---

```markdown
## 03. Unconstrained Optimization. Recap

### Second-Order Derivatives

- **Concept**: If \( f: \mathbb{R} \to \mathbb{R} \) has a stationary point at \( a \), and the second derivative of \( f \) exists at \( x = a \), then:

  - If \( f''(a) > 0 \): The stationary point will be a local minimum (possibly global as well).
  - If \( f''(a) < 0 \): The stationary point will be a local maximum (possibly global as well).
  - If \( f''(a) = 0 \): No conclusion can be drawn. It could be an inflection point.

### Example

- **Problem**: Classify the stationary points of \( \pi(x) = -2.5x^2 + 47.5x - 85 \).

  1. Compute the first derivative and set it to zero:
     \[
     \pi'(x) = -5x + 47.5 = 0 \implies x = 9.5
     \]
  
  2. Compute the second derivative:
     \[
     \pi''(x) = -5
     \]

  3. Evaluate the second derivative at the stationary point:
     \[
     \pi''(9.5) = -5 < 0
     \]
  
  4. Conclusion:
     - Since \( \pi''(9.5) < 0 \), \( 9.5 \) is a local maximum.
```

---

```markdown
## 03. Unconstrained Optimization on \( \mathbb{R}^n \)

### Definitions and Key Concepts:

- **Extreme Point (or Extremum):**  
  A point \( X = X_* \in D(f) \) is an extreme point of a function \( f: \mathbb{R}^n \rightarrow \mathbb{R} \) if it satisfies one of the following conditions:

  - **Local (or Relative) Maximum:**  
    \[
    \exists \delta > 0 \quad f(X_*) \geq f(X), \quad \forall X \in D(f) \cap B(X_*, \delta)
    \]

  - **Local (or Relative) Minimum:**  
    \[
    \exists \delta > 0 \quad f(X_*) \leq f(X), \quad \forall X \in D(f) \cap B(X_*, \delta)
    \]

- **Global Maximum/Minimum:**  
  - A **local maximum** corresponding to the largest value in the range (if it exists) is called a **global maximum**.  
  - A **local minimum** corresponding to the smallest value in the range (if it exists) is called a **global minimum**.

- **Extreme Points Characteristics:**
  - Extreme points can either be stationary points, domain endpoints, or points of non-differentiability.

- **Stationary Points Check:**  
  - It is necessary to verify if a stationary point is an extreme point.

Ensure to understand these concepts in the context of topology and the behaviors of functions in \(\mathbb{R}^n\).
```

---

```markdown
# 03. Unconstrained Optimization on \\( \mathbb{R}^n \\)

## Definition

- Let \\( A \in \mathbb{R}^n \\) be a given stationary point of \\( f: \mathbb{R}^n \rightarrow \mathbb{R} \\).
- \\( A \\) is called a **saddle point** of \\( f \\) if it is not an extreme point.

## Example

- Consider the hyperbolic paraboloid \\( h(x, y) = -x^2 + y^2 \\).

### Stationary Point

- Gradient: \\( \nabla h(x, y) = (-2x, 2y) = (0, 0) \iff x = y = 0 \\)

- \\( (0,0) \\) is a stationary point because the gradient equals zero at this point.

### Analysis of \\( (0,0) \\)

1. **Not a Minimum:**
   - \\( h(x, 0) = -x^2 < 0 = h(0, 0) \\)

2. **Not a Maximum:**
   - \\( h(0, y) = y^2 > 0 = h(0, 0) \\)

- Conclusion: \\( (0,0) \\) is not an extreme point, thus a saddle point.

### Diagram Description

- A 3D plot illustrates the function \\( h(x, y) = -x^2 + y^2 \\).
- The diagram shows:
  - A surface resembling a saddle.
  - The intersection of planes \\( x = 0 \\) and \\( y = 0 \\).
  - Exemplifies how \\( (0,0) \\) behaves as a saddle point (lower in one direction, higher in another).
```

---

```markdown
# 03. Unconstrained Optimization on ℝⁿ: Classification

## Theorem

- **Let** \( P \) **be a stationary point of** \( f: \mathbb{R}^n \to \mathbb{R} \), **and let’s consider** \( \mathcal{H}f(P) \). **Then:**
  - If \( \mathcal{H}f(P) \) is **positive definite**, \( P \) is a **local minimum** of \( f \).
  - If \( \mathcal{H}f(P) \) is **negative definite**, \( P \) is a **local maximum** of \( f \).
  - If \( \mathcal{H}f(P) \) is **indefinite**, \( P \) is a **saddle point** of \( f \).
  - If \( \mathcal{H}f(P) \) is **positive (or negative) semidefinite**, further analysis is needed.

## Examples

- **If** \( \nabla f(P) = \mathbf{0}_3 \) **and the eigenvalues of** \( \mathcal{H}f(P) \) **are** \( 1, \sqrt{2}, \text{and } e^{-1} \),
  - \( P \) is a **local minimum** of \( f \).

- **If** \( \nabla f(P) = \mathbf{0}_2 \) **and** \( \mathcal{H}f(P) = \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix} \),
  - \( P \) is a **saddle point** \((\lambda = 1 \pm \sqrt{2})\).

- **If** \( \nabla f(P) = \mathbf{0}_4 \) **and** \( \mathcal{H}f(P) = MDM^{-1} \),

  **where**

  \[
  D = \begin{pmatrix}
  -2 & 0 & 0 & 0 \\
  0 & -3 & 0 & 0 \\
  0 & 0 & -1 & 0 \\
  0 & 0 & 0 & -\frac{3}{2} \\
  \end{pmatrix}
  \]

  - \( P \) is a **local maximum**.
```

---

```markdown
# 03. Unconstrained Optimization on \( \mathbb{R}^n \). Matrices Again

## How to Classify a Matrix?

### Definitions
- **Matrix \( M \)**: A square matrix of size \( n \times n \) from the set \( \mathcal{M}_{n \times n} \).

### Classifying Positive and Negative Definite Matrices
- **Positive Definite**: 
  - \( X^T M X > 0 \) for all \( X \in \mathbb{R}^n, X \neq 0_n \)
  - All eigenvalues of \( M \) are \( > 0 \).
  - All leading principal minors of \( M \) are \( > 0 \).

- **Negative Definite**:
  - \( X^T M X < 0 \) for all \( X \in \mathbb{R}^n, X \neq 0_n \)
  - All eigenvalues of \( M \) are \( < 0 \).

### Determination Methods
- **Eigenvalues**:
  - Positive definite if all eigenvalues \( > 0 \).
  - Negative definite if all eigenvalues \( < 0 \).

- **Leading Principal Minors**:
  - Positive definite if all leading principal minors \( > 0 \).
  - The sign of the leading principal minors depends on the parity of the order:
    - \( \text{sign}(LPM_i(M)) = (-1)^i \).

### Classifying Positive and Negative Semidefinite Matrices
- **Positive Semidefinite**:
  - Use inequalities \( \geq \) instead of \( > \).

- **Negative Semidefinite**:
  - Use inequalities \( \leq \) instead of \( < \).
```

---

```markdown
# 03. Unconstrained Optimization on ℝⁿ

## Exercises

### Exercise 1
- **Task:** Check if \((-1,1)\) is a local minimum of \(g(x,y) = x^2 + 3y^2 - 2xy + 4x - 8y + 1\).

### Exercise 2
- **Context:** The units produced by a company follow a Cobb-Douglas function model.
- **Production Function:** 
  \[
  Q(K,L) = K^{\frac{1}{2}}L^{\frac{1}{4}}
  \]
  - **Variables:**
    - \(K \geq 0\): Units of Capital
    - \(L \geq 0\): Units of Labor

- **Selling Price:** Each unit produced is sold at 12 Thousand EUR.
- **Cost:**
  - Unit cost of capital: 1.2 Thousand EUR
  - Unit cost of labor: 600 EUR

- **Task:** Find, if they exist, the stationary points of the profit function and classify them.

### Diagram
- Illustration of a factory setting with machines operated by workers, representing the production process and input factors.
```

---

```markdown
# Study Notes

## Core Concept

- **Thank You Message**: The slide primarily serves as a conclusion or a sign-off, expressing gratitude for the audience's time and attention.

## Key Arguments or Reasoning

- **Acknowledgement**: Acknowledging the audience's participation is crucial in maintaining a positive rapport and closing sessions effectively.

## Example

- **Situational Application**: This type of slide is typically used at the end of presentations, lectures, or meetings to ensure that the audience feels appreciated for their engagement.

## Inspirational Message

- **Do Good. Do Better.**: This phrase suggests an encouragement for continuous improvement and ethical behavior, urging individuals to contribute positively to society and strive for excellence.

```
