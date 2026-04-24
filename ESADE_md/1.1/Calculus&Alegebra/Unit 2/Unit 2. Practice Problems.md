# Unit 2. Practice Problems

```markdown
# Calculus and Algebra

## Unit 2: Foundations of Mathematical Thinking

### Practice Problems with Solutions

#### Topology

1. **Boundary Point in ℝ³**

   - **Problem**: Given two points \( a, b \in \mathbb{R}^3 \), where \( a = (1, 2, -1) \) and \( b = \left(1 + \frac{2}{\sqrt{3}}, 2 + \frac{2}{\sqrt{3}}, -1 + \frac{2}{\sqrt{3}}\right) \), prove that \( b \) is a boundary point of the open ball \( B(a, 2) \), but \( b \notin B(a, 2) \).

   - **Solution**:
     - Calculate the distance between \( a \) and \( b \).
     - Show that this distance equals the radius of the open ball (i.e., \( 2 \)).
     - Argue that while \( b \) is on the boundary, it does not lie inside the open ball.

2. **Convexity and Compactness**

   a) **Convex Function Inequality**:
   
   - **Prove**: 
     \[
     (\lambda x + (1 - \lambda)y)^2 = \lambda x^2 + (1 - \lambda)y^2 - \lambda(1 - \lambda)(x - y)^2,\ \forall x, y \in \mathbb{R} \text{ and } \forall \lambda \in [0, 1]
     \]
     Thus, 
     \[
     (\lambda x + (1 - \lambda)y)^2 \leq \lambda x^2 + (1 - \lambda)y^2
     \]

   b) **Convex Set Proof**:

   - **Using the Inequality**: Prove the set 
     \[
     S = \{(x, y) \in \mathbb{R}^2 \mid x^2 + 4x - y \leq -4\}
     \]
     is convex by showing any linear combination of points within the set satisfies the inequality.

   c) **Closed but Not Compact**: 

   - **Prove**:
     - **Closed**: Earn closedness by showing its complement is open or by verifying boundary points.
     - **Not Compact**: Show \( S \) is not bounded or lacks finite sub-cover properties (Heine-Borel theorem).
  
   - **Note**: Drawing the set \( S \) confirms these properties visually, aiding in understanding its structure.
```

---

```markdown
# Proofs

### 3. Sum of Even and Odd Numbers
- **Statement**: Prove that the sum of an even number and an odd number is always an odd number.
- **Concept**: 
  - Even number: Can be expressed as \(2n\) where \(n\) is an integer.
  - Odd number: Can be expressed as \(2m + 1\) where \(m\) is an integer.
  - Sum: \(2n + (2m + 1) = 2(n + m) + 1\) (always odd).

### 4. Properties of Real Numbers
- **Given**: \(a, b \in \mathbb{R}\).
  
  a) **Inequality and Average Relation**:  
     - **If and only if condition**: \(a < b \Leftrightarrow a < \frac{a+b}{2} < b\).
     - **Meaning**: This represents the property that for any two real numbers, their average is between them.
  
  b) **Arithmetic-Geometric Mean**:  
     - **Inequality**: \(ab \leq \frac{a^2 + b^2}{2}\).
     - **Concept**: Relates to the AM-GM inequality where the product is less than or equal to the average of their squares.

### 5. Irrationality of \(\sqrt{3}\)
- **Statement**: Prove that \(\sqrt{3} \not\in \mathbb{Q}\).
- **Approach**: Assume it is rational and reach a contradiction by showing a contradiction in primes or denominators.

### 6. Irrationality of \(\log_2 3\)
- **Statement**: Prove that \(\log_2 3\) is irrational.
- **Approach**: Show that assuming it to be rational leads to impossible equality using properties of logs and powers of integers.

### 7. Geometry of Circle and Tangent
- **Statement**: Prove that for a given circle \(c\), a line \(r\), perpendicular to a given radius \(OB\) of \(c\) such that \(B \in r\), is tangent to \(c\).
- **Diagram Explanation**: 
  - Circle \(c\) with center \(O\) and radius.
  - Line \(r\) forms a perpendicular at point \(B\) on the circle.
  - Tangency occurs when perpendicular is from a line to circle radius.

### 8. Sum of Squares Formula
- **Formula**: \(\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}, \forall n \in \mathbb{N}\).
- **Meaning**: Direct formula to compute the sum of squares of first \(n\) natural numbers.

### 9. Inequality Involving \(n\)
- **Statement**: Find values of \(n \in \mathbb{N}\) such that \(2^n > 2n + 1\).
- **Approach**: Use trial and error or mathematical induction to find those \(n\).

### 10. Divisibility
- **Statement**: Prove that \(\forall a \in \mathbb{Z}, (a + 1)\) divides \(a^{2n} - 1\).
- **Note**: Typical question for understanding concepts from Unit 1.

### 11. Exponential Inequality
- **Statement**: Prove that \(\forall x \geq -1, (1 + x)^n \geq 1 + nx, \forall n \in \mathbb{N}\).
- **Concept**: Binomial theorem or induction could be helpful.

### 12. Multiple of 15
- **Statement**: Prove that \(3n^5 + 5n^3 + 7n\) is a multiple of 15.
- **Approach**: Show divisibility by using modular arithmetic separately for terms.

### 13. Sum and Cube Formula
- **Formula**: \(\sum_{i=1}^{n} i^3 = \left( \sum_{i=1}^{n} i \right)^2, \forall n \in \mathbb{N}\).
- **Meaning**: Shows a relation between sum of cubes and square of sums.

# Geometry

### 14. General Equation of a Plane
- **Points Given**: \(a = (1,1,0)\), \(b = (-1,-1,-1)\), and \(c = (2,2,0)\).
- **Task**: Find the general equation of the plane in \(\mathbb{R}^3\) containing \(a, b, c\).
- **Approach**: Use the cross product of vectors from point differences to find the normal vector, then use point-normal form.
```

---

```markdown
### Calculus and Algebra - Study Notes

#### Problem 15: Hyperplane in \(\mathbb{R}^3\)

- **Objective**: Find the general equation of the hyperplane in \(\mathbb{R}^3\).
- **Contains**: 
  - **Point**: \(p = (1, 2, -1)\)
  - **Line**: \(r = \{(2, -1, -1) + \lambda(-2, 3, 1) : \lambda \in \mathbb{R}\}\)

**Concepts**:
- A hyperplane in \(\mathbb{R}^3\) can be described by the plane equation in the form \(Ax + By + Cz + D = 0\).
- To find it, determine the normal vector using direction vectors from the given points and the line.

---

#### Problem 16: Trigonometric Identity

- **Objective**: Prove:
  \[
  \prod_{n=0}^{\infty} \cos(2^n x) = \frac{\sin(2^{n+1}x)}{2^{n+1} \sin(x)}, \quad \forall n \in \mathbb{N} \text{ and } \forall x \in \mathbb{R}.
  \]

**Hint**: 
- Use induction on \(n\).
- Property:
  \(\sin(a + b) = \sin(a)\cos(b) + \sin(b)\cos(a), \forall a, b \in \mathbb{R}\).

**Concepts**:
- Trigonometric identities and limits.
- Mathematical induction to prove infinite product identities.

---

#### Problem 17: Right Triangle Area and Isosceles Condition

- **Objective**: Prove the triangle is isosceles if the area is \(\frac{h^2}{4}\), where \(h\) is the hypotenuse length.

**Diagram Explanation**:
- **Right Triangle**:
  - Hypotenuse: \(h\)
  - Other sides: \(j\) and \(y\)
  - Right angle between sides \(j\) and \(y\)

**Concept**:
- **Area of Right Triangle**: \(\frac{1}{2} \times \text{base} \times \text{height}\).
- Given: \(\text{Area} = \frac{h^2}{4}\).

**Key Argument**:
- Set the relationship between sides using area formula and solve for sides in terms of \(h\).
- Show the conditions under which the triangle's sides are equal, fulfilling the isosceles condition.

```

---

```markdown
# Problem Answers

## Topology

### 1. Distance in a Metric Space

- **Distance Formula:**
  \[
  d(a, b) = \sqrt{\left(\frac{2}{\sqrt{3}}\right)^2 + \left(\frac{2}{\sqrt{3}}\right)^2 + \left(\frac{2}{\sqrt{3}}\right)^2} = \frac{12}{3} = \sqrt{4} = 2.
  \]
  Thus, \( b \notin B(a, 2) \).

- For any \( r > 0 \), define:
  \[
  p = b - \frac{r}{4}(b - a) \quad \text{and} \quad q = b + \frac{r}{4}(b - a);
  \]
  since \( d(b, p) = d(b, q) = \left(\frac{r}{16} + \frac{2}{\sqrt{3}}\right) + \left(\frac{2}{\sqrt{3}}\right) + \left(\frac{2}{\sqrt{3}}\right) = \frac{12 + r}{\sqrt{48}} = \frac{r}{2},
  \] 
  both \( p \) and \( q \in B(b, r) \).

- **Boundary Point:**
  \[
  d(p, a) = 2 - \frac{r}{2} \quad \text{and} \quad d(q, a) = 2 + \frac{r}{2}.
  \]
  \( p \in B(a, 2) \) and \( q \notin B(a, 2) \), which proves that \( b \in \text{Fr}(B(a, 2)) \).

#### Diagram:
- 3D visualization showing point \( b \) as a boundary point.

### 2. Convexity of a Set

#### a) **Proving Inequality:**
- Given:
  \[
  \lambda x^2 + (1 - \lambda)y^2 - \lambda(1 - \lambda)(x - y)^2 = \lambda x^2 + (1 - \lambda)y^2 - \lambda(1 - \lambda)(x^2 + y^2 - 2xy)
  \]
  Expands to:
  \[
  = (\lambda x + (1 - \lambda)y)^2
  \]
  
- Note: \( \lambda(1 - \lambda)(x - y)^2 \geq 0 \) since \( 0 \leq \lambda \leq 1 \).

#### b) **Checking Convexity of \( S \):**
- Check for \( \forall \lambda, b \in S, \, \forall \lambda \in [0, 1] \).

- Use:
  \[
  c_1 = \lambda a_1 + (1 - \lambda)b_1, \quad c_2 = \lambda a_2 + (1 - \lambda)b_2;
  \]
  Prove \( c \in S \).

- Using inequality (a):
  \[
  c_1^2 + c_2^2 \leq \lambda a_1^2 + (1 - \lambda)b_1^2 + \lambda a_2^2 + (1 - \lambda)b_2^2.
  \]

```

---

```markdown
### Core Concepts and Explanations

**Determining if a Set is Compact:**
- A set is compact if it is both closed and bounded.
- To check compactness, confirm the set is closed and prove or disprove it is bounded.

#### Given Set and Boundary

- Let \( S = \{ (x, y) : x^2 + 4x - y \leq -4 \} \).
- This forms an upwards parabola described by the graph: \( F = \{ (x, y) : x^2 + 4x - y = -4 \} \).
- The graph shows that \( F \) is the boundary of \( S \), confirming \( F \subseteq S \), indicating \( S \) is closed.

#### Graph Diagram Description

- The graph represents a parabola opening upwards, symmetrical along the line \( x = -2 \).
- The parabola defines the boundary \( F \) of the set \( S \) and \( S \) is the region below or on this boundary.

### Proving Non-Compactness

**Not Bounded:**
- **Given:** \( a = (a_1, a_2) \in S \) with \( r > 0 \).
- **Construct Point:** \( p = (a_1, a_2 + 2r) \).
- **Proof:**
  - \( a_1^2 + 4a_1 - (a_2 + 2r) \leq 4 - 2r \leq -4 \).
  - Therefore, \( p \in S \) but \( p \notin B(a, r) \) since the distance \( d(a, p) = 2r \).

### Conclusion

- Since \( S \) is not bounded, it is not compact, even though it is closed.
```

---

```markdown
## Calculus and Algebra: Core Concepts

### 3. Properties of Even and Odd Numbers
- **Proof Example:**
  - Let 𝐱 = 2𝐤 (𝐱 is even) and 𝐲 = 2𝐥 + 1 (𝐲 is odd), for any 𝐤, 𝐥 ∈ ℤ.
  - Then, 𝐱 + 𝐲 = 2𝐤 + 2𝐥 + 1 = 2(𝐤 + 𝐥) + 1, which results in an odd number.

### 4. Inequalities and Their Proofs
- **Proving ⇔:**
  - _Statement (i):_
    - Assume 𝐚 < 𝐛.
    - On one hand: 𝐚 < 𝐛 ⇒ 𝐚 + 𝐛 < 𝐛 + 𝐛 ⇒ (𝐚 + 𝐛)/2 < 𝐛.
    - On the other hand: 𝐚 < 𝐛 ⇒ 𝐚 + 𝐚 < 𝐛 + 𝐚 ⇒ 𝐚 < (𝐛 + 𝐚)/2.
  - _Statement (ii):_
    - Assume 𝐚 < (𝐚 + 𝐛)/2 < 𝐛, then deduce that 𝐚 < 𝐛.

- **Using Squares to Demonstrate Inequality:**
  - Since (𝐚 - 𝐛)² ≥ 0, it follows that:
    - 𝐚² + 𝐛² - 2𝐚𝐛 ≥ 0 ⟹ (𝐚² + 𝐛²)/2 - 𝐚𝐛 ≥ 0.
    - Thus, 𝐚𝐛 ≤ (𝐚² + 𝐛²)/2.

### 5. Irrationality of √3
- **Assumption and Contradiction:**
  - Assume √3 ∈ ℚ; then there exist integers 𝐦 and 𝐧 such that gcd(𝐦, 𝐧) = 1 and √3 = 𝐦/𝐧.
  - Squaring gives 3 = 𝐦²/𝐧² ⟹ 𝐦² = 3𝐧².
  - Hence, 𝐦² is divisible by 3, implying 𝐦 ≡ 0 (mod 3).
  - If 𝐦 is a multiple of 3, let 𝐦 = 3𝐫, then n² = 3𝐫² and 𝐧 must also be a multiple of 3.
  - This contradicts gcd(𝐦, 𝐧) = 1 because gcd(𝐦, 𝐧) ≥ 3.

### 6. Logarithms and Rationality
- **Logarithmic Contradiction:**
  - Assume log₂ 3 ∈ ℚ; then there exist integers 𝐦 and 𝐧 such that gcd(𝐦, 𝐧) = 1 and log₂ 3 = 𝐦/𝐧.
  - This suggests 2^(𝐦/𝐧) = 3 ⟹ 2ᵐ = 3ⁿ.
  - Such an equation is absurd, as 2ᵐ must be even, but 3ⁿ is odd.
```

---

```markdown
# Study Notes

## Key Concepts and Explanations

### Tangency in Geometry
1. **Non-tangent Line Assumption**:
   - Assume line \( r \) is not tangent to circle \( c \).
   - There exists a point \( C \) on circle \( c \) that is also on line \( r \).

2. **Triangle Properties**:
   - Since \( \overline{OC} \) is a radius of circle \( c \), triangle \( OBC \) is isosceles.
   - Angle \( \beta \) is \( 90^\circ \) because of the isosceles property.
   - The sum of angles in triangle \( OBC \) is \( 180^\circ + \gamma > 180^\circ \).

3. **Diagram Description**:
   - Circle labeled \( c \).
   - \( O \): Center of the circle.
   - \( \overline{OB} \) and \( \overline{OC} \): Radii of the circle.
   - \( B \): Point on the circle and line \( r \) forming a right angle.
   - \( \gamma \): Angle at \( C \).

### Mathematical Proof

1. **Base Case Validation**:
   - For \( n = 1 \):
     \[
     1^2 = 1 \quad \text{and} \quad \frac{1(1+1)(2\cdot1+1)}{6} = 1
     \]
     - Equality holds.

2. **Inductive Step**:
   - Assume equality is true for \( n \).
   - Prove for \( n + 1 \):
     \[
     \sum_{i=1}^{n+1} i^2 = \frac{n(n+1)(2n+1)}{6} + (n+1)^2 
                           = \frac{n(n+1)(2n+1) + 6(n+1)^2}{6}
     \]
     - Simplify:
     \[
     = \frac{(n+1)(n(2n+1) + 6(n+1))}{6} 
     = \frac{(n+1)(2n^2 + 7n + 6)}{6}
     = \frac{(n+1)(n+2)(2n+3)}{6}
     \]
     - Verified equality.

3. **Key Formula**:
   - For the sum of squares:
     \[
     \sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}
     \]

### Conclusion

- The proof successfully shows the formula holds for \( n + 1 \) under the assumption it holds for \( n \), confirming the inductive step.
```

---

```markdown
## Calculus and Algebra - Study Notes

### Inequality Proofs by Induction

#### 9. Proving the Inequality: 

- **Statement:** Prove \( 2^n > 2n + 1 \) for \( n \geq 3 \).

- **Base Cases:**
  - \( n = 1 \): \( 2^1 = 2 \not> 3 \)
  - \( n = 2 \): \( 2^2 = 4 \not> 5 \)
  - \( n = 3 \): \( 2^3 = 8 > 7 \) - holds true.

- **Inductive Step:**
  - Assume it holds for \( n \), i.e., \( 2^n > 2n + 1 \).
  - Show it holds for \( n+1 \):
    \[
    2^{n+1} = 2^n \cdot 2 > 2(2n + 1) = 4n + 2 > 2(n + 1) + 1
    \]
  - Therefore, \( 2^{n+1} > 2(n+1) + 1 \).

- **Graphical Proof:** 
  - The graph of functions \( 2^x \) and \( 2x + 1 \).
  - For \( x \geq 3 \), \( 2^x \) is above \( 2x + 1 \).

![Graph: 2^x vs 2x + 1](image-description-only)

### Induction Proofs of Given Statements

#### 10. Statement by Induction:

- **Statement:** Prove \( (a+1) \mid a^{2n} - 1 \).

- **Base Case:**
  - \( n = 1 \): \( a^2 - 1 = (a+1)(a-1) \).

- **Inductive Step:**
  - Assume \( (a+1) \mid a^{2n} - 1 \).
  - Prove for \( 2n+1 \):
    \[
    a^{2(n+1)} - 1 = a^{2n}a^2 - 1
    \]
  - Expressed as factors of \( a+1 \).

#### 11. Proving another Statement:

- **Statement:** Prove \( (1+x)^n \geq 1 + nx \).

- **Base Case:**
  - \( n = 1 \): \( 1+x \geq 1+x \).

- **Inductive Step:**
  - Assume it holds for \( n \).
  - Prove for \( n+1 \):
    \[
    (1+x)^{n+1} = (1+x)^n(1+x) \geq 1 + (n+1)x \]

#### 12. Multiples Induction Proof:

- **Statement:** Prove \( 3^n + 5^n + 3^n + 7n \) is a multiple of 15.

- **Base Case:**
  - \( n = 1 \): \( 15 \) is a multiple of 15.

- **Inductive Step:**
  - Compute for \( n+1 \):
    \[
    3(n+1) + 5(n+1) + 7(n+1)
    \]
  - Show it's a multiple of 15 via rearrangement.

```

---

### Calculus and Algebra Study Notes

#### Proof by Induction

- **Goal**: Prove that the sum of cubes up to n is equal to the square of the sum of numbers up to n.
- **Base Case**: For \( n = 1 \), it is clear that \( 1^3 = 1^2 \).
- **Induction Step**:
  \[
  \sum_{i=1}^{n+1} i^3 = \left(\sum_{i=1}^{n} i \right)^2 + (n+1)^3
  \]
  \[
  \left(\sum_{i=1}^{n+1} i \right)^2 = \left(\sum_{i=1}^{n} i + (n+1)\right)^2 = \left(\sum_{i=1}^{n} i \right)^2 + 2(n+1) \sum_{i=1}^{n} i + (n+1)^2
  \]
  This simplifies to:
  \[
  \left(\sum_{i=1}^{n} i \right)^2 + (n+1)^2n + (n+1)^2 = \left(\sum_{i=1}^{n} i \right)^2 + (n+1)^3
  \]
  Therefore, the statement holds for \( n+1 \). ∎

#### Geometry

1. **Equation of the Plane**:
   - **Goal**: Find \( f(x, y, z) = A_0 + A_1x + A_2y + A_3z \) such that:
     \[
     f(a) = f(b) = f(c) = 0
     \]
   - System of Equations:
     \[
     \begin{align*}
     A_0 + A_1 + A_2 &= 0 \\
     A_0 - A_1 - A_2 - A_3 &= 0 \\
     A_0 + 2A_1 + 2A_2 &= 0
     \end{align*}
     \]
   - Solution:
     \( A_0 = A_3 = 0 \), \( A_2 = -A_1 \). General equation: \( A_1x - A_1y = 0 \) or \( x - y = 0 \).

2. **Using Another Method**:
   - Points: \( p = (1, 2, -1) \), \( r = (2, -1, -1) \), \( s = (0, 2, 0) \).
   - System of Equations:
     \[
     \begin{align*}
     A_0 + A_1 + 2A_2 - A_3 &= 0 \\
     A_0 + 2A_1 - A_2 - A_3 &= 0 \\
     A_0 + 2A_2 &= 0
     \end{align*}
     \]
   - Solution:
     \( A_0 = -2A_2 \), \( A_1 = 3A_2 \), \( A_3 = 3A_2 \). General equation: \( 3x + y + 3z = 2 \).

#### Trigonometric Identities via Induction

- **Base Case**: For \( n = 1 \),
  \[
  \cos(x)\cos(2x) = \frac{\sin(4x)}{4\sin(x)}
  \]
  Proven as:
  \[
  4\cos(x)\cos(2x)\sin(x) = \sin(4x)
  \]

- **Induction Step**:
  \[
  \prod_{i=0}^{n+1} \cos(2^i x) = \frac{\sin(2^{n+1}x)}{2^{n+1} \sin(x)}
  \]
  Proves true for \( n+1 \). ∎

#### Area of a Right Triangle

- **Equation**: The area is given by:
  \[
  \frac{xy}{2} = \frac{h^2}{4}
  \]
  Since \( h^2 = x^2 + y^2 \), we derive:
  \[
  \frac{xy}{2} = \frac{x^2 + y^2}{4}
  \]
  Simplifies to:
  \[
  2xy = x^2 + y^2 \quad \Rightarrow \quad 0 = (x - y)^2
  \]
  This is only true if \( x = y \). ∎
