# Unit 3. Applied Problems 04 with solutions

```markdown
# Calculus and Algebra

## Unit 3: Linear Algebra - Applied Problems with Solutions

### Problem Questions

#### Vector Spaces

1. **Determine and justify whether or not the following sets are vector spaces over the given number set.**

    a) **Set:** ℚ≥0 = {a/b | a ≥ 0, b > 0} over ℚ≥0, with standard addition and scalar multiplication.

    b) **Set:** 𝕍 = {𝑋 ∈ ℝ | 𝑋 > 0} over ℝ, with:
       - **Addition defined by:** 𝑋 ⨁ 𝑌 = 𝑋 * 𝑌
       - **Scalar multiplication defined by:** 𝑘 ⨀ 𝑋 = 𝑋^𝑘 for any 𝑘 ∈ ℝ

2. **Determine and justify whether or not the following are subspaces of the given vector space, with standard addition and scalar multiplication.**

    a) **Set:** 𝕊 of 𝑛 × 𝑛 matrices with zero determinant.

    b) **Set:** 𝕊 of polynomials of order 𝑛 (for any 𝑛) on ℝ as a subset of 𝔽(ℝ).

3. **Verify each of the 9 axioms of a vector space, for 𝕍 = ℝ, with:**
   - **Addition defined by:** 𝑋 ⊕ 𝑌 = 𝑋 − 𝑌
   - **Scalar multiplication defined by:** 
     \[
     k \odot X = 
     \begin{cases} 
     \frac{X}{k} & \text{if } k \neq 0 \\ 
     0 & \text{if } k = 0 
     \end{cases}
     \]

4. **Could you come up with an addition rule ⊕ and a scalar multiplication rule ⊙ such that the set of 3 × 3 matrices with zero determinant is a vector space? Would the set of symmetric 3 × 3 matrices be a vector subspace of such a vector space?**

    - **Hint:** You should overcome the possible weak points detected in exercise number 2.
```

---

```markdown
# Calculus and Algebra: Vector Spaces

## Vector Spaces

### 1. Identifying Vector Spaces

#### a) Non-Vector Space Example
- **Core Concept**: A vector space must have an additive inverse for every element.
- **Explanation**: The set \( \mathbb{Q}_{\geq 0} \) is not a vector space.
  - It contains the zero element, the number \(0\).
  - Lacks an additive inverse for positive elements. 
  - Example: \( \frac{1}{2} \in \mathbb{Q}_{\geq 0} \) requires additive inverse \( -\frac{1}{2} \), but \( -\frac{1}{2} \notin \mathbb{Q}_{\geq 0} \).

#### b) Verification of Vector Space Axioms
- **Variables**: Let \( X, Y, Z \in \mathbb{V} \) and \( k, l \in \mathbb{R} \). Verify the 9 axioms:
  - (i) Closure under addition: \( X \oplus Y = XY > 0 \), so \( XY \in \mathbb{V} \)
  - (ii) Commutativity: \( X \oplus Y = XY = YX = Y \oplus X \)
  - (iii) Associativity: \( (X \oplus Y) \oplus Z = XYZ = X \oplus (Y \oplus Z) \)
  - (iv) Identity element: \( X \oplus 1 = X \cdot 1 = X \)
  - (v) Existence of inverses: \( \frac{1}{X} \in \mathbb{V} \) and \( X \oplus \frac{1}{X} = 1 = 0_\mathbb{V} \)
  - (vi) Scalar identity: \( 1 \cdot X = X1 = X \)
  - (vii) Closure under scalar multiplication: \( k \cdot X = Xk\), so \( k \cdot X \in \mathbb{V} \)
  - (viii) Compatibility of scalar multiplication: \( k \cdot (l \cdot X) = (kl) \cdot X \)
  - (ix) Distributive property: \( (k \cdot X) \oplus (k \cdot Y) \oplus (l \cdot X) \oplus (l \cdot Y) = (k + l) \cdot (X \oplus Y) \)

### 2. Subspaces

#### a) Example with Matrices
- **Core Concept**: A vector subspace must be closed under addition and scalar multiplication.
- **Example**: Take \( n = 2 \), \( X = \begin{pmatrix} 1 & 2 \\ 1 & 2 \end{pmatrix} \), \( Y = \begin{pmatrix} -1 & -1 \\ 2 & 2 \end{pmatrix} \).
  - |X| = |Y| = 0, so \( X, Y \in \mathbb{S} \).
  - \( X + Y = \begin{pmatrix} 0 & 1 \\ 3 & 4 \end{pmatrix} \) and \(|X + Y| = -3 \neq 0\).
  - Thus, \( X + Y \notin \mathbb{S} \).
  - Conclusion: \( \mathbb{S} \) is not a vector subspace of \( \mathbb{M}_{n \times n} \).

#### b) Example with Polynomials
- **Variables**: Let \( X = \sum_{i=0}^n x_i x^i \) and \( Y = \sum_{i=0}^n y_i x^i \).
- **Calculation**: \( kX + lY = \sum_{i=0}^n (kx_i + ly_i)x^i \).
- **Polynomial Order**: 
  - \( kx_n + ly_n = 0 \) is achieved when \( k = -y_n \) and \( l = -x_n \).
  - Conclusion: \( \mathbb{S} \) is not a vector subspace of \( \mathbb{F}(\mathbb{R}) \).

#### Note
- The set of polynomials of order up to \( n \) is a vector subspace of \( \mathbb{F}(\mathbb{R}) \).
```

---

```markdown
# Calculus and Algebra

## Axioms Check

Given: 

- \( X, Y \in \mathbb{R} \)
- \( k, l \in \mathbb{R} \)

### Axioms Analysis

1. **Operation Definition**  
   \( X \oplus Y = X - Y \in \mathbb{R} \)

2. **Non-Commutativity**  
   \( X \oplus Y = X - Y \neq Y - X = Y \oplus X \)  
   Axiom #2 is not verified.

3. **Non-Associativity**  
   \[
   (X \oplus Y) \oplus Z = (X - Y) \oplus Z = X - Y - Z = X - (Y + Z)
   \]  
   \[
   X \oplus (Y \oplus Z) = X - (Y - Z)
   \]  
   Axiom #3 is not verified.

4. **Identity Element**  
   Let \( 0_{\mathbb{R}} = 0 \), then:  
   \( X \oplus 0_{\mathbb{R}} = X - 0 = X \)

5. **Inverse Element**  
   Let \((-X) = X\), then:  
   \( X \oplus (-X) = X - X = 0_{\mathbb{R}} \)

6. **Multiplicative Identity**  
   \( 1 \odot X = \frac{X}{1} = X \)

7. **Scalar Multiplication**  
   For any \( k \neq 0 \):  
   \( k \odot X = \frac{X}{k} \in \mathbb{R} \)  
   \( 0 \odot X = 0 \in \mathbb{R} \)

8. **Associativity under Multiplication**  
   If \( k, l \neq 0 \):  
   \[
   k \odot (l \odot X) = k \odot \frac{X}{l} = \frac{X}{kl} = kl \odot X
   \]  
   If \( k = 0 \):  
   \[
   0 = k \odot (l \odot X), \text{ and } kl \odot X = 0 \odot X = 0
   \]

9. **Distributive Property**  
   \[
   (k + l) \odot (X \oplus Y) = \frac{X-Y}{k+l}
   \]  
   \[
   (k \odot X) \oplus (k \odot Y) \oplus (l \odot X) \oplus (l \odot Y) = \frac{X-Y}{k} + \frac{X-Y}{l}
   \]  
   Generally different from \(\frac{X-Y}{k+l}\), so axiom #9 is not verified.
```
