# Unit 1 Discrete Mathematics

```markdown
# Calculus and Algebra

## Unit 1: Discrete Mathematics

### Core Concepts and Explanations

Discrete mathematics encompasses a wide array of topics that involve distinct and separate values. It forms the backbone of computer science and includes study areas such as graph theory, algorithms, and combinatorics.

### Definitions

- **Set Theory**: A branch of mathematical logic that studies sets, which are collections of objects.
  - **Example**: A set of natural numbers: \( \{1, 2, 3, \ldots\} \)

- **Graph Theory**: The study of graphs, which are mathematical structures used to model pairwise relations between objects.
  - **Example**: A network of nodes connected by edges.

### Important Formulas and Their Meanings

- **Combination Formula**: \( C(n, k) = \frac{n!}{k!(n-k)!} \)
  - **Meaning**: Calculates the number of ways to choose \( k \) items from \( n \) items without regard to order.

- **Permutation Formula**: \( P(n, k) = \frac{n!}{(n-k)!} \)
  - **Meaning**: Calculates the number of ways to choose \( k \) items from \( n \) items with regard to order.

### Examples

1. **Set Operations**:  
   - Union: \( A \cup B \), the set of elements in either set \( A \), \( B \), or both.
   - Intersection: \( A \cap B \), the set of elements common to both set \( A \) and \( B \).

2. **Graph Example**:  
   - A social network where nodes represent people and edges represent friendships.

### Key Arguments or Reasoning

- Discrete mathematics provides the mathematical foundations necessary for the precise mathematical descriptions that computer science requires.

- Understanding discrete structures is crucial for designing efficient algorithms.

### Detailed Descriptions of Graphs, Charts, or Diagrams

While this unit might include various graphs or diagrams illustrating relationships in graph theory or set operations, no specific graphical content is provided in this slide.
```

---

```markdown
# Discrete Mathematics

### Definition
Discrete Mathematics refers to the study of any objects that can be counted using integers.

### Focus for the Unit
For this entire unit, we will only work with integers.

### Mathematical Set
The set of integers is represented by:

\[ \mathbb{Z} = \{ ..., -3, -2, -1, 0, 1, 2, 3, ... \} \]

#### Explanation
- **Integers**: A set of numbers that includes all whole numbers and their negative counterparts.
- **Symbol \(\mathbb{Z}\)**: Represents the complete set of integers.

#### Key Concept
- Discrete mathematics involves elements that can be distinctly separated and counted.
```

---

```markdown
# Contents

## 1. Modular Arithmetic

### Core Concepts and Explanations
- **Integer Division**: The process of dividing one integer by another, yielding a quotient and a remainder.
  
- **Prime Numbers**: Natural numbers greater than 1 that have no divisors other than 1 and themselves.

- **Primality Test**: Algorithms to determine if a given number is prime.

- **Fundamental Theorem of Arithmetic**: Every integer greater than 1 is either a prime or can be factorized into prime numbers in a unique way.

- **Euclid's Theorem**: There are infinitely many prime numbers.

- **The GCD (Greatest Common Divisor)**: The largest positive integer that divides two numbers without a remainder.

- **Coprime Integers**: Two integers are coprime if their GCD is 1.

### Formulas and Their Meaning
- **Euclid's Algorithm**: An efficient method to compute the GCD of two integers.

- **Congruences**: A way to express that two numbers have the same remainder when divided by a third number. If \( a \equiv b \pmod{n} \), then \( n \) divides \( a-b \).

- **Solving Congruences**: Finding solutions to equations involving congruences, often using techniques like the Chinese Remainder Theorem.

- **Diophantine Equations**: Polynomial equations that require integer solutions.

- **Extended Euclid's Algorithm**: Extends Euclid's algorithm to find integer coefficients \( x \) and \( y \) such that \( ax + by = \text{GCD}(a, b) \).

## 2. Cryptography

### Basics
- Introduction to securing communication through encoding and decoding messages.

### Classic Cryptography Setup
- **Cryptographic Cipher**: Methods used to encode and decode information.

#### Examples
- **The Caesar Cipher**: A substitution cipher where each letter in the plaintext is shifted a certain number of places down or up the alphabet.

### Private Key and Public Key Systems
- **Private Key Elementary Algorithm**: A cryptographic algorithm that uses the same key for both encryption and decryption, requiring secure key exchange.

- **Public Key Cipher**: A cryptographic system that uses pairs of keys, one public and one private. Public key is used for encryption, while the private key is used for decryption.

- **The RSA Algorithm**: A public-key cryptosystem widely used for secure data transmission. It is based on the mathematical difficulty of factoring the product of two large prime numbers.

```

---

```markdown
# 01 Modular Arithmetic

## Core Concepts and Explanations

Modular arithmetic is a system of arithmetic for integers where numbers "wrap around" upon reaching a certain value—the modulus. This is similar to how an analog clock resets after 12 hours.

## Definitions

- **Modulus (mod)**: The number at which we start back at zero. In clock arithmetic, the modulus is 12 or 24, depending on the time system.

## Key Concepts

- **Congruence**: Two numbers are said to be congruent modulo some number if they both have the same remainder when divided by that number.

## Examples

1. **24 ≡ 0 (mod 24)**:
   - This is because when you divide 24 by 24, the remainder is 0.
   - This concept is similar to how the day resets after 24 hours.

2. **13 ≡ 1 (mod 12)**:
   - When you divide 13 by 12, the remainder is 1.
   - This is akin to saying that after 13 hours from midnight, it is 1 o'clock.

## Important Notes

- Modular arithmetic is used in various fields including computer science, cryptography, and number theory.
  
- It is essential for understanding cycles and periods in mathematical functions and real-world applications such as calculating days of the week or clock arithmetic.

## Conclusion

Understanding modular arithmetic helps in solving problems involving cycles and repetitive patterns. The analogy of a clock helps in grasping how numbers wrap around under a defined modulus.
```

---

```markdown
# 01. Modular Arithmetic. Integer Division

## Definition

- For two integers \( a \) and \( b \), it is said that **a divides b**, \( a \mid b \), if there exists an integer \( k \) such that \( b = ka \).

  - Mathematically, we can write the definition as follows: Let \( a, b \in \mathbb{Z} \). \( a \mid b \iff \exists k \in \mathbb{Z}: b = ka \).

  - Equivalently, **a** is a factor or a divisor of **b**, and **b** is a multiple of **a**.

  - For \( a \neq 0 \), the above definition is equivalent to \( a \mid b \iff \frac{b}{a} \in \mathbb{Z} \).

  - A useful equivalent definition: the **remainder** of the division \( \frac{b}{a} \) is zero.

  - If no such integer \( k \) exists, it is said that \( a \) does **not** divide \( b \): \( a \nmid b \).
```

---

```markdown
# 01. Modular Arithmetic. Integer Division

## Examples

- **3 | 12**  
  - Explanation: Because \( 12 = 4 \cdot 3 \)

- **\(-5 | 10\)**  
  - Explanation: Because \( 10 = (-2) \cdot (-5) \)

- **7 | 7 and 7 | \(-7\)**

- **4 | 0**  
  - Explanation: Because \( 0 = 4 \cdot 0 \), but \( 4 \nmid 5 \) because \( \frac{5}{4} \notin \mathbb{Z} \)

- **0 | 0**  
  - Explanation: Because \( 0 = z \cdot 0, \forall z \in \mathbb{Z} \)

- **0 \nmid 4**  
  - Explanation: Because there is no integer \( q \) such that \( 4 = q \cdot 0 \)
```

---

```markdown
# 01. Modular Arithmetic. Integer Division

## Properties (prove them)

For all \( a, b, c \in \mathbb{Z} \),

- **Property 1**: If \( a \mid b \) and \( b \mid c \), then \( a \mid c \)
  - Explanation: If \( a \) divides \( b \) and \( b \) divides \( c \), then \( a \) must divide \( c \). This follows from the transitive nature of divisibility.

- **Property 2**: If \( a \mid b \) and \( a \mid c \), then \( a \mid (db + ec) \) for any integers \( d \) and \( e \)
  - Explanation: If \( a \) divides both \( b \) and \( c \), it must also divide any linear combination of \( b \) and \( c \).

- **Property 3**: If \( a \mid b \) and \( b \mid a \), then \( |a| = |b| \)
  - Explanation: If both \( a \) divides \( b \) and \( b \) divides \( a \), the absolute values of \( a \) and \( b \) must be equal.

- **Property 4**: If \( a \mid b \) and \( b \neq 0 \), then \( |a| \leq |b| \)
  - Explanation: If \( a \) divides \( b \) and \( b \) is non-zero, then the absolute value of \( a \) cannot exceed that of \( b \).
```

---

```markdown
# Modular Arithmetic: Prime Numbers

## Definition
- **Prime Number**: An integer greater than 1, the only factors of which are 1 and itself.
  - *Origin*: From Latin "primus" meaning foremost, of the highest quality.

## Examples
- **First 10 Prime Numbers**: 2, 3, 5, 7, 11, 13, 17, 19, 23, and 29.
- **Largest Known Prime Number** (as of 2024): 
  - Formula: \(2^{136279841} - 1\)
  - Digits: 41,024,320

--- 
*Note: All examples and information are part of an educational exploration of prime numbers.*
```

---

```markdown
# 01. Modular Arithmetic. Primality Test

## Theorem

- If an integer \( a \) greater than 1 does not have any prime divisors lower than or equal to \( \sqrt{a} \), then \( a \) is prime.

## Proof (Contraposition)

- **Assumption**: Suppose \( a \) is not prime.
  - Then there exist integers \( b, c > 1 \), with \( b \leq c < a \), such that \( a = bc \).

- **Inequality Manipulation**:
  - Multiplying the inequality by \( b \) yields \( b^2 \leq bc = a \), so \( b \leq \sqrt{a} \).

- **Conclusion**:
  - Therefore, every non-prime number must have a divisor no greater than its square root.
```

---

```markdown
# 01. Modular Arithmetic. Primality Test

## Examples

- **Is 221 prime?**
  - We have \( \sqrt{221} \approx 14.87 \).
  - Dividing 221 by 2, 3, 5, 7, 11, and 13:
    - Only 13 divides 221 (\(13 \mid 221\)).
  - Conclusion: 221 is not prime (in fact, \( 221 = 13 \cdot 17 \)).

- **Is 307 prime?**
  - We have \( \sqrt{307} \approx 17.52 \).
  - Dividing 307 by 2, 3, 5, 7, 11, 13, and 17:
    - None of these primes divides 307.
  - Conclusion: 307 is prime.
```

---

```markdown
# Modular Arithmetic. Fundamental Theorem of Arithmetic

## Theorem
- Every integer greater than 1 can be written as a unique product of prime factors, referred to as its (prime) factorization.

## Examples
- \(10 = 2 \cdot 5\)
- \(1008 = 2^4 \cdot 3^2 \cdot 7\)
- \(2025 = 3^4 \cdot 5^2\)

## Proof (reductio ad absurdum)
- Assume there are two different products of prime factors that lead to the same number...
```

---

```markdown
# 01. Modular Arithmetic. Euclid’s Theorem

## Theorem
- **There are infinite prime numbers.**

## Proof #1 (reductio ad absurdum)
- **Assume there are just n prime numbers:** \( p_1, p_2, \ldots, p_n \), and let \( a = p_1 \cdot p_2 \cdot \cdots \cdot p_n + 1 \).
  - None of the \( p_i \) divide \( a \) (because the remainder of \( \frac{a}{p_i} \) is 1), so \( a \) itself is prime!

## Proof #2 (direct)
- \(\forall a \in \mathbb{Z}\), let \( b = a! + 1 \); it’s clear that \( b > a \).
  - None of the numbers up to \( a \) are factors of \( b \), so either \( b \) itself is prime or, at least, is the product of prime numbers greater than \( a \).

![Image of Euclid](image with Euclid's portrait)
```

---

```markdown
# 01. Modular Arithmetic. The GCD

## Definition

- The **greatest common divisor** (GCD) of two integers \( a \) and \( b \), not both zero, is the largest positive integer dividing both \( a \) and \( b \). It is denoted as \( \text{gcd}(a, b) \).

## Examples

- \( \text{gcd}(10, 15) = 5 \) since \( 10 = 2 \cdot 5 \) and \( 15 = 3 \cdot 5 \).
- \( \text{gcd}(18, 27) = 9 \) since \( 18 = 2 \cdot 3^2 \) and \( 27 = 3^3 = 3 \cdot 3^2 \).

## Note

- There is always at least one common divisor, 1, and there is a finite number of common divisors of any two integers, hence the GCD always exists.
```

---

```markdown
# 01. Modular Arithmetic. Coprime Integers

## Definition
- Two integers **a** and **b** are said to be **coprime** (or **relatively prime**) if **gcd(a, b) = 1**.

## Examples
- **10** and **15** are not coprime, since **gcd(10, 15) = 5**.
- **18** and **35** are coprime, since **gcd(18, 35) = 1**.

## Question
- **In general, if the numbers are large and/or obtaining their factorization is difficult, how can we calculate the GCD? Is there an easy way to get it?**
```

---

```markdown
# 01. Modular Arithmetic. Euclid’s Algorithm

## Theorem (Euclid’s Algorithm)

- **Concept**: Given two non-zero integers `a` and `b` with \(|b| \le |a|\), the greatest common divisor, \(\gcd(a, b)\), is the last non-zero value in a sequence of remainders obtained through the procedure described below.

### Procedure:

1. **Initialization**:
   - \(r_0 = a\)
   - \(r_1 = b\)

2. **Iterative Step**:
   - For each \(i\), \(r_i\) is the remainder when dividing the two previous remainders:
     \[
     r_{i-2} = q_i r_{i-1} + r_i
     \]
   - Here, \(q_i\) is the quotient of \(\frac{r_{i-2}}{r_{i-1}}\).

## Proof #1 (Main Steps)

- Assume **a** and **b** are both positive, noting that:
  \[
  \gcd(a, b) = \gcd(|a|, |b|)
  \]

- Since \(0 < r_i < r_{i-1}\), the process will conclude in at most **b** steps.

- \(\gcd(a, b)\) divides \(r_i\) for all \(i \in \{1, \ldots, n\}\) and therefore, \(\gcd(a, b) < r_i\) for all \(i \in \{1, \ldots, n\}\).

### Summary:

- This procedure effectively reduces the problem of finding the GCD of two numbers by iteratively decreasing the size of the numbers involved through division and remainder operations, ensuring eventual computation of the GCD.

```

---

```markdown
# 01. Modular Arithmetic. Euclid’s Algorithm

## Example

### Calculate gcd(1053, 481)

1. \( r_0 = 1053 \)
2. \( r_1 = 481 \)
3. \( r_2 = 91 \), since \( 1053 = 2 \cdot 481 + 91 \)
4. \( r_3 = 26 \), since \( 481 = 5 \cdot 91 + 26 \)
5. \( r_4 = 13 \), since \( 91 = 3 \cdot 26 + 13 \)
6. \( r_5 = 0 \), since \( 26 = 2 \cdot 13 + 0 \)

Therefore, \( \text{gcd}(1053, 481) = 13 \).

## Worth Noting

- \( r_i \) can be obtained from 1053 and 481:
  - \( r_0 = 1 \cdot 1053 + 0 \cdot 481 \)
  - \( r_1 = 0 \cdot 1053 + 1 \cdot 481 \)
  - \( r_2 = 1 \cdot 1053 - 2 \cdot 481 \)
  - \( r_3 = -5 \cdot 1053 + 11 \cdot 481 \)
  - \( r_4 = 16 \cdot 1053 - 35 \cdot 481 \)
  - \( r_5 = -37 \cdot 1053 + 81 \cdot 481 \)

- **Generalization for all \( r_i \):**
  - The numbers \( a_i \) and \( b_i \), such that \( r_i = a_i a + b_i b \), can be calculated as follows:
    - \( a_0 = 1 \), \( a_1 = 0 \), \( b_0 = 0 \), and \( b_1 = 1 \)
    - Recursive definition:
      - \( a_i = a_{i-2} - q_i a_{i-1} \)
      - \( b_i = b_{i-2} + q_i b_{i-1} \)
```

---

```markdown
# 01. Modular Arithmetic. Congruences

## Definition

- For two integers \( a \) and \( b \), and for a positive integer \( m \), it is said that **\( a \) is congruent to \( b \) modulo \( m \)** if both \( a \) and \( b \) yield the same remainder when divided by \( m \). This is denoted as \( a \equiv b \pmod{m} \).
  - The symbol “\( \equiv \)” is pronounced as “is congruent to”, and \( m \) is called the modulus.

## Notes

- Mathematically, \( a \equiv b \pmod{m} \iff m \mid (a - b) \iff \) There exists an integer \( k \) such that \( a - b = km \)

- If \( a \) and \( b \) yield different remainders when divided by \( m \), then \( a \not\equiv b \pmod{m} \iff m \nmid (a - b) \)
```

---

```markdown
# 01. Modular Arithmetic. Congruences

## Examples

### 1. 23 ≡ 11 (mod 12)
- **Explanation**: 
  - Note that 12 | (23 – 11)
  - This indicates that 23 and 11 have the same position on a 12-hour clock.
  - Example: 23:00 and 11:00 are both marked as 11 o’clock on the analog clock.

### 2. 13 ≡ 33 (mod 10)
- **Explanation**: 
  - 10 | (13 – 33)
  - This shows that 13 and 33 give the same remainder when divided by 10.

### 3. 21 ≡ 0 (mod 7)
- **Explanation**:
  - 7 | 21
  - 21 is completely divisible by 7, leaving a remainder of 0.

### 4. 21 ≢ 22 (mod 7)
- **Explanation**:
  - 21 and 22 yield different remainders when divided by 7 (0 and 1, respectively).
```

---

```markdown
# 01. Modular Arithmetic. Congruence

## Properties

For any integers \(a\), \(b\), and \(c\) and any positive integer \(m\),

- **Reflexive Property:**
  - \(a \equiv a \pmod{m}\)

- **Symmetric Property:**
  - If \(a \equiv b \pmod{m}\), then \(b \equiv a \pmod{m}\)

- **Transitive Property:**
  - If \(a \equiv b \pmod{m}\) and \(b \equiv c \pmod{m}\), then \(a \equiv c \pmod{m}\)

- **Operations with Congruences:**
  - If \(a \equiv A \pmod{m}\) and \(b \equiv B \pmod{m}\), then:
    - Addition: 
      - \(a + b \equiv A + B \pmod{m}\)
    - Subtraction:
      - \(a - b \equiv A - B \pmod{m}\)
    - Multiplication:
      - \(a \cdot b \equiv A \cdot B \pmod{m}\)
```

---

```markdown
# 01. Modular Arithmetic. Solving Congruences

- **Core Concept**: Any congruence of the form \( f(x) \equiv c \ (\text{mod } m) \), where \( f: \mathbb{Z} \rightarrow \mathbb{Z} \) is a function and \( c \in \mathbb{Z} \), can be solved for the unknown \( x \) by computing the congruence of all values \( f(x) \) for all integers \( x \in \{ 0, 1, 2, \ldots, m - 1 \} \), and comparing them to \( c \).

### Example: Solve \( 3x \equiv 4 \ (\text{mod } 7) \)

- **Solution**: The solution is \( x \equiv 6 \ (\text{mod } 7) \), since it is the only value of \( x \) in the table yielding a congruence of \( 3x \) equal to 4.

#### Modulo 7 Table:
- **Column Headings**: \( x \equiv \)
- **Row Data**:
  - \( x \equiv \) : 0, 1, 2, 3, 4, 5, 6
  - \( 3x \equiv \) : 0, 3, 6, 2, 5, 1, **4**

### Note

- **Impractical for Large \( m \)**: This method is impractical for large \( m \). We will use Euclid once again to solve congruences.
```

---

```markdown
# 01. Modular Arithmetic. Solving Congruences

## Examples

### Example 1: Solving Linear Congruence

**Problem:**

Solve \(23 \equiv 2x - 3 \pmod{6}\).

**Solution:**

- Apply the properties to simplify: 

  \[
  23 \equiv 2x - 3 \pmod{6} \iff 2x \equiv 2 \pmod{6}
  \]

  (Note: This is not equivalent to \[ x \equiv 1 \pmod{6} \]; be careful!)

- **Diagram: Modulo 6 Computations**

  \[
  \begin{array}{c|cccccc}
  x \equiv & 0 & 1 & 2 & 3 & 4 & 5 \\
  \hline
  2x \equiv & 0 & 2 & 4 & 0 & 2 & 4 \\
  \end{array}
  \]

- **Conclusion:** 

  \[
  23 \equiv 2x - 3 \pmod{6} \iff x \equiv 1,4 \pmod{6}
  \]

### Example 2: Solving Quadratic Congruence

**Problem:**

Solve \(x^2 \equiv 1 \pmod{4}\) and \(x^2 \equiv 2 \pmod{4}\).

**Solution:**

- **Diagram: Modulo 4 Computations**

  \[
  \begin{array}{c|cccc}
  x \equiv & 0 & 1 & 2 & 3 \\
  \hline
  x^2 \equiv & 0 & 1 & 0 & 1 \\
  \end{array}
  \]

- **Conclusion for \(x^2 \equiv 1 \pmod{4}\):**

  \[
  x^2 \equiv 1 \pmod{4} \iff x \equiv 1,3 \pmod{4}
  \]

- **Conclusion for \(x^2 \equiv 2 \pmod{4}\):**

  \[
  x^2 \equiv 2 \pmod{4} \text{ has no solutions}
  \]
```

---

```markdown
# 01. Modular Arithmetic. Solving Congruences

## Note

- In cryptography, solving congruences of the form \( a \cdot x \equiv 1 \pmod{m} \) is often necessary for given integers \( a \) and \( m \), where \( m \) is large.

## Example: Solve \( 11x \equiv 1 \pmod{98} \)

- The congruence \( 11x \equiv 1 \pmod{98} \) implies \( 98|(11x - 1) \), which is equivalent to \(\exists y \in \mathbb{Z}\) such that \( 11x - 1 = 98y \).

- This further simplifies to:
  \[
  11x - 98y = 1
  \]

- **Solving the Congruence**:
  - Solving the congruence is equivalent to finding the integer solutions of the equation.
  - By inspection, \( x = 9 \) and \( y = 1 \) work.

- **General Procedure Question**:
  - Is there a general procedure to find the integer solutions of an equation with integer coefficients?

```

---

```markdown
# 01. Modular Arithmetic. Diophantine Equations

## Definition

- **Diophantine (or linear integer) equation**: An equation of the form 

  \[
  ax + by = c
  \]

  where \(a\), \(b\), and \(c\) are given integers, and \(x\) and \(y\) are unknown integers.

## Note

- **Nonlinear integer equations**, like the **Fermat equation** \(x^n + y^n = z^n\), are out of the scope of this course, but they are actively studied by mathematicians.

  - *Example*: Andrew Wiles proved that the Fermat equation has no positive integer solutions for any \(n \geq 3\), more than 300 years after Fermat himself claimed it!

## Additional Information

- Illustration of Diophantus of Alexandria (c. 200 AD).
```

---

```markdown
# Modular Arithmetic: Diophantine Equations

## Theorem (Solutions of Linear Integer Equations)

- Let \( a, b, g \in \mathbb{Z} \): \( g = \text{gcd}(a, b) \)
- The linear integer equation \( ax + by = c \) has solutions if and only if \( g \mid c \).

## Proof of \( \Rightarrow \)

- Since \( g \mid a \) and \( g \mid b \), it follows that \( g \mid (am + bn) \), \( \forall m, n \in \mathbb{Z} \); in particular, \( g \mid c \).

## Proof of \( \Leftarrow \)

- From the procedure set out on slide #16, we can find \( a_n \) and \( b_n \) such that \( g = a_n a + b_n b \).
- On the other hand, \( g \mid c \Rightarrow \exists k \in \mathbb{Z}: c = kg \), so \( c = kg = k(a_n a + b_n b) \Rightarrow x = ka_n \) and \( y = kb_n \) are a solution to \( ax + by = c \).
```

---

```markdown
# 01. Modular Arithmetic. Diophantine Equations

## Worth Noting

- The algorithm set out on slide #16 and Euclid’s Algorithm to find the GCD, allow us to find a solution \( x = x_0 \) and \( y = y_0 \) of the Diophantine equation \( ax + by = \gcd(a,b) \).

  - So \( x = kx_0 \) and \( y = ky_0 \) will be a solution of \( ax + by = c \).

  - (Of course, only when \( c = k \cdot \gcd(a, b) \), \( k \in \mathbb{Z} \))

- Once we have found a solution, the complete set of solutions is:

  \[
  x = x_0 + \frac{b}{\gcd(a,b)}n
  \]

  and

  \[
  y = y_0 - \frac{a}{\gcd(a,b)}n, \, \forall n \in \mathbb{Z}
  \]

### To Prove It:
- Note that:

  \[
  a = \gcd(a,b) \cdot A \quad \text{and} \quad b = \gcd(a,b) \cdot B
  \]

  - With \( \gcd(A, B) = 1 \).

- Since:

  \[
  B = \frac{b}{\gcd(a,b)} \quad \text{and} \quad A = \frac{a}{\gcd(a,b)}
  \]

  - It is clear that:

    \[
    \frac{b}{\gcd(a,b)}na = Bna = Bn \gcd(a,b) A = Anb = \frac{a}{\gcd(a,b)}nb
    \]

  - So:

    \[
    \left(x_0 + \frac{b}{\gcd(a,b)}n\right)a + \left(y_0 - \frac{a}{\gcd(a,b)}n\right)b = x_0a + y_0b + 0 = c
    \]
```

---

```markdown
# 01. Modular Arithmetic. Extended Euclid’s Algorithm

## Overview
- This section summarizes Euclid’s Algorithm and introduces an extended version to find solutions for a Diophantine equation of the form \( ax + by = c \).

## Assumptions
- \( \exists k \in \mathbb{Z}: c = k \gcd(a, b) \) (otherwise, there are no solutions).
- Assume \( a > b > 0 \) (adjustments are needed if these inequalities do not hold).

## The Extended Euclid's Algorithm

1. **Initialization**:
   - Set initial values: 
     - \( r_0 = a \), \( r_1 = b \)
     - \( a_0 = 1 \), \( a_1 = 0 \)
     - \( b_0 = 0 \), \( b_1 = 1 \)
     - \( i = 1 \)

2. **Iterative Procedure**:
   - Perform the following steps until \( r_i = 0 \):
     - Increment \( i \) by 1: \( i = i + 1 \)
     - Compute:
       - \( q_i = \left\lfloor \frac{r_{i-2}}{r_{i-1}} \right\rfloor \)
       - Update remainders: 
         - \( r_i = r_{i-2} - q_i r_{i-1} \)
     - Update coefficients:
       - \( a_i = a_{i-2} - q_i a_{i-1} \)
       - \( b_i = b_{i-2} - q_i b_{i-1} \)

3. **Solution Interpretation**:
   - \( \gcd(a, b) = r_{i-1} \)
   - Solutions for \( ax + by = c \) are given by:
     - \( x = ka_{i-1} \)
     - \( y = kb_{i-1} \)
```

---

```markdown
# Modular Arithmetic: Extended Euclid’s Algorithm

## Example: Solve \(7x + 9y = 1\)

- **Variables**:
  - \(a = 9\), \(b = 7\), and \(c = 1\) (order will be fixed at the end).

- **Algorithm**:
  - The following table summarizes the Extended Euclid’s Algorithm:

| \(i\) | \(a_i\) | \(b_i\) | \(r_i\) | \(q_i\) |
|-------|--------|--------|--------|--------|
| 0     | 1      | 0      | 9      |        |
| 1     | 0      | 1      | 7      |        |
| 2     | 1      | -1     | 2      | 1      |
| 3     | -3     | 4      | 1      | 3      |
| 4     | 7      | -9     | 0      | 2      |

- **Calculation**:
  - Since \(\gcd(9, 7) = 1 = c\), the equation has solutions.
  - A solution is \(x = 4\) and \(y = -3\) (ensure the answer is consistent with the problem).

- **General Solution Set**:
  - \(\{(x, y) : x = 4 - 9n, y = -3 + 7n, \forall n \in \mathbb{Z}\}\)
```

---

```markdown
# 01. Modular Arithmetic. Extended Euclid’s Algorithm

### Example: Solve \(34x - 38y = 200\)

- **Initial Setup:**
  - We take \(a = 38\), \(b = 34\), and \(c = 200\).
  - The signs and order will be adjusted at the end.

- **Algorithm Table:**

  \[
  \begin{array}{c|c|c|c|c}
  i & a_i & b_i & r_i & q_i \\
  \hline
  0 & 1 & 0 & 38 & \\
  1 & 0 & 1 & 34 & \\
  2 & 1 & -1 & 4 & 1 \\
  3 & -8 & 9 & 2 & 2 \\
  4 & 17 & -19 & 0 & 2 \\
  \end{array}
  \]

- **Explanation:**
  - The table summarizes the steps of the Extended Euclid’s Algorithm. 
  - \(i\) represents the iteration, \(a_i\) and \(b_i\) are coefficients, \(r_i\) are the remainders, and \(q_i\) are the quotients.

- **Solution Steps:**
  - Since \(\gcd(9, 7) = 2\) and \(\gcd(a, b) \,|\, c\), the equation has solutions.

- **Finding Solutions:**
  - A particular solution is:
    \[
    x_0 = 9 \cdot 100 = 900 \quad \text{and} \quad y_0 = 8 \cdot 100 = 800
    \]
    - This accounts for adjusted signs and order.

- **General Solution:**
  - The set of all solutions is given by:
    \[
    \{(x, y): x = 900 + 19n, \quad y = 800 + 17n, \quad \forall n \in \mathbb{Z}\}
    \]
```

---

```markdown
# 02 Cryptography

## Core Concepts

Cryptography is the practice and study of techniques for securing communication and information. It involves creating methods to convert information into a secure format that prevents unauthorized access.

### Definitions

- **Encryption**: The process of converting plaintext into ciphertext using an algorithm and a key.
- **Decryption**: The reverse process of encryption — converting ciphertext back to plaintext.
- **Cipher**: An algorithm for performing encryption or decryption.
- **Key**: A value used in the encryption and decryption process that determines the output.

### Examples

- **Caesar Cipher**: A substitution cipher where each letter in the plaintext is shifted a certain number of places down the alphabet. 
  - For example, with a shift of 1, 'A' becomes 'B', 'B' becomes 'C', and so on.

### Key Concepts

- **Symmetric Key Cryptography**: This involves the same key being used for both encryption and decryption.
- **Asymmetric Key Cryptography**: Utilizes a pair of keys, a public key for encryption and a private key for decryption.

### Important Points

- **Security**: The strength of cryptographic methods is measured by their resilience against unauthorized decryption and attacks.
- **Applications**: Cryptography is used in a wide range of applications including secure communication, data storage, electronic signatures, and more.

## Key Phrases

- **"OCVU CTG HWP!"**: This might represent an encoded message using a simple cipher, demonstrating encryption in practice. The challenge is to decode it, possibly using techniques like frequency analysis or substitution rules.
  
- **"Do Good. Do Better."**: An ethical reminder of the importance of using cryptographic techniques for the betterment and security of digital communication.

## Conclusion

Understanding cryptography is essential for developing secure communication methods and protecting information in the digital age. Whether it's through simple ciphers or complex algorithms, mastering these techniques is critical for anyone involved in computer science or cybersecurity.
```

---

```markdown
# 02. Cryptography Basics

## Definition
- **Cryptography** (from Greek *κρυπτογραφία*, "hidden drawing") is the study and application of sending information in a hidden form so that only those authorized to receive the information will be able to read it correctly.

## Note
- In this topic, information will be represented as **text** with the characters A, B, C, ..., X, Y, Z (the 26 standard uppercase letters of the Latin alphabet) plus the space.
- We will not consider any other symbols; the methods we will study extend straightforwardly.
- We will refer to such text as **plaintext**.
```

---

```markdown
# 02. Cryptography Basics

## Definition

- **Plaintext Integer (M)**:
  - The integer obtained from representing each letter in the plaintext.
  - Letters are represented in the order they appear, with two digits corresponding to their alphabetical order.

  - **Alphabetical Representation**:
    - A is 01, B is 02, C is 03, ..., Y is 25, and Z is 26.
    - A space is represented by 00.
    - If the first letter of the plaintext is A-I, the first zero is omitted in the plaintext integer.

## Examples

- **Example 1**:  
  - The plaintext integer of MATHS is \(M = 1301200819\).

- **Example 2**:  
  - The plaintext integer of AI IS FUN is \(M = 10900091900062114\).
  - Note: We drop the first zero of A.

## Diagram

- **Conversion Table**:

  | Code | Letter |
  |------|--------|
  | 00   | space  |
  | 01   | A      |
  | 02   | B      |
  | 03   | C      |
  | 04   | D      |
  | 05   | E      |
  | 06   | F      |
  | 07   | G      |
  | 08   | H      |
  | 09   | I      |
  | 10   | J      |
  | 11   | K      |
  | 12   | L      |
  | 13   | M      |
  | 14   | N      |
  | 15   | O      |
  | 16   | P      |
  | 17   | Q      |
  | 18   | R      |
  | 19   | S      |
  | 20   | T      |
  | 21   | U      |
  | 22   | V      |
  | 23   | W      |
  | 24   | X      |
  | 25   | Y      |
  | 26   | Z      |
```

---

```markdown
# 02. Cryptography. Classic Cryptographic Setup

## Diagram Overview

- **Parties Involved:**
  - **Sender (Alice):** Originates the plaintext message.
  - **Receiver (Bob):** Reads and decrypts the received message.
  - **Eavesdropper (Eve):** Attempts to intercept the message but lacks the decryption information.

## Process Description

1. **Original Information (Plaintext):**
   - Example Used: "ONE LOVE"
   - Alice converts this text into an integer (`Plaintext integer M`).

2. **Conversion:**
   - "ONE LOVE" is converted to `1514050012152205`.

3. **Encryption:**
   - The plaintext integer `M` is encrypted to produce `Ciphertext integer C`.
   - `C` Produced: `2120110618210111`

4. **Communication Channel:**
   - Ciphertext integer `C` is sent over a communication channel to Bob.

5. **Decryption:**
   - Bob receives `C` and uses the decryption process to recover `M`.

6. **Recovery:**
   - Bob successfully converts `M` back to the original information: "ONE LOVE".

7. **Eavesdropper (Eve’s Role):**
   - Eve intercepts `C` (`2120110618210111`) but, without knowing the encryption/decryption algorithm, cannot convert it back to the original plaintext. The intercepted ciphertext appears as "UTKFRUAK ???".

## Core Concepts and Definitions

- **Plaintext (Original Information):** The initial unencrypted message intended to be sent securely.
- **Plaintext Integer M:** The numerical representation of the plaintext after conversion.
- **Ciphertext Integer C:** The encrypted version of `M`, designed to be unintelligible to unauthorized parties.
- **Encryption:** The process of converting plaintext into ciphertext using an algorithm.
- **Decryption:** The process of reverting the ciphertext back to the original plaintext.
- **Communication Channel:** The medium through which encrypted data is transmitted to the receiver.
- **Eavesdropping:** Unauthorized interception of communication by a third party.

## Key Arguments

- **Security Through Encryption:** The main principle is the secure conversion of plaintext to ciphertext, making the message inaccessible to eavesdroppers like Eve.
- **Importance of Algorithm Knowledge:** Without knowledge of the specific encryption/decryption algorithm, intercepted ciphertext cannot be correctly translated back to plaintext.
```

---

```markdown
# 02. Cryptography: Cryptographic Cipher

## Definition

- **Cryptographic Cipher**: An invertible function \( f: \mathbb{Z} \rightarrow \mathbb{Z} \) applied by an encryption algorithm to a plaintext integer \( M \).
- The result is the **ciphertext integer** \( C \) (i.e., \( f(M) = C \)).

## Notes

- Even in simple examples, it may be impossible to write down \( f \) completely for a given \( M \), using elementary functions.
- A cipher \( f \) must have an inverse \( f^{-1} \) to allow the receiver to uniquely recover the correct plaintext from the ciphertext:  
  \( f(M) = C \iff M = f^{-1}(C) \).

## Diagram

- Visual representation of the encryption and decryption process:
  - \( M \) (Plaintext) is transformed to \( C \) (Ciphertext) using function \( f \).
  - \( C \) can be transformed back to \( M \) using the inverse function \( f^{-1} \).
```

---

```markdown
## 02. Cryptography. The Caesar Cipher

- **Julius Caesar** was a famous practitioner of cryptography. In his military and private correspondence, he employed what is now called the **Caesar cipher**.
- Each letter in a plaintext is replaced by the letter a fixed number of positions away (either above or below) in the alphabetic ordering.

### Example: Shifting Above by 3

- **Plaintext:** ROMA (18151301)
  - Becomes: URPD (21181604)

- **Cryptographic Cipher:** 
  - The function is \( f(x) = x + 3 \, (\text{mod} \, 27) \).
  - This function is applied to the alphabetic order number \( x \) of each letter of the original message.

- **Decoding:**
  - To decode a ciphertext using this cipher, shift each letter in the ciphertext by 3: 
  - \( f^{-1}(y) = y - 3 \, (\text{mod} \, 27) \).

### Diagram Explanation

- The diagram illustrates the shifting in the alphabet:
  - Letters X, Y, Z are followed by a 'space', then A, B, C, D, E, F...
  - Shows how each letter is shifted by 3 positions ahead in this cipher system.

- This shifting is a simple linear transformation applied over modulo 27, which wraps around when reaching the end of the alphabet.

```

---

```markdown
## 02. Cryptography. Private Key Elementary Algorithm

- **Concept**:
  - Instead of adding the same amount to each letter, the sender and the receiver agree on a secret encryption key (e.g., WONDERLAND, 23 15 14 04 05 18 12 01 14 04).

- **Procedure**:
  - **Encryption**:
    - The sender encrypts the message by adding the encryption key and taking the congruent result, modulo 27, for each letter.
    - The encryption key will be truncated or repeated to fit the length of the message to be sent.
    - **Example**:
      - Message: **"ONE LOVE"** (15 14 05 00 12 15 22 05)
      - Encryption Key: **WONDERLA** (23 15 14 04 05 18 12 01)
      - Encrypted Message: **"ONE LOVE + WONDERLA"**
        - Calculation: 15+23, 14+15, 05+14, 00+04, 12+05, 15+18, 22+12, 05+01
        - Result: 11, 02, 19, 04, 17, 06, 07, 06
        - Encrypted as: **KBSDQFGF**

  - **Decryption**:
    - The receiver calculates the decryption key as the complement to 27 of the encryption key and follows the same procedure to decrypt the message.
    - **Example**:
      - Decryption Key: Complement of Encryption Key (23 15 14 04 05 18 12 01)
        - Calculation: 27-23=4, 27-15=12, 27-14=13, etc.
        - Resulting Key: **DLMWVIOZMW** (04 12 13 23 22 09 15 26 13 23)
      - Decrypted Message: **"KBSDQFGF + DLMWVIOZMW"**
        - Calculation: 11+4, 02+12, 19+13, 04+23, 17+22, 06+9, 07+15, 06+26
        - Result: **15 14 05 00 12 15 22 05**
        - Decrypted as: **"ONE LOVE"**
```

---

```markdown
## 02. Cryptography. Public key cipher

### Core Concepts

- **Private Key Cryptography**: 
  - In private key cryptographic algorithms (like the Caesar cipher), the cipher (encryption key) is secret and known only to the sender and receiver.

- **Public Key Cryptography**:
  - In public key cryptographic algorithms, such as RSA, the cipher (encryption key) `f` is made public by the receiver. However, the inverse cipher (decryption key) `f^{-1}` is extremely difficult to determine from `f` and is kept secret by the receiver.
  - Using `f^{-1}`, the receiver can decrypt any ciphertext received.

### Key Insight

- The challenge in designing a public key algorithm is to find a function `f` whose inverse `f^{-1}` is nearly impossible to obtain in practice when only `f` is known.
- The RSA algorithm capitalizes on the difficulty of factoring extremely large numbers to achieve this.

### Diagram Explanation

- **Diagram Structure**:
  - **Sender (Alice)** uses the public function `f` to encrypt a message `M`, resulting in ciphertext `C`.
  - **Receiver (Bob)** publicly announces `f`, allowing anyone to encrypt messages. Bob alone can decrypt `C` back to `M` using the secret function `f^{-1}`.

- **Message Content in Diagram**:
  - Bob states to the world: "I make public the function (cipher) `f`. Anyone that wants to message me, encrypt your plaintext with `f`. FYI: `f^{-1}` is hard to find, but I have it!"

### Formula

- **Encryption**: `f(M) = C`
  - Where `M` is the plaintext message, and `C` is the ciphertext.
  
- **Decryption**: `f^{-1}(C) = M`
  - `f^{-1}` is the secret function known only to the receiver that decrypts the ciphertext `C` back to the original message `M`.
```

---

```markdown
# 02. Cryptography. Public Key Cipher

## Properties

- **Public Key Algorithm**: 
  - The sender makes public the same cipher to everyone in the network.
  - No need for an exchange of keys.

- **Private Key Cryptographic Algorithms**:
  - Require a secure exchange of secret keys between individuals in a network.
  - Can be impractical in large networks due to the need for regular key exchanges for security.

- **Public Key Algorithms in Modern Networks**:
  - Used in large networks, such as the Internet.
  - Example: RSA algorithm.

## Diagram Explanation

- **Sender** (Alice):
  - Uses a public function (cipher) `f` to send `f(M) = C`.
  - `M` is the original message, `C` is the encrypted message.

- **Public Announcement**:
  - The sender makes the function `f` public.
  - Encrypt plaintext with `f`. 
  - The inverse `f^(-1)` is hard to find but is known to the sender.

- **Receiver** (Bob):
  - Receives `f^(-1)(C) = M`, decrypting to obtain the original message `M`.
```

---

```markdown
# 02. Cryptography: The RSA Algorithm

## Key Figures
- **Adi Shamir**
- **Ron Rivest**
- **Leonard Adleman**

These individuals are the co-inventors of the RSA algorithm, a foundational element in the field of cryptography.

## RSA Algorithm Overview

### Core Concept
RSA (Rivest-Shamir-Adleman) is an asymmetric cryptographic algorithm used widely for secure data transmission. In asymmetric cryptography, keys come in pairs — one public and one private. The RSA algorithm relies on the fact that while it is easy to multiply two large prime numbers together, it’s difficult to factor their product. This asymmetry is the foundation of its security.

### Key Terms
- **Asymmetric Cryptography:** Utilizes a pair of keys — public and private — for encryption and decryption. 
- **Public Key:** Can be shared openly and is used for encrypting messages.
- **Private Key:** Kept secret and is used for decrypting messages.
  
### RSA Process
1. **Key Generation:**
   - Select two large prime numbers, \( p \) and \( q \).
   - Compute \( n = p \times q \). \( n \) is used as the modulus for both keys.
   - Calculate \( \phi(n) = (p-1) \times (q-1) \).
   - Select an integer \( e \) such that \( 1 < e < \phi(n) \) and \( e \) is coprime with \( \phi(n) \).
   - Compute \( d \), the modular multiplicative inverse of \( e \) modulo \( \phi(n) \).
   - Public Key: \( (e, n) \)
   - Private Key: \( (d, n) \)
  
2. **Encryption:**
   - Convert the plaintext message to an integer \( m \) such that \( 0 \leq m < n \).
   - Compute ciphertext \( c \) using the formula: \( c \equiv m^e \mod n \).
  
3. **Decryption:**
   - Compute the original message \( m \) using the formula: \( m \equiv c^d \mod n \).

### Importance of RSA
- **Security:** RSA's security leverages the mathematical difficulty of factoring large numbers.
- **Privacy:** Enables secure communication by ensuring that only the intended recipient can read the message.
- **Integrity:** Ensures that data has not been modified, as only the corresponding private key can decrypt messages encoded with the public key.

### Applications
- Used in various security protocols, including HTTPS, VPNs, and secure email services.
- Integral to public key infrastructures and digital signatures.

---

### Diagrams and Illustrations:
The photo depicts the co-inventors in front of a chalkboard with related formulas, suggesting their collaboration in developing the RSA algorithm.
```

---

```markdown
## 02. Cryptography. The RSA Algorithm

### History of the RSA

- **Rivest, Shamir, and Adleman (RSA)**:
  - Worked at MIT in the 1970s.
  - They were looking for a cipher `f` that was very difficult to invert for designing a public key cryptographic algorithm.

- **Spring of 1977**:
  - They celebrated Passover together drinking.
  - That night, Rivest was unable to sleep and spent the entire night working on the problem.
  - By the next morning, he had invented the RSA algorithm.

![Image of Rivest, Shamir, and Adleman sitting on grass](not available)

### Key Concepts of RSA Algorithm

- **Public Key Cryptography**:
  - A type of cryptography that uses pairs of keys: public keys, which may be disseminated widely, and private keys, which are known only to the owner.

- **Cipher `f`**:
  - A method of transforming a text to conceal its meaning.
  - RSA was devised as a solution for a cipher that was difficult to invert.

Illustration: An image on the left side of the page depicts three individuals in a relaxed setting, possibly representing Rivest, Shamir, and Adleman.

*Note: The image and its context are informative but not essential for understanding the RSA algorithm.*

### Conclusion

The RSA algorithm resulted from a night of intense contemplation by Rivest, leading to a breakthrough in cryptography. It's a foundational element in securing digital communication.
```

---

```markdown
# 02. Cryptography: The RSA Algorithm

## History of the RSA
- **Twist in History**: 
  - Four years before RSA was publicly known, a mathematician named Clifford Cocks from the UK's Government Communications Headquarters (GCHQ) devised the same algorithm.
  - This discovery was **classified as Secret** by GCHQ until 1997.
  - Despite Cocks' earlier involvement, the algorithm remains known as the RSA algorithm.

### Key Points:
- The RSA algorithm is a cornerstone of cryptography, crucial for secure data transmission.
- **Clifford Cocks**: 
  - Originated the idea secretly.
  - The knowledge of his work was not disclosed to the public for many years.
  - Still not widely recognized as the original inventor publicly.

### Diagram Description:
- Featured is a document labeled "SECRET" from GCHQ detailing "Non-Secret Encryption" — an early description seemingly linked to what we understand as the RSA algorithm today.
- The document outline and the photograph included serve as a historical record providing evidence of this early invention.

### URL Reference:
- Original document archived: [Clifford Cocks' Paper](https://web.archive.org/web/20180928121748/https://www.gchq.gov.uk/sites/default/files/document_files/Cliff%20Cocks%20paper%2019731120.pdf)

```

---

```markdown
## 02. Cryptography. The RSA Algorithm

### Notes

- The RSA and similar public key algorithms are widely applied. Two important areas are highlighted:

  #### Secure Sockets Layer (SSL)
  - **Definition**: The standard Internet protocol for secure communications.
  - **Functions**: 
    - Defines methods for data encryption (including RSA).
    - Ensures server authentication.
    - Maintains message integrity.
    - Provides client authentication for a TCP/IP connection.
  - **Example**: 
    - Used for encrypting information such as credit card numbers or personal information (e.g., email).
    - Information is sent securely to a server via HTTP over SSL (referred to as HTTPS).

  #### Cryptocurrencies
  - **Definition**: Digital currencies such as Bitcoin and Ethereum.
  - **Function**: Use algorithms like RSA in blockchain creation.
  - **Resource**: For a basic explanation with graphics, refer to the YouTube video *But how does bitcoin actually work?* by 3Blue1Brown.
```

---

```markdown
# 02. Cryptography. The RSA Algorithm

## Theorem (The proof is beyond the scope of the course)

- Let \( p \) and \( q \) be distinct prime numbers, \( n = pq \), and \( e \) and \( d \) be positive integers such that:

  \[
  ed \equiv 1 \pmod{(p-1)(q-1)}
  \]

- If \( 0 \leq M < n \) and \( M^e \equiv C \pmod{n} \) for \( 0 \leq C < n \), then:

  \[
  C^d \equiv M \pmod{n}
  \]

## The RSA Algorithm

- The idea of the RSA algorithm is to use this theorem with very large values of \( p \) and \( q \). Here:

  - \( M \) is the plaintext integer.
  - \( C \) is the ciphertext integer.
  - \( (e, n) \) is the public (encryption) key.
  - \( (d, n) \) is the private (decryption) key.

## Note

- **Important:** \( p \) and \( q \) must not be made public, as public knowledge would allow an eavesdropper to determine the private key \( (d, n) \) by solving the congruence:

  \[
  ed \equiv 1 \pmod{(p-1)(q-1)}
  \]
```

---

```markdown
## Cryptography: The RSA Algorithm

### Key Concepts

- **Public and Private Key Generation**
  - The receiver creates:
    - **Public Key**: \((e, n)\)
    - **Private Key**: \((d, n)\)

  - **Procedure for Key Creation:**
    - \( n = pq \), where \( p \) and \( q \) are large distinct prime numbers, typically about 300 digits long.
    - Choose \( e \) such that \( 1 < e < (p-1)(q-1) \) and \( \text{gcd}(e, (p-1)(q-1)) = 1 \).
    - Compute \( d \) such that \( 1 < d < (p-1)(q-1) \) and \( ed \equiv 1 \mod (p-1)(q-1) \).

### Encryption Process

- **Sender's Task**
  - Encrypt a plaintext integer, \( M \), using the public key \((e, n)\):
    - Condition: \( 0 \leq M < n \) (in practice, the size of \( n \) is not typically a constraint).
    - Resulting ciphertext, \( C \), is calculated as:
      \[
      M^e \equiv C \mod n
      \]
    - \( 0 \leq C < n \).

### Decryption Process

- **Receiver's Task**
  - Decrypt the ciphertext integer, \( C \), utilizing the private key \((d, n)\), to retrieve the original message \( M \):
    - The condition for \( M \): \( 0 \leq M < n \)
    - Decryption formula:
      \[
      C^d \equiv M \mod n
      \]
      for \( 0 \leq M < n \).
    - The previous theorem ensures that the receiver can confidently deduce that \( M \) is indeed the original plaintext integer.
```

---

```markdown
## 02. Cryptography. The RSA Algorithm

### Notes

- **RSA Algorithm Overview:**
  - RSA encryption relies on selecting two prime numbers, `p` and `q`, each about 300 digits long.
  - Multiplying these primes gives `n = pq`, which is about 600 digits long.
  - **Security Basis:**
    - The difficulty of factoring `n` into `p` and `q` ensures security.
    - It would take contemporary computers approximately 20,000 times the age of the Universe to factorize `n`.

- **Quantum Computing Impact:**
  - Quantum computers utilize different physical principles compared to current computers, specifically quantum physics.
  - Expected development timeline: 10-20 years.
  - **Threat to RSA:**
    - Quantum computers are projected to effectively break RSA encryption by factoring `n` in a short time.

- **Quantum Cryptography:**
  - In development alongside quantum computing.
  - Expected to replace all classical cryptography methods.
  - **Advantages:**
    - Will be unbreakable regardless of computational power, be it classical or quantum.

- **Further Learning:**
  - Consider taking the elective course **Introduction to Quantum Information** for more in-depth knowledge.
```

---

```markdown
# 02. Cryptography. The RSA Algorithm

## Example

### Given the RSA public key (5, 87), encrypt the plaintext X.

- **Plaintext integer of X (M):** 
  - \( M = 24 \)
  - \( M^e = 24^5 = 7,962,624 \equiv 36 \pmod{87} \), so \( C = 36 \)

### Decrypt as plaintext the ciphertext integer \( C = 39 \) using \( p = 5 \), \( q = 17 \), and \( e = 13 \).

- **Calculate \( n \):**
  - \( n = pq = 5 \times 17 = 85 \)

- **Find \( d \) such that:**
  - \( ed \equiv 1 \pmod{(5-1)(17-1)} \)
  - \( 13d \equiv 1 \pmod{64} \)

  There exists \( y \in \mathbb{Z} : 13d - 1 = 64y \Leftrightarrow 13d - 64y = 1 \).  
  Solve using the Extended Euclid's Algorithm with \( a = 64 \) and \( b = 13 \).

- **Solution for \( 13d - 64y = 1 \):**
  - \( d = 5 \) and \( y = 1 \)

- **Private key:** 
  - \( (5,85) \)

- **Decrypt ciphertext (C):**
  - \( C^d = 39^5 \equiv 14 \pmod{85} \), so \( M = 14 \)

### Extended Euclid’s Algorithm Table

| i  | \( a_i \) | \( b_i \) | \( r_i \) | \( q_i \) |
|----|---------|---------|-------|-------|
| 0  | 1       | 0       | 64    |       |
| 1  | 0       | 1       | 13    |       |
| 2  | 1       | -4      | 12    | 4     |
| 3  | -1      | 5       | 1     | 1     |
| 4  | 13      | -64     | 0     | 12    |
```

---

```markdown
## Study Notes

---

### Key Message

- **Thanks for your time & attention**

---

### Guiding Principle

- **Do Good. Do Better.**

---

### Academic Year

- **2025-2026**

---
```
