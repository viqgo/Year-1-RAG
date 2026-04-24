# Unit 4. Applied Problems 01 with solutions

```markdown
# Unit 4. Introduction to Multivariable Calculus

## Applied Problems 01 with Solutions

**Problem Questions**

1. **Supply and Demand Functions:**
   - Supply: \(.q_{\text{sup}} = 2p^2\)
   - Demand: \( q_{\text{dem}} = 64p^{-3} \)
   - Find the equilibrium price and quantity where supply equals demand.

2. **Graph and Asymptotes:**
   - Diagram displays the graph of \( f(x) \) and its asymptotes (dashed red lines).

### Questions:

#### a) Calculate the following limits, justifying the answers:
   - **(i)** \( \lim_{x \to 3^-} f(x) \)
   - **(ii)** \( \lim_{x \to -2^+} (f(x) - 1) \)
   - **(iii)** \( \lim_{x \to 0} f(x) \)
   - **(iv)** \( \lim_{x \to +\infty} \frac{1}{f(x)} \)

#### b) Determine using the graph:
   - Intervals of continuity of \( f(x) \).
   - Types of discontinuity, if any.
   - Increasing and decreasing intervals.
   - Absolute and relative maxima or minima, if any.
   - Given \( f(-2) = 2 \) and \( f(5) = 1 \).

#### c) At which point is \( f(x) \) continuous but not differentiable?
```

---

```markdown
# Calculus and Algebra Study Notes

## Problem 3: Cost Function for Water Contamination

**Function:**  
\[ C(x) = \frac{75,000x}{100-x} \]  
- **x**: percentage of contamination eliminated

### Parts:
a) **Domain of the Cost Function:**
   - **Mathematical Domain**: \( x \in [0, 100) \)
   - **Contextual Domain**: \( x \in [0, 100) \) (cannot eliminate more than 100% contamination)

b) **Cost of Eliminating 50% of Contamination**:
   - Substitute \( x = 50 \) in \( C(x) \)

c) **Percentage Eliminated with €20,000**:
   - Solve \( C(x) = 20,000 \) for \( x \)

d) **Proof of Increasing Function:**
   - Check the derivative \( C'(x) > 0 \) in the domain

e) **Evaluate the Limit:**
   - Calculate \(\lim_{x \to 100^-} C(x)\)

## Problem 4: Piecewise Function Analysis

**Function Definition:**  
\[ f(x) = 
   \begin{cases} 
   x^2, & \text{if } x \leq 2 \\
   \frac{1}{x} - 1, & \text{if } x > 2 
   \end{cases}
\]

### Parts:
- **Graph Sketch**: Visual representation required.
- **Domain**: \( x \in (-\infty, \infty) \)
- **Range**: Calculated based on limits of each piece
- **Continuity and Differentiability**: Check at the boundary \( x = 2 \)
- **Monotonicity**: Determine if function is increasing or decreasing

## Problem 5: Finding Domain and Range

### Function Definition:  
\[ f(x) = 
   \begin{cases} 
   x^2 - 4, & \text{if } x < 3 \\
   \sqrt{x - 2} + a, & \text{if } 3 \leq x \leq 6 \\
   \ln(x - 5) + b, & \text{if } x > 6 
   \end{cases}
\]

### Given Graph Analysis:

a) **Specific Values \( a = 1 \) and \( b = 2 \):**
   - Find the domain and range from the graph representation

b) **Continuity at \( x = 3 \) and \( x = 6 \):** 
   - Solve for \( a \) and \( b \) using limits and continuity criteria

c) **Derivatives \( f'(0) \) and \( f'(6) \):** 
   - Use normal derivative rules in specific intervals

### Graph Description:
Visual trends and behaviors at different intervals \( x < 3 \), \( 3 \leq x \leq 6 \), and \( x > 6 \).
```

---

```markdown
## Study Notes

### Problem 6

#### Function Definition

Let \( f(x) \) be defined as:

- \( \frac{x-4}{x-3} \) if \( x \leq -3 \)
- \( a(x-3) \) if \( -3 < x < 2 \)
- \( \frac{x-4}{(x-5)^2} - b \) if \( 2 \leq x \)

#### Tasks

a) **For \( a = 1 \) and \( b = 7 \) (depicted in the graph), find the domain and range of \( f(x) \).**

- **Domain:** Identify all \( x \) for which \( f(x) \) is defined.
- **Range:** Determine the set of all possible \( f(x) \) values.

b) **Find the values of \( a \) and \( b \) such that \( f(x) \) is continuous everywhere.**

- **Continuity Condition:** Ensure the function has no jumps, infinite discontinuities, or removable discontinuities.

c) **For the values of \( a \) and \( b \) calculated, find the values of \( x \) such that \( f'(x) \) does not exist.**

- **Differentiability Check:** Examine points where the derivative does not exist, including cusp points or other non-differentiable transitions.

---

### Problem 7

#### Taylor Polynomial

- **Given:** The seventh-order Taylor polynomial of a function \( f(x) \) at \( a = 4 \) is
  \[
  P_7(x) = -2(x-4) - 3(x-4)^7
  \]

- **Task:** Graph the tangent line of \( f(x) \) at point \( a = 4 \) and sketch the graph of \( f(x) \) nearby.

  - **Tangent Line:** The linear approximation at \( x = 4 \).

---

### Problem 8

#### Taylor Polynomial for Reciprocal Function

- **Given:** Find the fourth-degree Taylor polynomial of \( f(x) = \frac{1}{x} \) at \( x = 1 \).

- **Graphing Task:** Compare both the function and Taylor polynomial for \( 0.2 < x < 3 \) using Wolfram Alpha.

---

### Graph Analysis

**Graph Description:** A piecewise function covering different intervals with specific behavior in each, useful for visually assessing continuity, differentiability, and specific values.

---

#### Key Concepts

- **Domain & Range:** Fundamental notions in understanding where a function is defined and what values it can achieve.
- **Continuity & Differentiability:** Core calculus concepts that describe smoothness and rate of change of functions.
- **Taylor Polynomials:** Approximations of functions near a point with a given degree of accuracy.

---

### Example Workflow

1. Analyze piecewise function.
2. Ensure function’s continuity by setting constraints on parameters.
3. Determine differentiability by evaluating the derivative across each interval.
4. Utilize Taylor polynomial for approximation, visualizing via graphical tools.

---
```

---

```markdown
# Calculus and Algebra Study Notes

## Problem Answers

### Problem 1: Equilibrium in Supply and Demand

- **Equilibrium Condition**: Equilibrium is reached when the quantity supplied equals quantity demanded, \( q_{\text{sup}} = q_{\text{dem}} \).

- **Equation**: 
  \[
  2p^2 = 64p - 3
  \]

- **Solution**: 
  - Multiply the equation by \( p^3 \): \( 2p^5 = 64 \).
  - Solve \( p^5 = 32 \), yielding \( p = 2 \) monetary units.
  - At this price:
    - Quantity supplied and demanded: \( q_{\text{sup}} = 2(2^2) = 8 \)
    - Quantity demanded: \( q_{\text{dem}} = \frac{64}{2+3} = 8 \) quantity units.

### Problem 2: Function Analysis

#### Asymptotes and Limits

- **Graph Observations**:
  - **Vertical Asymptote at \( x = 3 \)**:
    \[
    \lim_{x \to 3^+} f(x) = +\infty
    \]
  - **Limit at \( x = -2 \)**:
    \[
    \lim_{x \to -2^+} (f(x) - 1) = 1
    \]
  - **Horizontal Asymptotes**:
    - As \( x \to -\infty \):
      \[
      \lim_{x \to -\infty} f(x) = 0
      \]
    - As \( x \to +\infty \):
      \[
      \lim_{x \to +\infty} \frac{1}{f(x)} = \frac{1}{2}
      \]

#### Continuity and Discontinuities

- **Discontinuity Points**:
  - **Jump Discontinuity**:
    - \( x = -2 \): \( \lim_{x \to -2^-} f(x) = 3 \), \( \lim_{x \to -2^+} f(x) = 2 \)
    - \( x = 5 \): \( \lim_{x \to 5^-} f(x) \approx 0.5 \), \( \lim_{x \to 5^+} f(x) = 1 \)
  - **Asymptotic Discontinuity**: \( x = 3 \) (\( \lim_{x \to 3^+} f(x) = +\infty \))

- **Continuity**:
  - Function \( f(x) \) is continuous for \( x \in \mathbb{R} \setminus \{-2, 3, 5\} \).

#### Function Behavior

- **Increasing Intervals**: \( x \in (-\infty, -2) \cup (0, 3) \cup (5, \infty) \)
- **Decreasing Intervals**: \( x \in (-2, 0) \cup (3, 5) \)

- **Extreme Values**:
  - Minimum Value: 0 at \( x = 0 \), global and local minimum.
  - No absolute maximum.

#### Differentiability

- **Point of Non-Differentiability**:
  - Continuous but not differentiable at \( x = 0 \).
```

---

```markdown
### 3. Cost Function Analysis

#### a) Domain of the Cost Function
- The cost function's mathematical domain is \( \mathbb{R} \setminus \{100\} \).
- Contextual domain: \( [0, 100) \) since \( x \) represents the percentage of contaminated water eliminated.

#### b) Cost of Eliminating 50% Contamination
- Calculating \( C(50) \):
  \[
  C(50) = \frac{75 \,000 \times 50}{50} = 75 \,000 \, €
  \]

#### c) Solving for \( x \) in the Cost Equation
- Solve \( \frac{75 \,000x}{100-x} = 20 \,000 \):
  \[
  75 \,000x = 20 \,000 \times (100-x) \implies 75 \,000x = 2 \,000 \,000 - 20 \,000x
  \]
  \[
  95 \,000x = 2 \,000 \,000 \implies x \approx 21.05
  \]
- Approximately 21.05% of contaminated water can be eliminated.

#### d) Proving the Cost Function is Increasing
- Using the derivative:
  \[
  C'(x) = \frac{75 \,000(100-x) - 75 \,000x(-1)}{(100-x)^2} = \frac{7 \,500 \,000}{(100-x)^2}
  \]
- \( C'(x) \) is positive for any \( x \in \text{Dom}(C) \), meaning the cost function is increasing.

#### e) Limit at \( x \to 100 \)
- Limit analysis:
  \[
  \lim_{x \to 100} C(x) = +\infty 
  \]
- Conclusion: It is impossible to eliminate all contaminated water due to infinitely increasing cost.

### 4. Shape and Continuity of \( f(x) \)

- **Function Definition**: The graph shows \( f(x) \) as a parabola for \( x \leq 2 \) and a hyperbola for \( x > 2 \).

#### a) Domain and Range
- Domain: \( \text{Dom}(f) = \mathbb{R} \).
- Range:
  - For \( x \leq 2 \): \( f(x) \) covers \( [0, \infty) \).
  - For \( x > 2 \): \( f(x) \) covers \( (-1, -\frac{1}{2}) \cup [0, \infty) \).

#### b) Continuity Analysis
- \( f(x) \) is continuous except at \( x = 2 \).
  - Limits:
    \[
    \lim_{x \to 2^-} x^2 = 4, \quad \lim_{x \to 2^+} f(x) = \lim_{x \to 2^+} \frac{1}{x} - 1 = -\frac{1}{2}
    \]
- Conclusion: Discontinuity at \( x = 2 \) is a jump discontinuity.

#### c) Graph Description
- **Graph**: The diagram on WolframAlpha shows a parabola transitioning to a hyperbola.

```

---

```markdown
# Calculus and Algebra Study Notes

## Differentiability and Growth

### Differentiability
- **Function**: \( f(x) \)
- **Behavior**: Each piece of \( f(x) \) is differentiable. However, \( f(x) \) is not continuous at \( x=2 \), so \( f(x) \) is differentiable if \( x \in \mathbb{R} \setminus \{2\} \).

### Growth Analysis using Derivative
- **Function**:
  \[
  f(x) = 
  \begin{cases} 
  x^2 & \text{if } x \leq 2 \\
  \frac{1}{x-1} & \text{if } x > 2 
  \end{cases}
  \]
- **Derivative**:
  \[
  f'(x) = 
  \begin{cases} 
  2x & \text{if } x < 2 \\
  -\frac{1}{x^2} & \text{if } x > 2 
  \end{cases}
  \]
- **Growth**:
  - Increase: \( x \in (0,2) \)
  - Decrease: \( x \in (-\infty,0) \cup (2,+\infty) \)

## Domain and Range Analysis

### Problem 5

#### a) Domain and Range
- **Domain**: \( \text{Dom}(f) = \mathbb{R} \)
- **Range**: From the graph, the minimum value of \( f(x) \) is \(-4\) at \( x=0 \), and \( f(x) \) does not reach a maximum value. Therefore, \( \text{Range}(f) = [-4, \infty) \).

#### Continuity at Specific Points
- **\( x=3 \)**:
  - \( \lim_{x \to 3^-} f(x) = 5 \)
  - To be continuous: \( 1 + a = 5 \Rightarrow a = 4 \)
- **\( x=6 \)**:
  - \( \lim_{x \to 6^+} f(x) = b \)
  - To be continuous: \( 2 + a = 6 \Rightarrow b = 6 \)

#### b) Differentiability
- **Derivative**:
  \[
  f(x) = x^2 - 4 \text{ for } x \in (-\infty,3)
  \]
  \[
  f'(x) = 2x \Rightarrow f'(0) = 0
  \]
- **\( x=6 \)**:
  - \( \lim_{x \to 6^-} f'(x) = \frac{1}{4} \)
  - \( \lim_{x \to 6^+} f'(x) = 1 \)
  - \( f'(6) \) does not exist.

### Problem 6

#### a) Domain and Range
- **Domain**: \( \text{Dom}(f) = \mathbb{R} \)
- **Range**: From the graph, the minimum value of \( f(x) \) is \(-7\) at \( x=5 \), and \( f(x) \) does not reach a maximum value. Therefore, \( \text{Range}(f) = [-7, \infty) \).

#### b) Continuity at Specific Points
- **\( x=-3 \)**:
  - \( \lim_{x \to -3^-} f(x) = \frac{7}{6} \)
  - To be continuous: \( a = \frac{49}{36} \)
- **\( x=2 \)**:
  - \( \lim_{x \to 2^-} f(x) = \frac{49}{72} \)
  - \( 9 - b = \frac{49}{72} \Rightarrow b = \frac{599}{72} \approx 8.32 \)
- **Conclusion**: \( f(x) \) is continuous at \( x=-3 \) and \( x=2 \) with \( a = \frac{49}{36} \) and \( b = \frac{599}{72} \).
```

---

```markdown
**Concepts and Calculations**

1. **Derivative Conditions for \( f'(x) \):**
   - For \( x = -3 \) and \( x = 2 \):
     - If \( x < -3 \): 
       \[
       f'(x) = \frac{x - 3}{36(x-4)^2} - \frac{49}{36(x-4)^2} = \frac{1}{36}
       \]
     - If \(-3 < x < 2\): 
       \[
       \lim_{x \to -3^+} \frac{1}{(x-3)^2} = \frac{1}{36} \neq \lim_{x \to x^-} \frac{49}{36(x-4)^2} = \frac{1}{36}
       \]
     - If \( x = 2 \): 
       - \( f'(-3) \) does not exist.
       - \( \lim_{x \to 2^+} (x-5) = -6 \), \( f'(2) \) does not exist either.
       
2. **Points of Inflection:**
   - Write \( P_7(x) \) as \( P_1(x) - 3(x-4)^7 \).
   - The sign change of \( f(x) - P_1(x) \) indicates an inflection point.
   - Two cases distinguished for \( x \) near 4:
     - If \( x > 4 \) (close to 4):
       \[
       x - 4 > 0 \Rightarrow -3(x-4)^7 < 0 
       \]
       - Concave downwards.
     - If \( x < 4 \) (close to 4):
       \[
       x - 4 < 0 \Rightarrow -3(x-4)^7 > 0 
       \]
       - Concave upwards.
   - Conclusion: At \( x = 4 \), \( f(x) \) has an inflection point transitioning from concave upwards to downwards.

**Graph Illustration**

- The graph highlights the inflection at \( x = 4 \).
- Shows distinction between \( f(x) \) and \( P_1(x) \).

**Taylor Polynomial Derivation**

- To find the fourth-degree Taylor polynomial of \( f(x) = \frac{1}{x} \) at \( x = 1 \):
  - Derivatives:
    \[
    f'(x) = -\frac{1}{x^2}, \quad f''(x) = \frac{2}{x^3}, \quad f'''(x) = -\frac{6}{x^4}, \quad f^{(4)}(x) = \frac{24}{x^5}
    \]
  - At \( x = 1 \):
    - \( f'(1) = -1 \)
    - \( f''(1) = 2 \)
    - \( f'''(1) = -6 \)
    - \( f^{(4)}(1) = 24 \)

Page 7
```

---

```markdown
# Calculus and Algebra

## Taylor Polynomial

### Core Concept
The Taylor polynomial is a powerful tool used to approximate functions near a specific point. In this case, we are examining a fourth-degree Taylor polynomial.

### Definition
A Taylor polynomial of degree \( n \) for a function \( f(x) \) centered at \( a \) is given by:

\[ 
P_n(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n 
\]

### Example
For the function \( f(x) = \frac{1}{x} \), we construct the fourth-degree Taylor polynomial centered at \( x = 1 \):

\[ 
P_4(x) = 1 - (x-1) + (x-1)^2 - (x-1)^3 + (x-1)^4 
\]

### Explanation
- **\( f(x) = \frac{1}{x} \)**: This is the function we are approximating.
- **\( P_4(x) \)**: Represents the Taylor polynomial of the 4th degree.
- **Plot Comparison**: When plotted, the Taylor polynomial approximates \( f(x) \) closely near \( x = 1 \).

### Formula and Meaning
The formula provided for \( P_4(x) \) includes alternating signs. This pattern indicates negative and positive contributions from higher degree terms, affecting the precision of approximation in different segments of the domain.

### Visualization Insight
Using tools like Wolfram Alpha, visualizing the function alongside its polynomial approximation provides intuitive understanding of approximation limits and convergence behavior.
```
