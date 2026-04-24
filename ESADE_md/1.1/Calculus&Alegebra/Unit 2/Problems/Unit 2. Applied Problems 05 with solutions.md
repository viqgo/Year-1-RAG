# Unit 2. Applied Problems 05 with solutions

```markdown
# Calculus and Algebra

## UNIT 2: FOUNDATIONS OF MATHEMATICAL THINKING

### APPLIED PROBLEMS WITH SOLUTIONS

#### GEOMETRY

1. **Equation of a Line Through Two Points**

   - **Problem**: Find the equation of the line \( r \) that contains the points \( A = (1.25, 8.75) \) and \( B = (-1.75, 4.25) \). Determine all points on that line with integer coordinates.
   
2. **Euclidean Distance and Parity**

   - **Problem**: Let \( P = (p_x, p_y) \) be a point with integer coordinates. Calculate the Euclidean distance between \( P \) and \( Q = (0,0) \). Discuss the parity of \( p_x \) and \( p_y \) such that the distance is an integer.
   - **Hint**: Consider the congruences of squares modulo 4.

3. **Pythagorean Triples**

   - **Definition**: A Pythagorean triple consists of three positive integers \( a, b, \) and \( c \), satisfying \( a^2 + b^2 = c^2 \). Pythagorean triples can represent the sides of a right triangle with legs \( a, b \), and hypotenuse \( c \).
   
   a) **Primitive Pythagorean Triples**: Prove that all Pythagorean triples \( (a, b, c) \) have gcd such that gcd(\( a, b, c \)) = 1 or are multiples \( k(A, B, C) \) where \( k > 0 \) and gcd(\( A, B, C \)) = 1. These are called primitive Pythagorean triples.

   b) **Parity of Primitive Pythagorean Triples**: Prove that if \( (a, b, c) \) form a primitive Pythagorean triple, then \( a \) and \( b \) have distinct parity and \( c \) is odd.

   c) **Generating Pythagorean Triples**: Prove that if \( m, n \in \mathbb{Z} \) and \( n < m \), then \( (m^2 - n^2, 2mn, m^2 + n^2) \) are the sides of a right triangle.

   d) **Optional**: Using part b, prove that if \( (a, b, c) \) form a primitive Pythagorean triple, there exist \( m, n \in \mathbb{Z} \) such that \( n < m \), gcd(\( m, n \)) = 1, \( a = m^2 - n^2 \), \( b = 2mn \), and \( c = m^2 + n^2 \).
   - **Hint**: Assume \( b \) is even and \( a \) is odd (having distinct parities). Use the fact that \( a^2 + b^2 = c^2 \) implies \( b^2 = (c + a)(c - a) \).

4. **Area of a Triangle and Equation of a Plane**

   - **Problem**: Calculate the area of the triangle given by the points \( A = (1,0,0) \), \( B = (0,1,0) \), and \( C = (0,0,1) \). Find the general equation of the plane in \( \mathbb{R}^3 \) containing this triangle.

5. **Rational Trigonometric Ratios**

   - **Problem**: Prove that for an angle \( 0 \leq \theta \leq \frac{\pi}{2} \), if \( \sin(\theta) \) and \( \cos(\theta) \) are rational numbers, then \( \theta \) is one of the angles of a Pythagorean triangle.
```

---

```markdown
# Calculus and Algebra Study Notes

## 6. Tangent Function (tan(x))

### a) Geometrical Interpretation
- **Tangent Function Definition**: 
  \[
  \tan(x) = \frac{\sin(x)}{\cos(x)}
  \]
- **Geometric Interpretation**: In a right triangle, the tangent of an angle is the ratio of the opposite side to the adjacent side.

### b) Domain of tan(x)
- The domain of \(\tan(x)\) is all real numbers except where \(\cos(x) = 0\). These are the points \(x = \frac{\pi}{2} + n\pi\), where \(n\) is an integer.

### c) Range of tan(x)
- The range of \(\tan(x)\) is all real numbers, \( (-\infty, \infty) \).

### d) Periodicity of tan(x)
- Using the identities \(\sin(x + \pi) = -\sin(x)\) and \(\cos(x + \pi) = -\cos(x)\), the periodicity of \(\tan(x)\) is \(\pi\).

### e) Plot of tan(x)
- Plot the function \(\tan(x)\) for \(x \in [-2\pi, 2\pi]\).

## 7. Equation of a Plane

- **Problem**: Find the general equation of the plane that contains \(P = (2,3,4)\) and is parallel to the plane \(\pi\) defined by:
  \[
  \begin{align*}
  x &= 1 + \lambda + \mu \\
  y &= 1 + \lambda \\
  z &= 1 + \mu
  \end{align*}
  \]

## 8. Trigonometric Identity Proof

- **Statement**: Prove that:
  \[
  \sin(\alpha + \beta)\sin(\alpha - \beta) = \sin^2(\alpha) - \sin^2(\beta)
  \]
- **Proof Strategy**: Use trigonometric identities and algebraic manipulation.
```

---

```markdown
# Calculus and Algebra: Geometry Study Notes

## Core Concepts and Explanations

### Problem 1: Equation of a Line
- **Equation of the line \( r \):** 
  - Parametric form: \( r = \{(1.25, 8.75) + t(3, 4.5), t \in \mathbb{R}\} \)
  - Component form: 
    \[
    \begin{align*}
    x &= 1.25 + 3t \\
    y &= 8.75 + 4.5t \\
    \end{align*}
    \]
  - Simplifying leads to:
    \[
    \frac{x - 1.25}{3} = \frac{y - 8.75}{4.5}
    \]
    - Equivalent integer coefficient equation:
      \[
      12x - 8y = -55
      \]
  - Conclusion: No integer coordinate points on \( r \) as 4 does not divide -55.

### Problem 2: Distance Analysis
- **Distance \( d \):** 
  - Calculated using \( d = \sqrt{px^2 + py^2} \)
  - For integer \( d \), \( px^2 + py^2 = d^2 \)
  - Exploring modulo 4:
    - Possible outcomes:
      - 0, 1 for \( x^2 (\mod 4) \)
    - Both \( px \) and \( py \) cannot be odd, they cannot both be congruent to 1 modulo 4.

### Problem 3: Pythagorean Triples
- **Concept:**
  - If \( a^2 + b^2 = c^2 \), and \( \gcd(a, b, c) = 1 \)
  - If \( \gcd(a, b, c) = g > 1 \):
    \[
    a = gGA, \quad b = gGB, \quad c = gC
    \]
  - GCD properties ensure \( (GA, GB, C) \) form a primitive Pythagorean triple.

#### Sub-problem a
- **Coprime Properties:**
  - \( (GA, GB, C) \) are coprime, forming a primitive Pythagorean triple, with \( (a, b, c) \) as a multiple.

#### Sub-problem b
- **Parity Arguments:**
  - If both \( a \) and \( b \) are odd: 
    - \( a^2 \) and \( b^2 \equiv 1 \mod 4 \), so \( c^2 \equiv 2 \mod 4 \) which is not possible.
  - If both are even: gcd would be \(\geq 2\), also impossible.
  - Conclusion: \( a \) and \( b \) must be different parities.

#### Sub-problem c
- **Sum of Squares:**
  - Formula check for a Pythagorean triple:
    \[
    (m^2-n^2)^2 + (2mn)^2 = (m^2+n^2)^2
    \]
```

---

```markdown
### Pythagorean Triples and Geometry Concepts

#### Pythagorean Triples

- **Primitive Pythagorean Triples**:
  - For a primitive Pythagorean triple \((a, b, c)\), \(a\) and \(b\) cannot both be odd or even.
  - Assume \(a\) is odd and \(b\) is even.
  - \(a^2 + b^2 = c^2\) implies \(c^2\) is odd and equivalent to 1 modulo 4.

- **Expressions Using \(x\) and \(y\)**:
  - Define \(x = \frac{c+a}{2}\) and \(y = \frac{c-a}{2}\), then \(xy = \frac{b^2}{4} = \left(\frac{b}{2}\right)^2\).
  - Since \(\gcd(a, b, c) = 1\), \(\gcd(x, y) = 1\).

- **Integers From \(x\) and \(y\)**:
  - Substitute \(x = m^2\) and \(y = n^2\) with integers \(m, n \in \mathbb{N}\).
  - Conclude \(c = x + y = m^2 + n^2\) and \(a = x - y = m^2 - n^2\).
  - Calculate \(b^2 = 4m^2n^2\), thus \(b = 2mn\).

#### Geometry of a Triangle in 3D Space

- **Basis of Triangle**:
  - Segment \(AB\) with \(d(A, B) = \sqrt{(-1)^2 + 1^2 + 0^2} = \sqrt{2}\).

- **Height of Triangle**:
  - Height as segment \(CD\), where \(D\) is the midpoint of \(AB\): \(D = (0.5, 0.5, 0)\).
  - Height \(= \sqrt{0.5^2 + 0.5^2 + (-1)^2} = \frac{\sqrt{3}}{2}\).

- **Area Calculation**:
  - Area = \(\frac{\sqrt{2} \times \frac{\sqrt{3}}{2}}{2} = \frac{\sqrt{3}}{2}\).

#### Plane Equation in 3D Space

- **Equation of the Plane**:
  - Use points \(A, B, C\) for the plane: \(A = (1,0,0)\).
  - Directions: \(u = AB = (-1,1,0)\) and \(v = AC = (-1,0,1)\).

- **Vector Equation**:
  - \((x, y, z) = A + \lambda u + \mu v\).
  - \(x = 1 - \lambda - \mu\), \(y = \lambda\), \(z = \mu\).
  - Simplify to \(x + y + z - 1 = 0\).
```

---

```markdown
### Right Triangle Construction with Rational Trigonometric Ratios

#### Basic Definitions
- **sin(θ) = p/q** 
  - \( p, q \in \mathbb{N} \)
  - \( \text{gcd}(p, q) = 1 \)

- **cos(θ) = r/s**
  - \( r, s \in \mathbb{N} \)
  - \( \text{gcd}(r, s) = 1 \)

Given these definitions, we can construct a right triangle:

#### Triangle Construction
1. **Triangle Legs and Hypotenuse**:
   - Legs: \( \frac{p}{q} \) and \( \frac{r}{s} \)
   - Hypotenuse: 1

2. **Diagram**:
   - Right triangle with:
     - Opposite side: \( \frac{p}{q} \)
     - Adjacent side: \( \frac{r}{s} \)
     - Hypotenuse: 1
   - Demonstrates sin(θ) and cos(θ) via leg ratios.

#### Building a Similar Triangle
- **Scaling by Integer**:
  - Multiply each side by \( qs \).
  - New triangle sides:
    - \( ps \) (opposite)
    - \( rq \) (adjacent)
    - \( qs \) (hypotenuse)

#### Verification of the Pythagorean Identity
- **Equation**:
  - \( (ps)^2 + (rq)^2 = (qs)^2 \)

- **Derived From Original Construction**:
  - \( \left(\frac{p}{q}\right)^2 (qs)^2 + \left(\frac{r}{s}\right)^2 (qs)^2 = (qs)^2 \)

  - Simplifies to satisfy:
    - \( \left(\frac{p}{q}\right)^2 + \left(\frac{r}{s}\right)^2 = 1 \)

#### Additional Note
- Even more primitive triangle can be obtained by multiplying sides by the least common multiple of \( q \) and \( s \). 

```

---

```markdown
## Calculus and Algebra Study Notes

### 6. Trigonometric Functions and Triangle Properties

#### a) Right Triangle Trigonometry
- In a right triangle where the hypotenuse is \(h\), and one angle is \(x\):
  - **Sine**: \(\sin(x) = \frac{a}{h}\), where \(a\) is the opposite side to angle \(x\).
  - **Cosine**: \(\cos(x) = \frac{b}{h}\), where \(b\) is the adjacent side to angle \(x\).
  - **Tangent**: \(\tan(x) = \frac{a}{b}\).

#### b) Domain of Tangent Function
- Tangent is the ratio of sine to cosine: \(\tan(x) = \frac{\sin(x)}{\cos(x)}\).
- **Domain of \(\tan(x)\)** excludes points where \(\cos(x) = 0\), i.e., when \(x = \frac{\pi}{2} + k\pi\), \(k \in \mathbb{Z}\).

#### c) Values of \(a\) for \(\tan(x) = a\)
- **Goal**: Determine for which \(a\) there exists \(x\) such that \(\tan(x) = a\).
- Based on \(\frac{\sin(x)}{\cos(x)} = a\), derive:
  \[
  \frac{\sin(x)}{\sqrt{1-\sin^2(x)}} = a \quad \text{or} \quad \frac{\sin(x)}{1-\sin^2(x)} = a^2
  \]
- Solve to get:
  - \((1 + a^2) \sin^2(x) = a^2\)
  - \(\sin(x) = \pm \frac{a}{\sqrt{1+a^2}}\)
- **Conclusion**: \(\sin(x)\) can be found for any \(a\), thus \(\text{Range of } \tan(x) = \mathbb{R}\).

#### d) Periodicity of Tangent Function
- Given that the periodicity of \(\sin(x)\) and \(\cos(x)\) is \(2\pi\):
  - Check periodicity of \(\tan(x)\):
  \[
  \tan(x + \pi) = \frac{\sin(x+\pi)}{\cos(x+\pi)} = \frac{-\sin(x)}{-\cos(x)} = \frac{\sin(x)}{\cos(x)} = \tan(x)
  \]
- **Periodicity of \(\tan(x)\) is \(\pi\)**.
```

---

```markdown
### Study Notes: Calculus and Algebra

---

#### e) Using Wolfram Alpha

- **Graph of `tan(x)` from `-2π` to `2π`:** 
  - The plot shows the typical behavior with vertical asymptotes where `tan(x)` is undefined, occurring at odd multiples of `π/2`.

#### 7. Equation of a Plane

- Given a parametric form of plane `π`, find a parallel plane.
- **Parametric equation of the plane π:** 
  \[
  x = 2 + λ, \quad y = 3 + λ, \quad z = 4 + μ
  \]
- Keep directions defining `π`, change the point `(1, 1, 1)` to `P`.
- **Parametric equations of our plane:**
  \[
  x = 2 + λ, \quad y = 3 + λ, \quad z = 4 + μ
  \]
- Solving for parameters:
  - \( λ = y - 3 \)
  - \( μ = z - 4 \)
- Substitute in \( x = 2 + λ + μ \):
  \[
  x = 2 + (y - 3) + (z - 4)
  \]
  Simplifies to:
  \[
  x - y - z + 5 = 0
  \]

#### 8. Trigonometric Identities

- **Given identity to prove:**
  \[
  \sin(α + β) \sin(α - β)
  \]
- **Using properties:**
  \[
  \sin(x+y) = \sin(x) \cos(y) + \cos(x) \sin(y)
  \]
  \[
  \sin(-x) = -\sin(x), \quad \cos(-x) = \cos(x)
  \]

- **Derivation:**
  \[
  \sin(α + β) \sin(α - β) = (\sin(α) \cos(β) + \cos(α) \sin(β))(\sin(α) \cos(-β) + \cos(α) \sin(-β))
  \]
  \[
  = (\sin(α) \cos(β) + \cos(α) \sin(β))(\sin(α) \cos(β) - \cos(α) \sin(β))
  \]
  \[
  = \sin^2(α) \cos^2(β) - \cos^2(α) \sin^2(β)
  \]
  \[
  = \sin^2(α)(1 - \sin^2(β)) - \cos^2(α) \sin^2(β)
  \]
  \[
  = \sin^2(α) - \sin^2(α) \sin^2(β) - \cos^2(α) \sin^2(β)
  \]
  \[
  = \sin^2(α) - \sin^2(β)(\sin^2(α) + \cos^2(α))
  \]
  \[
  = \sin^2(α) - \sin^2(β)
  \]
```
