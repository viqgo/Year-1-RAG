# Unit 2. Applied Problems 04 with solutions

```markdown
# Calculus and Algebra - Study Notes

## Unit 2: Foundations of Mathematical Thinking

### Applied Problems 04 with Solutions

#### Geometry

1. **Given Points in ℝ³:**
   - **Points:** 𝐴=(1, 2, 3), 𝐵=(4, 5, 6), 𝐶=(2, −1, 0)
   - **Tasks:**
     a) Find the equations of the lines defined by pairs of points: 𝐴 and 𝐵, 𝐴 and 𝐶, and 𝐶 and 𝐵.
     b) Determine the general equation of the hyperplane defined by points 𝐴, 𝐵, and 𝐶.

2. **Understanding Planes and Hyperplanes:**
   a) Explain why three points in ℝⁿ (n ≥ 3) might not define a plane of dimension 2.
   b) Identify the values of 𝑎 for which points 𝑃=(1, 0, 0), 𝑄=(0, 1, 𝑎), and 𝑅=(-1, 2, 3/2) do not define a hyperplane.
   c) For 𝑎=1, provide the general equation of the hyperplane formed by points 𝑃, 𝑄, and 𝑅, if feasible.

3. **Hyperplanes in ℝ⁴:**
   - **Hyperplane Equations:**
     - 𝜋₁: 2𝑥 + 𝑦 − 𝑧 + 𝑡 = 5
     - 𝜋₂: 𝑥 + 𝑦 = 2
     - 𝜋₃: −𝑥 + 3𝑦 + 4𝑧 + 𝑡 = 8
   - **Tasks:**
     a) Determine the dimension of each hyperplane.
     b) Find, if possible, the vector equation of the line 𝑟 that intersects all three hyperplanes. The equation should be of the form:

\[
  r = \{ (p_1, p_2, p_3, p_4) + \lambda(v_1, v_2, v_3, v_4) \mid \lambda \in \mathbb{R} \}
\]

   - Where \( p = (p_1, p_2, p_3, p_4) \) is a point on 𝑟 and \( v = (v_1, v_2, v_3, v_4) \) is the direction vector of 𝑟.
```

---

```markdown
# Calculus and Algebra Study Notes

## Geometry

### Problem Answers

#### 1. Lines and Planes

**a) Equations of Lines**

1. **Line defined by A and B**:
   - **Point**: A
   - **Vector**: \( B - A = (4-1, 5-2, 6-3) = (3, 3, 3) \)
   - **Vector Equation**: 
     \[
     (x, y, z) = (1, 2, 3) + \lambda(3, 3, 3), \quad \lambda \in \mathbb{R}
     \]

2. **Line defined by A and C**:
   - **Point**: A
   - **Vector**: \( C - A = (2-1, -1-2, 0-3) = (1, -3, -3) \)
   - **Parametric Equations**:
     \[
     \begin{cases}
     x = 1 + \lambda \\
     y = 2 - 3\lambda \\
     z = 3 - 3\lambda
     \end{cases}, \quad \lambda \in \mathbb{R}
     \]
   - Note: Independent terms are coordinates of point \( A \), coefficients of \( \lambda \) are components of vector \( v \).

3. **Line defined by B and C**:
   - **Point**: C
   - **Vector**: \( C - B = (2-4, -1-5, 0-6) = (-2, -6, -6) \)
   - **Cartesian Equations**:
     \[
     \begin{cases}
     x = 2 - 2\lambda \\
     y = -1 - 6\lambda \\
     z = 0 - 6\lambda
     \end{cases}
     \]
     \[
     \Rightarrow 
     \frac{x-2}{-2} = \frac{y+1}{-6} = \frac{z-0}{-6}
     \]
   - Note: Subtracted numbers are coordinates of point \( C \), denominators are components of vector \( w \).

**b) Equation of the Plane**

- **Point**: \( A = (1, 2, 3) \)
- **Vectors**: \( v = (1, -3, -3) \), \( w = (-2, -6, -6) \)
- **Plane Equation**:
  \[
  \{(x, y, z) \in \mathbb{R}^3 \mid (x, y, z) = A + \lambda v + \mu w, \, \lambda, \mu \in \mathbb{R} \}
  \]
- **System of Equations**:
  \[
  \begin{cases}
  x = 1 + \lambda - 2\mu \\
  y = 2 - 3\lambda - 6\mu \\
  z = 3 - 3\lambda - 6\mu
  \end{cases}
  \]
- **Solution Condition**:
  \[
  y - 2 = z - 3 \quad \text{or equivalently,} \quad y - z + 1 = 0
  \]

```

---

```markdown

# Calculus and Algebra: Key Concepts

## Hyperplanes and Alignment

1. **Hyperplane in ℝ³:**
   - A hyperplane in ℝ³ requires two different directions.
   - **Alignment Condition:** The points must be aligned; for point Q to not define a hyperplane with P and R, Q must be on the line defined by P and R.

2. **Equation for Alignment:**
   - The equation to align points \( P, Q, \) and \( R \) is given by:
     \[
     Q = P + \lambda(R - P)
     \]
   - This results in the system of equations:
     \[
     \begin{cases}
     0 = 1 - 2\lambda \\
     1 = 0 + 2\lambda \\
     a = 0 + \frac{3}{2}\lambda 
     \end{cases}
     \]
   - Solutions yield \( \lambda = \frac{1}{2} \), and \( a = \frac{3}{4} \).

3. **Example Calculation:**
   - For \( a = 1 \), point \( Q = (0, 1, 1) \):
     - Vectors:
       \[
       v = Q - P = (-1, 1, 1), \quad w = R - Q = (-1, 1, \frac{1}{2})
       \]
     - Equations for the hyperplane:
       \[
       \begin{cases}
       x = 1 - \lambda - \mu \\
       y = \lambda + \mu \\
       z = \lambda - \frac{1}{2}\mu 
       \end{cases}
       \]
     - Solving yields:
       \[
       x + y - 1 = 0
       \]

## Dimension and Hyperplanes in ℝ⁴

1. **Dimension of Hyperplanes:**
   - In ℝ⁴, each hyperplane has dimension 3.

2. **Equations of a Line in ℝ⁴:**
   - A set of points \((x, y, z, t) \in \mathbb{R}^4\) that satisfy:
     \[
     \begin{cases}
     2x + y - z + t = 5 \\
     x + y = 2 \\
     -x + 3y + 4z + t = 8 
     \end{cases}
     \]
   - Infinite solution set obtained by varying \( z \). Calculations provide:
     \[
     \begin{align*}
     x &= \frac{1}{5} + z \\
     y &= \frac{9}{5} - z \\
     z &= z \\
     t &= \frac{14}{5}
     \end{align*}
     \]
   - Line representation:
     \[
     r = \left\{\left(\frac{1}{5} + z, \frac{9}{5} - z, z, \frac{14}{5}\right)\right\} = \left\{\left(\frac{1}{5}, \frac{9}{5}, 0, \frac{14}{5}\right) + z(1, -1, 1, 0) \mid z \in \mathbb{R}\right\}
     \]
```
