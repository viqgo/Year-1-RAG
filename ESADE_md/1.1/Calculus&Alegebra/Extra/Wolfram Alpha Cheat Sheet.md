# Wolfram Alpha Cheat Sheet

```markdown
# Applied Mathematics for Business

## Wolfram Alpha Cheat Sheet

This guide provides an overview of using Wolfram Alpha for common calculations in Applied Mathematics for Business. It is not exhaustive but offers tested instructions as of October 2025.

### Basic Syntax

Wolfram Alpha can interpret both **natural language** and **symbolic expressions**:

- **Natural Language**: Enables using full sentences or simple mathematical expressions.
- **Math Input**: Preferred for entering structured mathematical expressions.

### Examples

These examples showcase how to query Wolfram Alpha:

1. **Solving Equations**: Find the result of the expression by solving for a variable.
   - `solve 2x + 5 = 11 for x`

2. **Derivatives**: Calculate the derivative of a function.
   - `derivative of x^3 * sin(x)`

3. **System of Equations**: Solve simultaneous equations.
   - `x^2 + 3x - 4 = 0, y = 2x + 1`

### Algebra and Expressions

Wolfram Alpha can handle various algebraic tasks. Here are some example prompts:

1. **Solve an Equation**:
   - Solve a quadratic equation: `solve 3x^2 - 5x + 2 = 0`
   - Isolate a variable in an equation: `isolate P in A = P(1+rt)`

2. **System of Equations**:
   - Solve two equations: `solve {x + y = 2, 2x - y = 3}`
   - Another example: `solve x + y = 10, 2x - y = 5`

### Key Tips

- Use the built-in help feature by typing a question mark followed by the topic, e.g., `integration?`.
- If a prompt is not understood, trying different phrasing or consulting the help feature might resolve the issue.
```

---

```markdown
# Applied Mathematics for Business

## Core Concepts and Explanations

### Simplifying Expressions

- **Simplify an Expression**: Simplify \(\frac{x^3 - x^2}{x^2}\).

### Polynomial Operations

- **Factorize a Polynomial**: 
  - Example: Factor \(x^3 - 3x^2 + 3x - 1\).

- **Expand a Polynomial**:
  - Example: Expand \((x-1)^3\).

### Roots of a Polynomial

- **Find the Roots of a Polynomial**:
  - Example: Roots of \(x^3 + 3x^2 - 2\).
  - Solve \(x^3 + 3x^2 - 2 == 0\).

Note: Using "==" is often more effective when solving equations as it gives a clearer intention to computational tools.

## Matrices and Linear Algebra

### Matrix Operations

- **Define a Matrix**: \(\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\).

- **Matrix Transpose**: Transpose \(\begin{bmatrix} -1 & 2 & -4 \\ \pi & \frac{3}{2} & 4 \end{bmatrix}\).

- **Matrix Product**: 
  - Example: \(\begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix} \times \begin{bmatrix} 2 & 5 & 0 \\ -2 & 1 & 2 \end{bmatrix}\).

### Determinant and Inverses

- **Determinant**:
  - Example a: \(\det \begin{bmatrix} a & 2 & 3 \\ 3 & a & 4 \\ 1 & -1 & 3 \end{bmatrix}\).
  - Example b: Solve \(\det \begin{bmatrix} a & 2 & 3 \\ 3 & a & 4 \\ 1 & -1 & 3 \end{bmatrix} == 0\) for \(a\).

- **Inverse Matrix**: Inverse \(\begin{bmatrix} 1 & 2 & 3 & a \\ 3 & -1 & a & 4 \\ a & b & 0 & 1 \\ -a & 0 & 1 & 0 \end{bmatrix}\).

### Diagonalization

- **Eigenvalues**:
  - Example: Eigenvalues of \(\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\).

- **Eigenvectors**:
  - Example: Eigenvectors of \(\begin{bmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \\ 0 & 1 & -1 \end{bmatrix}\).

Note: Computational tools often handle Complex numbers along with Real numbers.

- **Eigensystem**:
  - Example: Eigensystem of \(\begin{bmatrix} 1 & 0 & -1 \\ 0 & 4 & 2 \\ -1 & 2 & 3 \end{bmatrix}\).

- **Characteristic Polynomial**:
  - Example: Characteristic Polynomial of \(\begin{bmatrix} 1 & 0 & -1 \\ 0 & 4 & 2 \\ -1 & 2 & 3 \end{bmatrix}\).

- **Solving Characteristic Polynomial**:
  - Example: Solve characteristic polynomial \(\begin{bmatrix} 1 & 0 & -1 \\ 0 & 4 & 2 \\ -1 & 2 & 3 \end{bmatrix} == 0\).

- **Diagonalize a Matrix**:
  - Example: Diagonalize \(\begin{bmatrix} 1 & 0 & -1 \\ 0 & 4 & 2 \\ -1 & 2 & 3 \end{bmatrix}\).
```

---

## One-Variable Calculus

### Functions
1. **Plotting Functions**: Often, you can plot a graph by simply inputting the function. For example:  
   - `floor(x - 2x^2)`
   - `piecewise[{{x - 3 , x < 0}, {x^2 - 2, x > 0 and x <= 4}, {log(x), x > 4}}]`

### Plotting Examples
1. **Plotting a Given Range**:  
   - Plot `sin(x)` from `-2π` to `2π`.

2. **Plotting Multiple Functions**:  
   - Plot `x^2` and `2x + 1`.

3. **Plotting 3D Surfaces**:  
   - Plot `x^2 + y^2`.

4. **Plotting Regions**:  
   - Plot the region defined by `x^2 + y^2 < 4` and `y > x`.

5. **Level Curves of a Function**:  
   - **Contour Plot**: `x^2 - y^2 + 3*x*y`.  
     - Note: Contour plots only indicate curves by color code, not specific levels.  
   - **Plotted Levels**:  
     - \( x^2 - y^2 + 3x \cdot y = -6 \)  
     - \( x^2 - y^2 + 3x \cdot y = -3 \)  
     - \( x^2 - y^2 + 3x \cdot y = 0 \)  
     - \( x^2 - y^2 + 3x \cdot y = 3 \)  
     - \( x^2 - y^2 + 3x \cdot y = 6 \)

6. **Piecewise Function Example**:  
   Plot `Piecewise[{{x - 3, x < 0}, {x^2 - 2, 0 < x <= 4}, {log(x), x > 4}}]` for \( x \) between -2 and 5.

   - **Note**: For piecewise functions, use "MATH INPUT" since natural language may not work. Always try different inputs if one fails.

### Limits
1. **Calculating Limits**:  
   - \( \lim_{n \to \infty} (1 + \frac{1}{n})^n \)
   - \( \lim_{x \to 3} \frac{1}{x - 3} \)
   - **Left Limit**: \( \lim_{x \to 3^-} \frac{1}{x - 3} \)
   - **Right Limit**: \( \lim_{x \to 4^+} x^2 - 3x + \frac{2}{1-x} \)

---

# Applied Mathematics for Business

## Derivatives

1. **Derivative Calculations:**
   - Find the derivative of \( x^2 \cdot e^x \).
   - Differentiate: \( \frac{d}{dx}\left( x^2 + 3x - 2\log(x) \right) \).
   - Determine the second derivative of \( \sin(x^2) \).
   - Compute the fifth derivative of \( e^x \cdot \sin(x) - x^7 \).
   - Solve \( \frac{d}{dx}(x^2 - 3\log(x)) = 0 \) for \( x \).

   **Note:** Use parentheses wisely when entering expressions into tools like Wolfram Alpha to avoid errors or unexpected results. \( \log \) generally refers to the natural logarithm with base \( e \).

2. **Logarithms:**
   - When using a logarithm with a different base, denote it explicitly, e.g., \( \log_{10}(x) \).

## Taylor Polynomials and Series

1. **Taylor Polynomial of Order 4:**
   - Calculate the Taylor polynomial of order 4 for \( e^x - 3\log(x+1) \) at \( x = 0 \).

   **Note:** Ensure correct usage of parentheses and spaces. Small differences in input syntax can lead to different results.

2. **Taylor Series:**
   - Find the Taylor series for \( e^x - 3\log(x+1) \) at \( x = 0 \).

   **Note:** Specifying the order of the Taylor polynomial can be crucial, although some tools decide the order in certain cases.

## Integrals

1. **Indefinite Integral:**
   - Integrate \( x^2 \cdot e^{2x} \).

   **Note:** Indefinite integral results include a "+ constant" term. Some tools offer step-by-step solutions for better understanding.

2. **Definite Integral:**
   - Evaluate the integral of \( x^7 - \log(x^2) \) from 0 to 1.

   **Note:** Step-by-step solutions for integrals can be accessed via various online tools.

---

# Applied Mathematics for Business

## Partial Derivatives

- **Examples of Partial Derivatives:**
  - \( \frac{\partial}{\partial x} \log(x) - \frac{e^x}{y^2-3} \)
  - \( D[e^{xy} - 3x^2 + 2yx, x] \)
  - \( D[e^{xy} - 3x^2 + 2yx, \{y, 2\}] \)
  - \( D[e^{xy} - 3x^2 + 2yx, x, y] \)

- **Remark:**
  - Using "D" is more versatile than just referring to "partial derivatives" but it's sometimes more intuitive to use:
    - \( \frac{\partial}{\partial x} f(x, y) \)
    - \( \frac{\partial}{\partial y} f(x, y) \)

- **Further Examples:**
  - \( \frac{d}{dx} \left( \frac{d}{dy} x^2 + 3x - 2\log(x) \cdot y \right) \)
  - \(\nabla (x^2 + 3x - 2\log(x)\cdot y)\)
  - Gradient: \( x^2 + 2xy - y^3 \)
  - Gradient: \( y \cdot x^2 + 3x - 2e^x \cdot y \)

- **Remark:**
  - An omitted "of" might result in correct results but often triggers a warning sign.

- **Hessian Matrix:**
  - \( y \cdot x^2 + 3x - 2e^x \cdot y \)

## Optimization

- **Maximization Problems:**
  - Maximize \( x(100 - x) \)
  - Maximize \( xy \) subject to \( x + y = 10 \)
  - Optimize \( xy \) subject to \( x^2 + y^2 = 10 \)
  - Extrema of \( xy - x^2 \) subject to \( x^2 + y^2 = 10 \)

## Double Integrals

- **Double Integral Example:**
  - Compute double integral \( \int_{0}^{3} \int_{0}^{2} x \cdot y^2 \, dx \, dy \)

- **Remark:**
  - If the limits of integration are not numerical, the "double integral" prompt might fail. Alternatives include repeating the command or switching to "integrate."

- **Example with Non-Numerical Limits:**
  - Integrate \( x \cdot y^2 \) for \( x = y^2 \) to \( y-3 \), \( y = 0 \) to \( 2 \)

---

```markdown
# Applied Mathematics for Business

## Key Examples and Applications

### Loan Payment Calculation

- **Problem:** Calculate monthly payments for a loan.
- **Example:** You are considering a loan of 35,000 EUR to buy a car. The usual interest rate for car loans is about 8.5%, and the typical loan period is 5 years.
- **Wolfram Alpha Query:** `loan payment for 35000 at 8.5% over 5 years`.

### Currency Conversion

- **Problem:** Determine affordability of a meal in a foreign currency.
- **Example:** While visiting Japan, you find a restaurant that offers lunch menus for 1500 JPY. You need to know if this price is affordable in EUR.
- **Wolfram Alpha Query:** `convert 1500 JPY to EUR`.

### Chemistry Reference

- **Problem:** Need to find the atomic symbol for a specific element.
- **Example:** You're solving a crossword puzzle and need the atomic symbol for silver.
- **Wolfram Alpha Query:** `atomic symbol for silver`.

### Language and Creativity

- **Problem:** Finding words that rhyme for creative writing.
- **Example:** You are writing a poem and need words that rhyme with "love".
- **Wolfram Alpha Query:** `words that rhyme with love`.
```
