# Unit 2. Applied Problems 03 with solutions

```markdown
# Calculus and Algebra

## UNIT 2. FOUNDATIONS OF MATHEMATICAL THINKING

### APPLIED PROBLEMS 03 WITH SOLUTIONS

#### PROBLEM QUESTIONS AND PROOFS

1. **Divisibility by 4**  
   Prove that \(5^n - 1\) is divisible by 4 for all \(n \geq 1\).

2. **Integer Division**  
   Prove that there are no integers \(n\) such that 4 divides \(n\) and \(n^2 = 2m + 1\) for a given \(m \in \mathbb{Z}\).

3. **Irrationality of Square Roots**  
   Prove that if \(p\) is a prime number, then \(\sqrt{p} \notin \mathbb{Q}\).

4. **Infinitely Many Primes of the Form \(4k + 3\)**  
   Prove that there are infinitely many prime numbers of the form \(4k + 3\).

5. **Irrationality of Cubic Roots**  
   Prove that \(\sqrt[3]{2} \notin \mathbb{Q}\).

6. **Parallel Lines**  
   Prove that if two different lines \(l_1\) and \(l_2\) in the plane are both perpendicular to another line in the plane, \(m\), then \(l_1\) and \(l_2\) are parallel.

7. **Factorial Inequality**  
   Prove that for all \(n \geq 4\), \(n! > 2^n\).

8. **Multiple of Six**  
   Prove that \(n^3 - n\) is a multiple of 6 for all \(n \geq 1\).

9. **Strong Induction**

   a) **Factorization into Primes**  
      Prove by strong induction that every integer \(n \geq 2\) can be written as a product of prime numbers.

   b) **Representation as a Linear Combination**  
      Prove that for all \(n \geq 12\), there exist \(x, y \in \mathbb{Z}\) such that \(x \geq 0\), \(y \geq 0\), and \(n = 4x + 5y\).

10. **Legendre’s Conjecture**  
    [WARNING! This is an open problem; nobody has solved it before!]  
    Prove the Legendre’s conjecture: between any two consecutive perfect squares, there always exists a prime number. Equivalently, for all \(n \in \mathbb{N}\), there exists \(p \in \mathbb{N}\) such that \(n^2 < p < (n + 1)^2\) and \(p\) is prime.
```

---

```markdown
## Calculus and Algebra - Core Concepts and Proofs

### 1. Proof by Induction

- **Base Case:** For \( n = 1 \), \( 5^n - 1 = 4 \), which is divisible by 4.
- **Inductive Step:** Assume \( 5^n - 1 \) is divisible by 4. Thus, there exists some \( k \in \mathbb{Z} \) such that \( 5^n - 1 = 4k \) or equivalently \( 5^n = 4k + 1 \). Then:
  
  \[
  5^{n+1} - 1 = 5 \cdot 5^n - 1 = 5(4k + 1) - 1 = 4 \cdot 5k + 5 - 1 = 4(5k + 1)
  \]

  Therefore, it is a multiple of 4. \(\blacksquare\)

### 2. Contradiction with Even and Odd

Assume there exists an integer \( n \) such that \( n \) is a multiple of 4 and \( n^2 = 2m + 1 \). Therefore, there exists \( k \in \mathbb{Z} \) such that \( n = 4k \) and thus \( n^2 = (4k)^2 = 16k^2 \), which is even. Meanwhile, \( n^2 = 2m + 1 \) implies \( n^2 \) is odd, leading to a contradiction. \(\blacksquare\)

### 3. Diophantine Equation with Primes

If \( p \) is prime and \( \sqrt{p} = \frac{n}{d} \) for integer numbers \( n \) and \( d \) with \(\gcd(n, d) = 1\), then:

\[
p = \left(\sqrt{p}\right)^2 = \frac{n^2}{d^2} \quad \Rightarrow \quad n^2 = pd^2
\]

The Diophantine equation \( px + ny = 1 \) having a solution implies:

\[
pxn + n^2y = n \quad \Rightarrow \quad n = pnx + pd^2y
\]

Thus, \( p \) divides \( n \), i.e., there exists \( k \in \mathbb{Z} \) such that \( n = pk \), meaning:

\[
p = \frac{(kp)^2}{d^2} \quad \Rightarrow \quad d^2 = pk^2
\]

This shows \( d \) too is a multiple of \( p \). Therefore, \( p \mid \gcd(n, d) \). \(\blacksquare\)

### 4. Prime Numbers Congruent to 3 modulo 4

Assume there are only \( N \) such prime numbers and denote this set by \( P \):

\[
P = \{p_1, p_2, \ldots, p_N\} \quad \text{where} \quad p_i \equiv 3 \pmod{4}
\]

Consider the number \( a = 4 \prod_{i=1}^{N} p_i - 1 \). Since:

\[
a = 4m - 1 = 4(m - 1) + 3
\]

\( a \) cannot be a prime since it is congruent to 3 modulo 4 and greater than \( p_N \). \( a \) is divisible by primes \( q_j \):

\[
a = \prod_{j=1}^{l} q_j^{r_j}
\]

No \( p_i \in P \) divides \( a \) and:

\[
\text{remainder of } \frac{a}{p_i} \text{ is } p_i - 1
\]

Thus, none of the \( q_j \) are in \( P \), \( q_j \neq 2 \) since \( a \) is odd and:

\[
q_j \equiv 1 \pmod{4}
\]

Using the induction on \( r \), if \( n \equiv 1 \pmod{4} \) then \( n^r \equiv 1 \pmod{4} \). Therefore, \( a \equiv 1 \pmod{4} \), contradicting \( a \equiv 3 \pmod{4} \). \(\blacksquare\)

### 5. Rationality of Cube Root of 2

Assume \( p \) and \( q \) such that \(\sqrt[3]{2} = \frac{p}{q}\) and \(\gcd(p, q) = 1\), then:

\[
2 = \frac{p^3}{q^3} \quad \Rightarrow \quad 2q^3 = p^3
\]

Since \( p^3 \) is even, if \( p \) is odd, then:

\[
p = 2k + 1 \quad \Rightarrow \quad p^3 = 8k^3 + 12k^2 + 6k + 1
\]

This is odd, hence \( p \) is even, i.e., \( p = 2k \). Thus:

\[
2q^3 = (2k)^3 = 8k^3 \quad \Rightarrow \quad q^3 = 4k^3
\]

\( q^3 \) is even, and so \( q \) is even. Hence \(\gcd(p, q) \mid 2\). \(\blacksquare\)
```

---

```markdown
## Study Notes: Calculus and Algebra

### Key Concepts and Explanations

#### 6. Geometry of Lines and Angles

- **Lines and Perpendicularity**:
  - If lines \( l_1 \) and \( l_2 \) are perpendicular to line \( m \), each cuts \( m \) at given points \( p_1 \) and \( p_2 \) respectively.
  - Assume \( l_1 \) and \( l_2 \) are not parallel, meaning they meet at a point \( x \). Points \( p_1, p_2, x \) form a triangle.
  - The angles of the triangle are \( \frac{\pi}{2}, \frac{\pi}{2}, \) and \( \alpha \), with \( \alpha > 0 \), since \( l_1 \neq l_2 \).
  - The angles sum to \( \pi + \alpha > \pi \).

  ![Diagram of lines \( l_1 \), \( l_2 \), and \( m \)](image-url)

### Proofs by Induction

#### 7. Induction Proof on \( n \)

- **Base Case**:
  - For \( n = 4 \), \( 4! = 24 > 16 = 2^4 \).

- **Inductive Step**:
  - Assume \( n! > 2^n \).
  - Show \( (n + 1)! = (n + 1)n! > (n + 1)2^n \).
  - For \( n \geq 4 \), \( (n + 1) > 2 \).
  - Therefore, \( (n + 1)! > 2 \cdot 2^n = 2^{n+1} \).

#### 8. Proof of Multiples

- **Base Case**:
  - For \( n = 1 \), \( 1^3 - 1 = 0 \), a multiple of 6.

- **Inductive Step**:
  - Assume \( n^3 - n = 6k \) for some integer \( k \).
  - For given \( k \in \mathbb{Z} \), \( (n + 1)^3 - (n + 1) = (n + 1)^3 + 3n^2 + 3n + 1 - (n + 1) \).
  - Simplifies to \( 6k + 3n(n + 1) \).
  - Since \( n(n + 1) \) is even, \( 3n(n + 1) \) is a multiple of 6.
  - Thus, \( (n + 1)^3 - (n + 1) = 6(k + l) \).

#### 9. Product of Prime Numbers

- **Base Cases**:
  - \( n = 2 \) and \( n = 3 \) are prime numbers.
  - \( n = 4 \) is \( 2 \cdot 2 \), a product of primes.

- **Proof for \( n + 1 \)**:
  - Assume all numbers between 2 and \( n \) are products of primes.
  - If \( n + 1 \) is prime, done. If not, \( n + 1 = ab \).
  - Both \( a \) and \( b \) can be expressed as products of primes.

- **Specific Examples**:
  - \( n = 12, x = 3, y = 0 \)
  - Verified for \( n \in \{12, 13, 14, 15\} \).

- **Inductive Step**:
  - For \( n \geq 15 \), use \( 12 \leq n - 3 \),
  - Express \( n + 1 \) as \( (n - 3) + 4x + 5y \).
```
