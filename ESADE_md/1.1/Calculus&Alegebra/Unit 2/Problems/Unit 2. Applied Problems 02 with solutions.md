# Unit 2. Applied Problems 02 with solutions

```markdown
# Unit 2: Foundations of Mathematical Thinking

## Applied Problems 02 with Solutions

### Problem Questions

#### Proofs

1. **Proposition:** If \( x \) is an integer number, divisible by 6, then \( x \) is also divisible by 2 and by 3.

2. **Proposition:** A number \( x \in \mathbb{Z} \) is divisible by 3 if, and only if, the sum of its digits is a multiple of 3.

   - **Example:** The sum of the digits of 1254 is \(1 + 2 + 5 + 4 = 12\). Since 12 is divisible by 3, 1254 is divisible by 3.
   
   - **Hint:** \(1254 = 4 + 5 \cdot 10 + 2 \cdot 10^2 + 1 \cdot 10^3\).

3. **Proposition:** If a real number \( x \) is irrational, then \( \frac{1}{x} \) is irrational.

4. **Proposition:** If \( f: \mathbb{R}^n \times \mathbb{R}^n \rightarrow \mathbb{R} \) is a distance, prove that \( f(a, b) \geq 0, \, \forall a, b \in \mathbb{R}^n \).

   - **Hint:** Note the statement is equivalent to "If \( f(a, b) \leq 0 \Rightarrow f(a, b) = 0 \)".

5. **Proposition:** If two circles do not intersect, then the distance between their center points is greater than the sum of their radii.

   - **Diagram:** Two circles \( C_1, C_2 \) with radii \( r_1, r_2 \) and center points, demonstrating distance \( d(C_1, C_2) \).

6. **Proposition:** If \( n \) is a multiple of 4, then \( n^2 \) is a multiple of 8.

7. **Proposition:** Let \( p \) be a prime number, and let \( k \in \mathbb{Z} \) such that \( 1 \leq k \leq p - 1 \).

   - **Part a:** Prove that \( p \) divides \(\binom{p}{k}\).

     - **Hint:** Express the combinatorial number as a fraction.

   - **Part b:** Using the previous result, prove that \((a + b)^p \equiv a^p + b^p \, (\text{mod} \, p)\).

     - **Hint:** Use Newton’s binomial expression of \((a + b)^p\).
```

---

```markdown
## Problem Answers

### Proofs

1. **Multiples Proof:**
   - If \( x \) is a multiple of 6, then \( \exists k \in \mathbb{Z}: x = 6k = 2 \cdot 3k \).
   - Therefore, \( x \) is a multiple of 2, since \( x = 2(3k) \), and a multiple of 3, since \( x = 3(2x) \).

2. **Multiples of 3:**
   - Let \( x = \sum_{i=0}^k x_i10^i \), where \( x_i \) are integers between 0 and 9.
   - \( 10^i \equiv (9 + 1)^i = \sum_{j=0}^i \binom{i}{j} 9^{i-j}1^j \equiv \sum_{j=1}^i \binom{i}{j} 9^{i-j} \).
   - This shows \( 10^i \equiv 1 + 3k_i \), for some \( k_i \).
   - Hence, \( x \) will be a multiple of 3 as long as \( \sum_{i=0}^k x_i \equiv 0 \).

3. **Rational Number Proof:**
   - Assuming \( \frac{1}{x} \in \mathbb{Q} \), \( \exists p, q \in \mathbb{Z} : \gcd(p, q) = 1 \) and \( \frac{1}{x} = \frac{p}{q} \).
   - Therefore, \( x = q \), so \( x \in \mathbb{Q} \).

4. **Distance Function Proof:**
   - Assume we have found \( a \) and \( b \) such that \( f(a, b) \leq 0 \).
   - If \( a = b \), then \( f(a, b) = 0 \).
   - Take \( k > 0 \) such that \( f(a, b) = -k \).
   - By triangle inequality, \( f(b, c) \leq f(b, a) + f(a, c) \).
   - Therefore, \( -k + f(b, c) \geq f(a, c) \), leading to \( -k \leq 0 \).

5. **Circles and Distances:**
   - Two circles not intersecting with centers \( C_1 \), \( C_2 \) and radii \( r_1 \), \( r_2 \).
   - To move from \( C_1 \) to \( C_2 \), walk to the boundary of the first circle (\( P_1 \)), then to the boundary of the second circle nearest to \( P_1 \) (\( P_2 \)), then move to \( C_2 \).
   - Distance \( d(C_1, C_2) = r_1 + d(P_1, P_2) + r_2 \).
   - **Note:** \( d(C_1, C_2) = r_1 + r_2 \) when circles are tangent; \( d(C_1, C_2) < r_1 + r_2 \) when sharing points.

![Diagram of two non-intersecting circles with centers and radii labeled. The path described to move from one circle to the other is shown.](diagram_removed)

```

---

```markdown
# Calculus and Algebra

## Key Concepts and Theorems

### Multiples and Factors
- **Theorem**: If ∃𝑘 ∈ ℤ such that 𝑛 = 4𝑘, then 𝑛² is a multiple of 8.
  - **Proof**: 
    - Given 𝑛 = 4𝑘, then 𝑛² = (4𝑘)² = 16𝑘² = 8(2𝑘²), so 𝑛² is indeed a multiple of 8.

### Binomial Coefficients
- **Formula**: The binomial coefficient (𝑝 choose 𝑘) is given by:

  \[
  \binom{p}{k} = \frac{p!}{k!(p-k)!}
  \]

- **Property**: For prime 𝑝, the binomial coefficient (𝑝 choose 𝑘) is a multiple of 𝑝.
  - **Reasoning**:
    - All factors in the denominator 𝑘!(𝑝−𝑘)! are less than 𝑝, thus none can cancel the factor 𝑝 in the numerator. Therefore, (𝑝 choose 𝑘) is a multiple of 𝑝.

### Newton’s Binomial Theorem
- **Expression**: The expansion of \((𝑎 + 𝑏)^{𝑝}\) using binomial coefficients is:

  \[
  (𝑎 + 𝑏)^{𝑝} = \sum_{k=0}^{p} \binom{p}{k} a^{k} b^{p-k}
  \]

- **Reduction Modulo a Prime**:
  - Because each binomial coefficient is a multiple of 𝑝 except the first and last terms, modulo 𝑝 simplifies to:

  \[
  (𝑎 + 𝑏)^{𝑝} \equiv a^{p} + b^{p} \pmod{p}
  \]
```
