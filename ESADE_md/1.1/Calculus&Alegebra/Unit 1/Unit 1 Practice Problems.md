# Unit 1 Practice Problems

# Calculus and Algebra

## UNIT 1. DISCRETE MATHEMATICS

### Practice Problems with Solutions

#### Topic: Modular Arithmetic

**Problem 1: Factorization**

Find the factorization of the following integers. If the integer is prime, justify your determination:

- **a) 2,222**
- **b) 683**
- **c) 681**
- **d) 3,500**
- **e) (*) 1,234,567,890**
- **f) 2,400**
- **g) 767**
- **h) 877**
- **i) 24,888**
- **j) (*) 111,222,333,444**
- **k) 2,400**

**Problem 2: Divisibility Property**

Prove the first property of divisibility: If \( a \mid b \) and \( b \mid c \), then \( a \mid c \).

**Problem 3: Greatest Common Divisor (gcd)**

Calculate the gcd for the following pairs:

- **a) \(\gcd(484, 451)\)**
- **b) \(\gcd(1137, -419)\)**
- **c) \(\gcd(8!, 83)\)**
- **d) \(\gcd(a!, (a + 1)!)\) for any positive integer \( a \).**
- **e) (*) \(\gcd(246844, 864222)\)**
- **f) \(\gcd(p^2, p!)\), for any prime number \( p \).**
- **g) (*) \(\gcd(123,123,123, 456,456,456)\)**
- **h) \(\gcd(29, -105)\)**
- **i) \(\gcd(616, 427)\)**
- **j) \(\gcd(2100, 1002)\)**

---

Note: Problems marked with a star (*) should be solved using mathematical software, but others should be solved by hand for practice in understanding the mathematical concepts.

---

```markdown
## Core Concepts and Explanations

### Coprime Integers
- **Definition**: Two integers are said to be coprime if their greatest common divisor (GCD) is 1.
  
### Prime Numbers
- **Definition**: A prime number is a natural number greater than 1 that cannot be formed by multiplying two smaller natural numbers.

## True or False Statements

1. **Any two consecutive integers are coprime.**  
   - **True**: Consecutive integers (n, n+1) have no common divisors other than 1.

2. **Any prime number is coprime with any positive number smaller than it.**  
   - **True**: As a prime has no divisors other than 1 and itself, it cannot share divisors with smaller numbers.

3. **All prime numbers except for the smallest one are odd.**  
   - **True**: The smallest prime number is 2, which is the only even prime.

4. **For any two distinct numbers that are relatively prime, at least one of them must be prime.**  
   - **False**: Relatively prime numbers just need to have a GCD of 1, they do not need to be primes themselves.

5. **If two distinct numbers are prime, then they are also relatively prime.**  
   - **True**: Since their only divisor is 1.

6. **If \( a \) is coprime with \( c \), and \( b \) is coprime with \( c \), then \( ab \) is coprime with \( c \).**  
   - **True**: The product of coprime numbers also remains coprime with another number.

7. **The square of a prime number is also prime.**  
   - **False**: The square of any prime number greater than 1 has divisors other than 1 and itself.

8. **If \( ac | bc \), then \( a | b \) for any integers \( a, b \) and \( c ≠ 0 \).**  
   - **False**: \( c \) could be a common factor in both \( ac \) and \( bc \) which could affect divisibility.

## Solving Congruences

### Examples

1. **Solve \( 2x \equiv 1 \ (\text{mod}\ 10) \)**
   - Not possible because no integer \( x \) satisfies the equation under modulo 10.

2. **Solve \( |4x - 10| \equiv 2 \ (\text{mod}\ 6) \)**
   - Not possible, as hinted, because the absolute value restriction is not well defined modulo 6.

3. **Solve \( 5x + 1 \equiv 0 \ (\text{mod}\ 8) \)**
   - Find \( x \) such that \( 5x \equiv -1 \equiv 7 \ (\text{mod}\ 8) \).

4. **Solve \( 6x \equiv 3 \ (\text{mod}\ 12) \)**
   - Solve for \( x = 0.5 \), but since \( x \) must be an integer, check divisibility and simplify equation.

## Solving Linear Integer Equations

### Examples

1. **Solve \( 15x - 24y = 9 \)**
   - Determine integer solutions by finding appropriate \( x, y \) based on linearity.

2. **Solve \( 11x + 15y = 31 \)**
   - Check divisibility and common factors.

3. **Solve \( 21x + 15y = 12 \)**
   - Determine solvability by identifying integer solutions given the linear equation.

```

---

```markdown
# Calculus and Algebra Study Notes

## Key Concepts and Definitions

### Modulo Operations
- **Third Property:** If \( a \equiv b \pmod{m} \) and \( b \equiv c \pmod{m} \), then \( a \equiv c \pmod{m} \).
- **Last Property:** If \( a \equiv A \pmod{m} \) and \( b \equiv B \pmod{m} \), then \( ab \equiv AB \pmod{m} \).

## Problem Solving Examples

### Withdrawal of Cash from an ATM

1. **Combination with €50 and €20 Notes**
   - **Objective:** Determine all possible combinations for a withdrawal of 770€ using 50€ and 20€ notes.

2. **Combination with €50 and €10 Notes**
   - **Objective:** Determine all possible ways for a withdrawal of 360€ ensuring more 10€ notes than 50€ notes.

### Trucking Company Delivery

- **Scenario:** Move 844 refrigerators using two truck types.
  - Type A trucks carry 28 refrigerators.
  - Type B trucks carry 34 refrigerators.
  - **Objective:** Find possible full-load combinations to transport all refrigerators.

### Oil Company Delivery Contract

- **Scenario:** Deliver 100,000 liters of gasoline.
  - Tanker capacity: 2,400 liters.
  - Trailer capacity: 2,200 liters, each attached to a full tanker.
  - **Objective:** Determine the least number of tankers needed to meet the contractual requirement with all units fully loaded.
```

---

```markdown
# Cryptography

## Caesar Cipher

1. **Exercises:**

   a) Decrypt `GI DW` with a downward shift by 9.

   b) Decrypt `SXCOVVSQOXMO` with an upward shift by 10.

   c) Encrypt `SECRET` with a downward shift by 5.

   d) Decrypt `EM` with an upward shift by 4.

   e) Decrypt `ZWTVUKWYEHGU` with a downward shift by 7.

   f) Encrypt `CEO` with an upward shift by 15.

## Elementary Private Key Encryption Algorithm

1. **Exercises:**

   a) Given the encryption key `LXGNFD`, find the decryption key.

   b) Encrypt `ACCOUNT` using the encryption key `YMTKSUW`.

   c) Decrypt `QGHSEBON` using the encryption key `NSUZNALU`.

   d) Given the encryption key `FPLQ`, find the decryption key.

   e) Encrypt `CLASSIFIED` using the encryption key `JXENYAPCMD`.

   f) Decrypt `CLUNQFSURX` using the encryption key `JXENYAPCMD`.

## Cipher Function Evaluation

1. **Determine and justify the suitability of functions as cryptographic ciphers:**

   a) Replace each letter with its square value modulo 27.  
      - Example: `DF` becomes `PI` (integer 406 to 1609).

   b) Apply an elementary private key encryption with key `BD`, followed by a Caesar cipher with an upward shift of 4.  
      - Example: `DF` becomes `JN` (integer 406 to 1014).

   c) Replace each letter with the negative of its value modulo 27.  
      - Example: `HQ` becomes `SJ` (integer 817 to 1910).

   d) Replace each letter with its nearest vowel moving upwards in the alphabet.  
      - Example: `HQ` becomes `IU` (integer 817 to 921).

## RSA Scheme Key Generation

1. **Find the public and private keys:**

   a) Given \( p = 11 \), \( q = 5 \), \( e = 3 \).

   b) Recommended Exercise: Given \( p = 593 \), \( q = 1993 \), \( e = 770027 \).
```

---

```markdown
# Study Notes: Calculus and Algebra (RSA Cryptography)

## Core Concepts and Explanations

- **RSA Cryptography**: A widely used method for secure data transmission. It relies on the computational difficulty of factoring large integers. It uses a pair of keys: a public key for encryption and a private key for decryption.

## Definitions

- **Public Key** \((e, n)\): Used to encrypt messages. The components \(e\) and \(n\) are typically known to everyone.
  
- **Private Key** \((d, n)\): Used to decrypt messages. The component \(d\) must be kept secret.

## Key Arguments or Reasoning

1. **Preference for Public Key Cryptography**: Public key cryptography is often preferable in networks like the Internet because it allows secure communication without the need for both parties to exchange a secret beforehand. Additionally, public keys can be openly shared without compromising security.

2. **Security of RSA**: RSA is considered secure because it relies on the practical difficulty of factoring the product of two large prime numbers, a problem not efficiently solvable by classical computers. However, the advent of quantum computing could potentially break this security.

## Examples and Exercises

### Encrypt the plaintext using RSA public keys

1. **Encrypting with Public Key**:
   - \( \text{AI} \) with \((3, 5251)\)
   - \( \text{EU} \) with \((3, 9727)\)
   - \( \text{BANK} \) with \((23 007, 130 161 049)\)

### Generating RSA Keys

4. **Find public and private keys**:
   - For \( p = 3 \), \( q = 17 \), \( e = 29 \)
   - For \( p = 2333 \), \( q = 1193 \), \( e = 1 222 333 \)

### Decrypting ciphertext using RSA private keys

5. **Decrypt ciphertexts**:
   - \( C = 379 \) with \((263, 481)\)
   - \( C = 978 688 \) with \((1 103 975, 2 021 027)\)
   - \( C = 32 \) with \((77, 119)\)
   - \( C = 7320 \) with \((26 735, 31 243)\)

6. **Decrypt specific ciphertexts**:
   - For \( p = 11 \), \( q = 47 \), \( e = 307 \), decrypt \( C = 239 \)
   - For \( p = 19 \), \( q = 5 \), \( e = 31 \), decrypt \( C = 20 \)

### Communication and Decryption

7. **Decrypt message sent between Alice and Bob**:
   - Alice's keys: \((e_A, n_A) = (25 577, 317 117)\), \((d_A, n_A) = (150 233, 317 117)\)
   - Bob's keys: \((e_B, n_B) = (131, 312 079)\), \((d_B, n_B) = (64 091, 312 079)\)
   - Message \( C = 271 485 \) sent by Bob using Alice’s public key. Find the plaintext.
   - Message \( C = 76 989 \) sent by Alice using Bob’s public key. Find the plaintext.
```

---

```markdown
# Modular Arithmetic

## Problem Answers

### 1.

- **a)** 
  - Prime factorization of `2222`:
    \[
    2 \cdot 11 \cdot 101
    \]

- **b)** 
  - `683` is a prime number. It's not a multiple of any prime lower than \(\sqrt{683} \approx 26.1\).

- **c)** 
  - Prime factorization of `831`:
    \[
    3 \cdot 277
    \]

- **d)** 
  - Prime factorization of `3528`:
    \[
    2^2 \cdot 3^3 \cdot 7
    \]

- **e)** 
  - Using Wolfram: 
    \[
    2 \times 3^2 \times 5 \times 3607 \times 3803 \quad (6 \text{ prime factors, 5 distinct})
    \]

- **f)** 
  - Prime factorization of `2400`:
    \[
    2^5 \cdot 3 \cdot 5^2
    \]

- **g)** 
  - Prime factorization of `767`:
    \[
    13 \cdot 59
    \]

- **h)** 
  - `877` is a prime number. Not a multiple of any prime lower than \(\sqrt{877} \approx 29.6\).

- **i)** 
  - Prime factorization of `3917`:
    \[
    2^3 \cdot 3 \cdot 17 \cdot 61
    \]

- **j)** 
  - Using Wolfram:
    \[
    2^2 \times 3 \times 23 \times 37 \times 10891337 \quad (6 \text{ prime factors, 5 distinct})
    \]

- **k)** 
  - Prime factorization of `2400` (repeated for emphasis):
    \[
    2^5 \cdot 3 \cdot 5^2
    \]

### 2. Key Concept

- If \(a \mid b\) and \(b \mid c\), then:
  \[
  \exists k, l \in \mathbb{Z}: b = ka \quad \text{and} \quad c = lb = kla = (kl)a \Rightarrow a \mid c, \, \text{since} \, kl \in \mathbb{Z}.
  \]

### 3. Example Calculations

- **a) Calculating GCD**

  - **Method 1** (By factorizing):
    - \(484 = 2^2 \cdot 11^2\)
    - \(451 = 11 \cdot 41\)
    - GCD: \(11\)

  - **Method 2** (By the Euclidean Algorithm):
    - \(r_0 = 484\) and \(r_1 = 451\)
    - \(r_2 = 33\), since \(484 = 1 \cdot 451 + 33\)
    - \(r_3 = 22\), since \(451 = 13 \cdot 33 + 22\)
    - \(r_4 = 11\), since \(33 = 1 \cdot 22 + 11\)
    - \(r_5 = 0\), since \(22 = 2 \cdot 11 + 0\)
    - Therefore:
      \[
      \text{gcd}(484, 451) = 11
      \]
```

---

## Calculus and Algebra Study Notes

### Greatest Common Divisor (GCD)

#### Core Concepts and Methods

1. **Method 1: Factorization**
   - Example: \(1137 = 3 \times 379\) and \(-419 = (-1) \times 419\)
   - Since there is no common factor other than 1, the GCD is \(1\).

2. **Method 2: Euclidean Algorithm**
   - Process to find GCD by a sequence of divisions:
     1. \( r_0 = 1137 \) and \( r_1 = 419 \)
     2. \( r_2 = 299 \), since \( 1137 = 2 \times 419 + 299 \)
     3. \( r_3 = 120 \), since \( 419 = 1 \times 299 + 120 \)
     4. \( r_4 = 59 \), since \( 299 = 2 \times 120 + 59 \)
     5. \( r_5 = 2 \), since \( 120 = 2 \times 59 + 2 \)
     6. \( r_6 = 1 \), since \( 59 = 29 \times 2 + 1 \)
     7. \( r_7 = 0 \), since \( 2 = 2 \times 1 + 0 \)
   - Conclusion: \( \text{gcd}(1137, 419) = 1 \).

#### Examples and Formulas

1. **Factorial and GCD**
   - Example: \(8! = 1 \times 2 \times 3 \times 2^2 \times 5 \times (2 \times 3) \times 7 \times 2^3 = 2^7 \times 3^2 \times 5 \times 7\)
   - \( 83 = (2^3)^3 = 2^9 \).
   - Therefore, \( \text{gcd}(8!, 83) = 2^7 \).

2. **Properties of Factorials**
   - It is known that \( a! | (a + 1)! \).
   - Hence, \( \text{gcd}(a!, (a + 1)!) = a! \).

3. **Special Cases**
   - For \( \text{gcd}(p^2, p!) = p \), the factorization of \( p! \) includes \( p^1 \).

#### Additional Examples and Insights

1. **Factorization Method for Prime Numbers**
   - If one number is prime and the other is not a multiple of it, the GCD is \(1\).
   - Example: \( \text{gcd}(29, -105) = 1 \).

2. **Euclidean Algorithm Applied**
   - \( r_0 = 105 \), \( r_1 = 29 \)
   - Step-by-step:
     1. \( r_2 = 18 \), since \( 105 = 3 \times 29 + 18 \)
     2. \( r_3 = 11 \), since \( 29 = 1 \times 18 + 11 \)
     3. \( r_4 = 7 \), since \( 18 = 1 \times 11 + 7 \)
     4. \( r_5 = 4 \), since \( 11 = 1 \times 7 + 4 \)
     5. \( r_6 = 3 \), since \( 7 = 1 \times 4 + 3 \)
     6. \( r_7 = 1 \), since \( 4 = 1 \times 3 + 1 \)
     7. \( r_8 = 0 \), since \( 3 = 3 \times 1 + 0 \)
   - Conclusion: \( \text{gcd}(105, 29) = 1 \).

---

```markdown
## Calculus and Algebra

### Greatest Common Divisor (GCD)

#### Methods to Find GCD:
1. **By Factorization:**
   - **Example:** 
     - 616 = \(2^3 \cdot 7 \cdot 11\)
     - 427 = \(7 \cdot 61\)
     - GCD is 7

2. **By Euclidean Algorithm:**
   - Sequence of remainders for 616 and 427:
     - \(r_0 = 616\), \(r_1 = 427\)
     - \(r_2 = 189\) (since 616 = \(1 \cdot 427 + 189\))
     - \(r_3 = 49\) (since 427 = \(2 \cdot 189 + 49\))
     - \(r_4 = 42\) (since 189 = \(3 \cdot 49 + 42\))
     - \(r_5 = 7\) (since 49 = \(1 \cdot 42 + 7\))
     - \(r_6 = 0\) (since 42 = \(6 \cdot 7 + 0\))
   - Therefore, \(\text{gcd}(616, 427) = 7\).

- **Example:** 
  - \(1002 = (10^2)^2 = 100^4 = (2 \cdot 5)^4 = 2^4 \cdot 5^4\)
  - \(\text{gcd}(2100, 1002) = \text{gcd}(2100, 2^4 \cdot 5^4) = 2^4 = 16\).

### True/False Statements

1. **gcd(\(a\), \(a + 1\)) = 1:**  
   - True: If \(a\) is any integer, \(a + 1\) cannot be a multiple of any divisor of \(a\) greater than 1 (remainder will always be 1).

2. **gcd(\(p\), \(q\)) = 1 (for any prime \(p\) and \(q < p\)):**  
   - True: Divisors of \(p\) are only 1 and \(p\), so \((p, q) = 1\).

3. **Every prime greater than 2 is odd:**  
   - True: Smallest prime is 2; any even number greater than 2 is non-prime.

4. **Coprime means at least one number must be prime:**  
   - False: Example - 9 and 10 are coprime but neither is prime.

5. **Distinct primes have GCD of 1:**  
   - True: The prime factorizations \(p\) and \(q\) means no common divisors except 1.

6. **Multiplying coprime numbers:**  
   - True: If \(a\) coprime with \(c\), \(ab\) has same divisors with \(c\) as \(b\) does.

7. **\(p^2\) remains prime:**  
   - False: \(p^2\) is a multiple of \(p\) and hence not prime.

8. **Result of multiplication divisible by constant implies original divisibility:**  
   - True: If \(ac | bc\), then \(a | b\).

### Problem Solving

1. **No solutions for even numbers yielding remainder 1 when divided by 10:**
   - Reasoning: Remainder for even numbers when divided by 10 will always be even.

2. **|4x - 10| not well-defined modulo 6:**
   - Reasoning: Leads to non-consistent outcomes based on congruence class chosen.
```

---

```markdown
## Calculus and Algebra

### Core Concepts and Explanations

- **Congruence Modulo Operation**: In modular arithmetic, numbers are considered the same within a certain modulus, which simplifies computation by restricting the values within a range.

### Examples and Solutions

1. |4 ∗ 6 − 10| = |14| = 14, which is congruent to 2 modulo 6.
2. **Equation**: 5𝑥 + 1 ≡ 0 (mod 8) implies 5𝑥 ≡ 7 (mod 8).

    - **Modulo 8**:
      
      - 𝑥 ≡ 0 1 2 3 4 5 6 7
      - 5𝑥 ≡ 0 5 2 7 4 1 6 3

    - **Solution**: 𝑥 ≡ 3 (mod 8)

3. **Equation**: No solutions because any multiple of 6, upon division by 12, can only yield a remainder of zero or 6.

4. **Equation**: 4𝑥 − 3 ≡ 27 (mod 7) results in 4𝑥 ≡ 2 (mod 7).

    - **Modulo 7**:
      
      - 𝑥 ≡ 0 1 2 3 4 5 6
      - 4𝑥 ≡ 0 4 1 5 2 6 3

    - **Solution**: 𝑥 ≡ 4 (mod 7)

5. **Equation**: |5 − 𝑥³| is not well defined similar to the b) example. Values are not congruent.

6. **Equation**: −3𝑥² ≡ 2𝑥 (mod 6) implies −3𝑥² − 2𝑥 ≡ 0 (mod 6)

    - **Modulo 6**:
      
      - 𝑥 ≡ 0 1 2 3 4 5
      - −3𝑥² − 2𝑥 ≡ 0 1 2 3 4 5

    - **Solution**: 𝑥 ≡ 0 (mod 6)

7. **Equation**: Solutions are 𝑥 ≡ 6, 50, 54, 68, 112, 116 (mod 124).

8. **Equation**: Modulo 5 for equation 4𝑥³ + 2𝑥 + 1 ≡ 0.

    - 𝑥 ≡ 0 1 2 3 4
    - 4𝑥³ + 2𝑥 + 1 ≡ 1 2 2 0 0

    - **Solutions**: 𝑥 ≡ 3, 4 (mod 5)

9. **Equation**: Solutions are 𝑥 ≡ 3, 23, 29, 49, 55 (mod 104).

### Key Concepts

- **Greatest Common Divisor (gcd)**: Essential in solving equations involving congruences. Example: gcd(15, −24) = 3 which divides 9.

- **Extended Euclidean Algorithm**: Useful for finding solutions to linear Diophantine equations.
    - For 𝑎 = 24 and 𝑏 = 15:
  
      | 𝑖 | 𝑎𝑖 | 𝑏𝑖 | 𝑟𝑖 | 𝑞𝑖 |
      |---|-----|-----|-----|-----|
      | 1 |  1  |  0  | 24  |     |
      | 2 |  0  |  1  | 15  |     |
      | 3 |  1  | -1  |  9  |  1  |
      | 4 | -1  |  2  |  6  |  1  |
      | 5 |  2  | -3  |  3  |  1  |
      | 6 | -5  |  8  |  0  |  2  |
```

---

```markdown
## Core Concepts and Solutions

### Solution of Linear Diophantine Equations

**Equation**: Consider the equation \(15x - 24y = 9\).
- **GCD**: \( \gcd(24, 15) = 3 \)
- **Independent Term**: \(9 = 3 \cdot 3 = 3 \cdot \gcd(24,15)\)
- **Particular Solution**: \( x = 3 \cdot (-3) = -9 \), \( y = 3 \cdot (-2) = -6 \)
- **General Solution**: 
  \[
  x = -9 - 8n, \quad y = -6 - 5n, \quad \forall n \in \mathbb{Z}
  \]

### Further Examples and Computations

#### Example b
- **General Solution**:
  \[
  x = -28 - 5611n, \quad y = 16 + 3117n, \quad \forall n \in \mathbb{Z}
  \]

#### Example c
- **Numbers**: 15 and 11
- **GCD**: \(\gcd(15, 11) = 1\) (11 is prime and 15 = 3 · 5)
- **Extended Euclidean Algorithm Steps**:

  \[
  \begin{align*}
  a_1 & = 1, \, b_1 = 0, \, r_1 = 15 \\
  a_2 & = 0, \, b_2 = 1, \, r_2 = 11 \\
  a_3 & = 1, \, b_3 = -1, \, r_3 = 4, \, q_3 = 1 \\
  a_4 & = -2, \, b_4 = 3, \, r_4 = 3, \, q_4 = 2 \\
  a_5 & = 3, \, b_5 = -4, \, r_5 = 1, \, q_5 = 1 \\
  a_6 & = -11, \, b_6 = 15, \, r_6 = 0, \, q_6 = 3 \\
  \end{align*}
  \]

- **Solution**: \(11x + 15y = 1 \Rightarrow x = -4, \, y = 3\)
- **General Solution**:
  \[
  x = -124 + 15n, \quad y = 93 - 11n, \quad \forall n \in \mathbb{Z}
  \]

#### Example d
- **Numbers**: 21 and 15
- **GCD**: \(\gcd(21, 15) = 3\)
- **Extended Euclidean Algorithm Steps**:

  \[
  \begin{align*}
  a_1 & = 0, \, b_1 = 21 \\
  a_2 & = 1, \, b_2 = 15 \\
  a_3 & = -1, \, b_3 = 6, \, q_3 = 1 \\
  a_4 & = 2, \, b_4 = 3, \, q_4 = 2 \\
  a_5 & = -5, \, b_5 = 7, \, r_5 = 0, \, q_5 = 2 \\
  \end{align*}
  \]

- **Solution**: \(21x + 15y = 12 \Rightarrow x = -8, \, y = 12\)
- **General Solution**:
  \[
  x = -8 + 5n, \quad y = 12 - 7n, \quad \forall n \in \mathbb{Z}
  \]

#### Example e
- **Numbers**: 24 and 28
- **GCD**: \(\gcd(24, 28) = 4\)
- The equation \(24x - 28y = 845\) has no solutions since 845 is not divisible by 4.

#### Example f
- **Numbers**: 169 and -65
- **GCD**: \(\gcd(169, -65) = 13\)
- **Solution Check**: 91 = 7 · 13 which divides the equation
- **Extended Euclidean Algorithm Steps**:

  \[
  \begin{align*}
  a_1 & = 0, \, b_1 = 169 \\
  a_2 & = 1, \, b_2 = 65, \, q_2 = 2 \\
  a_3 & = -1, \, b_3 = 3, \, r_3 = 26, \, q_3 = 1 \\
  a_4 & = 2, \, b_4 = -5, \, r_4 = 13, \, q_4 = 1 \\
  a_5 & = -5, \, b_5 = 13, \, r_5 = 0, \, q_5 = 2 \\
  \end{align*}
  \]

- **Solution**: \(169x - 65y = 7 \cdot \gcd(169, 65) \Rightarrow x = 14, \, y = 35\)
- **General Solution**:
  \[
  x = 14 - 5n, \quad y = 35 - 13n, \quad \forall n \in \mathbb{Z}
  \]
```

---

```markdown
# Calculus and Algebra

## Core Concepts and Explanations

### Euclidean Algorithm

The Euclidean Algorithm is a method for computing the greatest common divisor (gcd) of two integers.

**Example**: `gcd(16, 44) = 4` because \(16 = 2^4\) and \(44 = 2^2 \cdot 11\). 

If \(4\) divides \(20\), the equation \(16x + 44y = 20\) has solutions because:
\[ 20 = 5 \cdot 4 \]

#### Extended Euclidean Algorithm

The Extended Euclidean Algorithm not only computes the gcd of \(a\) and \(b\) but also finds integers \(x\) and \(y\) such that:

\[ ax + by = \gcd(a, b) \]

For the example above, using the Euclidean Table:

| \(a_i\) | \(b_i\) | \(r_i\) | \(q_i\) |
| ------- | ------- | ------ | ------- |
| 1       | 0       | 16     |         |
| 0       | 1       | 44     |         |
| 1       | 0       | 16     | 0       |
| -2      | 1       | 12     | 2       |
| 3       | -1      | 4      | 1       |
| -11     | 4       | 0      | 3       |

Hence a solution of \(16x + 44y = 4\) is \(x = 3\) and \(y = -1\). Therefore, a solution of \(16x + 44y = 20\) is:

\[ x = 15 \quad \text{and} \quad y = -5 \]

The general solution is:

\[ x = 15 - 11n \quad \text{and} \quad y = -5 + 4n \quad \text{for all} \ n \in \mathbb{Z} \]

### Modulo and Equivalence

1. **Modulo Equivalence**: \(a \equiv b \pmod{m} \iff \exists k \in \mathbb{Z}: a - b = km\). If \(b \equiv c \pmod{m}\), then:

   \[ a \equiv c \pmod{m} \]

2. **Product Property in Modulo**: If \(a \equiv A \pmod{m}\) and \(b \equiv B \pmod{m}\), then:

   \[ ab \equiv Ab \pmod{m} \]

### Problem Examples

#### Linear Diophantine Equations

- **ATM Problem**: If an ATM outputs \(x\) 50€ banknotes and \(y\) 20€ banknotes, then:

  \[ 50x + 20y = 770 \]

  Simplify to:
  
  \[ 5x + 2y = 77 \]

  The equation has solutions since \(\gcd(5, 2) = 1\). By inspection, one solution is \(x = 15\) and \(y = 1\). The general solution is:

  \[ x = 15 + 2n \quad \text{and} \quad y = 1 - 5n \quad \text{for all} \ n \in \mathbb{Z} \]

Note that in the context of the problem, \(n\) must satisfy certain conditions (e.g., \(n \leq 0\) to ensure a non-negative number of banknotes).
```

---

```markdown
## Core Concepts and Explanations

### Diophantine Equations
A Diophantine equation is an equation that requires integer solutions. The general form of a linear Diophantine equation is:

\[ ax + by = c \]

where \( a \), \( b \), and \( c \) are integers, and \( x \) and \( y \) are unknown integers.

### Euclidean Algorithm
The Euclidean Algorithm is used to find the greatest common divisor (gcd) of two integers. This can help determine if a Diophantine equation has solutions.

### Extended Euclidean Algorithm
The Extended Euclidean Algorithm is an extension of the Euclidean Algorithm. Besides finding the gcd, it also finds integer coefficients that express gcd as a linear combination of the given numbers.

### General Solution to Diophantine Equations
A general solution to the equation \( ax + by = c \) can be expressed as:

\[ x = x_0 + bt \]
\[ y = y_0 - at \]

where \( t \) is an integer, and \( (x_0, y_0) \) is a particular solution of the equation.

## Examples and Solutions

### Problem 1
Find \( x \) and \( y \) such that:

\[ 5x + y = 36 \]

**Solution:**

1. \( \gcd(5, 1) = 1 \), so the equation has solutions.
2. A particular solution is \( x = 7, y = 1 \).
3. General solutions: 
   \[ x = 7 + n \]
   \[ y = 1 - 5n \]
4. Constraints: \( n \leq 0 \) and \( n > -8 \).
5. Possible solutions: \( (x, y) = (0, 36), (1, 31), (2, 26), (3, 21), (4, 16), (5, 11) \).

### Problem 2
Find positive integer solutions for \( 28x + 34y = 844 \).

**Solution:**

1. \( \gcd(28, 34) = 2 \), and \( 2 \mid 844 \), so solutions exist.
2. Using the Extended Euclidean Algorithm, find a particular solution: \( x = -6, y = 5 \).
3. A solution to \( 28x + 34y = 844 \) is \( x = -2532, y = 2110 \).
4. General solution:
   \[ x = -2532 + 17n \]
   \[ y = 2110 - 14n \]
5. Constraints: \( n \geq 149 \) and \( n \leq 150 \).
6. Possible solutions: \( (x, y) = (1, 24), (18, 10) \).

### Problem 3
Solve \( 12x + 11y = 500 \) for positive integers such that \( x \geq y \).

**Solution:**

1. \( \gcd(12, 11) = 1 \), so the equation has solutions.
2. A particular solution: \( x = 1, y = -1 \).
3. Solution to \( 12x + 11y = 500 \) is \( x = 500, y = -500 \).
4. General solution:
   \[ x = 500 + 11t \]
   \[ y = -500 - 12t \]
5. Constraints: \( t \leq -42 \) and \( t \geq -45 \).
6. Possible solutions: \( (x, y) = (5, 40), (16, 28), (27, 16), (38, 4) \).
7. Final solutions: 27 tankers with 16 trailers, and 38 tankers with 4 trailers.
```

---

```markdown
# Cryptography

## Core Concepts and Explanations

### Serving as a Cipher

- A cryptographic cipher requires a function to have an inverse so that the original message can be reliably decoded from the ciphertext.

## Examples and Key Arguments

1. **Example Where Cipher Cannot Serve:**
    - Consider decoding using the following congruences:
      - Solve \( x^2 \equiv 16 \pmod{27} \)
      - Solve \( y^2 \equiv 9 \pmod{27} \)
    - Using computational tools (e.g., Wolfram Alpha), we find:
      - \( x \equiv 4, 23 \pmod{27} \)
      - \( y \equiv 3, 6, 12, 15, 21, 24 \pmod{27} \)
    - **Reasoning:** The lack of a unique inverse for each \(x\) and \(y\) value means this function cannot serve as a reliable cryptographic cipher.

2. **Example Where Cipher Can Serve:**
    - **Reasoning:** The cipher is the composition of two known ciphers, each having an inverse. This ensures that an inverse function exists, allowing the original message to be reliably decoded from the ciphertext.

3. **Unique Inverse Example:**
    - Consider the congruence: \(-x \equiv c \pmod{27}\)
    - **Reasoning:** For any given \( c \), there is a unique solution for \( x \). This ensures that any ciphertext can be inverted, allowing it to serve reliably as a cipher.

4. **Example of Cipher That Cannot Serve:**
    - Decoding example:
      - IU can decode to multiple potential messages: HT, HS, GT, GQ, HQ, etc.
    - **Reasoning:** This ambiguity in possible decoded messages demonstrates that this function doesn't have a unique inverse, rendering it unsuitable as a cryptographic cipher.
```

---

```markdown
# Calculus and Algebra

## Core Concepts

### RSA Algorithm
RSA is a public key cryptographic algorithm that ensures secure communication. The security of RSA relies on the difficulty of factorizing a large number, which is a part of the public key.

- **Public Key:** Consists of two numbers, typically denoted as (e, n).
- **Private Key:** Kept secret, used for decrypting messages.
- An eavesdropper would have to factorize a number with typically over 600 digits, making it impractical.

## Definitions and Formulas

### Extended Euclidean Algorithm
Used to solve equations of the form:
\[ 3d \equiv 1 \ (\text{mod}\ (11 - 1)(5 - 1)) \]
This can be expressed as:
\[ 3d - 40y = 1 \]

### Example Solutions

#### Example 1
1. Calculate \( n = pq = 55 \)
   - Public key: (3, 55)
2. Solve using Extended Euclidean Algorithm:
   \[
   \begin{array}{cccc}
   y_i & d_i & r_i & q_i \\
   \hline
   1 & 0 & 40 & \\
   0 & 1 & 3 & \\
   1 & -13 & 1 & 13 \\
   -3 & 40 & 0 & 3 \\
   \end{array}
   \]
   - Private key: \( d \equiv -13 \ (\text{mod}\ 40) \equiv 27 \ (\text{mod}\ 40) \)

#### Example 2
1. Calculate \( n = pq = 1,181,849 \)
   - Public key: (770,027, 1,181,849)
2. Solve \( 770,027d \equiv 1 \ (\text{mod}\ (593 - 1)(1993 - 1)) \)
   - \( d \equiv 1,108,163 \ (\text{mod}\ 1,179,264) \)
   - Private key: (1,108,163, 1,181,849)

### Ciphertext Examples

1. \( 1093 = 1,295,029 \equiv 3283 \ (\text{mod}\ 5251) \)
   - Ciphertext \( C = 3283 \)
2. \( 5213 = 141,420,761 \equiv 9635 \ (\text{mod}\ 9727) \)
   - Ciphertext \( C = 9635 \)
3. Given \( C = 71,049,614 \)

## Key Arguments and Reasoning

### Private vs. Public Key Cryptography
1. **Private Key Cryptography:** Requires secret key exchange between sender and receiver for each communication pair. As the network grows, the number of such exchanges can become unmanageable.
   
2. **Public Key Cryptography:** Eliminates the need for repeated key exchanges. The receiver announces a public key, allowing any sender to encrypt messages. This is more practical and scalable for larger networks.
```

---

```markdown
# Calculus and Algebra Notes

## Key Concepts

### Public and Private Keys
- **Definition**: In asymmetric encryption, a public key is used to encrypt the message, while a private key is used to decrypt it.
- **Formula**: To find the private key `d`, solve \( ed \equiv 1 \ (\text{mod} \ (p-1)(q-1)) \).

### Extended Euclidean Algorithm
- **Purpose**: Used to solve linear Diophantine equations of the form \( ax + by = gcd(a, b) \).

## Examples and Problems

### Problem 19
- **Given**: \( n = pq = 51 \)
- **Public Key**: (29, 51)

#### Solving for Private Key
1. **Equation**: \( 29d \equiv 1 \ (\text{mod} \ 32) \)
2. **Extended Euclidean Algorithm**:
   - Use steps to find \( d \) such that \( 29d - 32y = 1 \).
   - Result: \( d \equiv 21 \ (\text{mod} \ 32) \)
3. **Private Key**: (21, 51)

### Part b
- **Given**: \( n = pq = 2,783,269 \)
- **Public Key**: (1,222,333, 2,783,269)

#### Solving for Private Key
- **Equation**: \( 1,222,333d \equiv 1 \ (\text{mod} \ 2,779,744) \)
- **Result**: \( d \equiv 107,157 \ (\text{mod} \ 2,779,744) \)
- **Private Key**: (107,157, 2,783,269)

### Problem 20
- **Encryption**: Convert plaintext to ciphertext using modulo arithmetic:
  - **Example a**: \( 131^{23} \equiv 1,440,001 \ (\text{mod} \ 1,660,753) \)
  - **Ciphertext**: 1,440,001
  - **Example b**: \( 51^{93} \equiv 633,716 \ (\text{mod} \ 886,399) \)
  - **Ciphertext**: 633,716

### Problem 21
- **Decryption**: Determine plaintext from cipher:
  - **Example a**: Plaintext is G
  - **Example b**: Plaintext is OK
  - **Example c**: Plaintext is B
  - **Example d**: Plaintext is HQ

### Problem 22
#### Solving for Private Key
- **Given**: \( n = pq = 517 \)
- **Equation**: \( 307d \equiv 1 \ (\text{mod} \ 460) \)
- **Extended Euclidean Algorithm**:
  - Solves \( 307d - 460y = 1 \)
  - Result: \( d \equiv 3 \ (\text{mod} \ 460) \)
- **Private Key**: (3, 517)
- **Decryption**: Plaintext message is Q
  - Calculation: \( C^d = 239^3 \equiv 17 \ (\text{mod} \ 517) \)
```

---

```markdown
# Calculus and Algebra

## Key Concepts and Examples

### Cryptographic Applications using Modular Arithmetic

1. **Problem Example with RSA Cryptography:**
   - We have \( n = pq = 95 \) and need to determine \( d \) by solving:

   \[
   31d \equiv 1 \pmod{(19 - 1)(5 - 1)}
   \]

   \[
   31d \equiv 1 \pmod{72}
   \]

   - Which is equivalent to finding integers \( d \) and \( y \) such that:

   \[
   31d - 72y = 1
   \]

   - **Solution using the Extended Euclidean Algorithm:**

   \[
   \begin{array}{cccc}
   y_i & d_i & r_i & q_i \\
   \hline
   1 & 0 & 72 & - \\
   0 & 1 & 31 & - \\
   1 & -2 & 10 & 2 \\
   -3 & 7 & 1 & 3 \\
   31 & -72 & 0 & 10 \\
   \end{array}
   \]

   - From the table, we find \( d \equiv 7 \pmod{72} \).

   - **Result:** The private key is \((7, 95)\).

   - **Plaintext Message:** 
     - \( C^d = 207 = 1,280,000,000 \equiv 20 \pmod{95} \)
     - Therefore, the plaintext message is T.

2. **Examples with Blinded Messages:**
   - **Message Evidence:**
     - The message is **OMG** because:

     \[
     C^{d_A} = 271485150233 \equiv 151307 \pmod{317117}
     \]

   - **Another Example:**
     - The message is **LOL** because:

     \[
     C^{d_B} = 7698964091 \equiv 121512 \pmod{312079}
     \]
```
