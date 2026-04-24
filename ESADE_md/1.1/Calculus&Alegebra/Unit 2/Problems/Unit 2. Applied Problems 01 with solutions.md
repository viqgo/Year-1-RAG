# Unit 2. Applied Problems 01 with solutions

```markdown
# Calculus and Algebra

## UNIT 2. FOUNDATIONS OF MATHEMATICAL THINKING

### APPLIED PROBLEMS 01 WITH SOLUTIONS

### TOPOLOGY

#### Problem Questions

1. **Venn Diagram Representation**
   - **Sets of Students**
     - 8 study Mathematics
     - 5 only study Statistics
     - 2 study both Mathematics and Statistics
     - 4 study neither Mathematics nor Statistics
     - **Total Students Calculation**:
       \[
       \text{Total Students} = (8 - 2) + 5 + 2 + 4 = 15
       \]
   - **Sets of Restaurant Orders**
     - 5 customers ordered coffee
     - 6 customers ordered a piece of cake
     - 3 customers ordered both coffee and cake
     - 16 customers ordered neither
     - **Calculation for Customers Who Did Not Order Coffee**:
       - Using the Venn Diagram logic and subtraction, calculate yields:
       \[
       \text{Customers not ordered coffee} = 6 - 3 + 16 = 19
       \]

2. **Set Differences and Inclusions**
   - **Definitions**:
     - If \( A \subseteq C \) and \( B \subseteq C \), then \( A \setminus B = \{ x \in C \mid x \in A, x \notin B \} \)

   - **Proofs**:
     - \( A \setminus \bar{B} = \bar{A} \cup B \)
       - Hints provided for direct proof and converse.
     - If \( D \subseteq F \) and \( E \subseteq F \), then:
       \[
       (A \setminus B) \times (D \setminus E) \subseteq (A \times D) \setminus (B \times E)
       \]

3. **Defining Distances on \( \mathbb{R}^n \times \mathbb{R}^n \)**
   - **Discrete Distance**:
     \[
     disc(x, y) = 
     \begin{cases} 
     0, & \text{if } x = y \\ 
     1, & \text{otherwise}
     \end{cases}
     \]
   - **Postal Distance**:
     - \( d(a, b) \) as the Euclidean distance between \( a \) and \( b \)
     - Defined as:
     \[
     p_c(x, y) = 
     \begin{cases} 
     0, & x = y \\ 
     d(x,c) + d(y,c), & \text{otherwise}
     \end{cases}
     \]

4. **Non-distances on \( \mathbb{R}^n \times \mathbb{R}^n \)**
   - **Function \( f(x, y) \)**:
     \[
     f(x, y) = \sum_{i=1}^{n} (y_i - x_i)^2
     \]
   - **Function \( g(x, y) \)**:
     \[
     g(x,y) = 1 + disc(x, y)
     \]
     - Here, \( disc(x, y) \) is the discrete distance as previously defined.

5. **Boundary Points of Open Ball in \( \mathbb{R}^3 \)**
   - Open ball \( B(a, r) \) where \( a = (1, \frac{1}{2}, 2) \) and \( r = 3 \)
   - Find all the boundary points, determine if the resulting set is open.

```

---

```markdown
# Calculus and Algebra

## Topology

### Problem Answers

1.   
   a) The class consists of 17 students.
   
   b) 11 customers have not ordered coffee.

2.   
   a) Understanding the relation \( A \setminus \overline{B} \):
   
   - If \( x \in A \setminus \overline{B} \), we know:
     - \( x \notin \{x \in C \mid x \in A, x \notin B\} \)
     - Thus, either \( x \notin A \) or \( x \in B \), which implies:
     - \( x \in \overline{A} \) or \( x \in B \)
     - Therefore, \( x \in \overline{A} \cup B \)
     - Conclusion: \( A \setminus \overline{B} \subseteq \overline{A} \cup B \)

   - Conversely, if \( x \in \overline{A} \cup B \):
     - Either \( x \notin A \) or \( x \in B \)
     - It is impossible to have simultaneously \( x \in A \) and \( x \notin B \)
     - Therefore, \( x \notin \{x \in C \mid x \in A, x \notin B\} \)
     - Conclusion: \( x \notin A \setminus B \)
     - Thus, \( x \in A \setminus \overline{B} \)

   b) Cartesian Product \( (A \setminus B) \times (D \setminus E) \):

   - If \( x \in (A \setminus B) \times (D \setminus E) \):
     - There exist \( a \in (A \setminus B) \), \( d \in (D \setminus E) \) such that \( x = (a, d) \)
     - Conditions: \( a \in A, a \notin B, d \in D, d \notin E \)
     - Therefore, \( x \in A \times D \) (as \( a \in A \) and \( d \in D \))
     - Also, \( x \notin B \times E \) (as \( a \notin B \) and \( d \notin E \))
     - Conclusion: \( x \in (A \times D) \setminus (B \times E) \)

3. **Properties of a Distance Function**: For \( \forall x, y, z \in \mathbb{R}^n \):

   - **Non-negativity**: \( d(x, x) = 0 \)
   - **Symmetry**: \( d(x, y) = d(y, x) \)
   - **Triangle Inequality**: \( d(x, y) + d(y, z) \geq d(x, z) \)
```

---

```markdown
# Study Notes: Calculus and Algebra

## Core Concepts and Explanations

### Distance Function and Properties

1. **Distance Definition:**
   - \( \text{disc}(x, x) = 0 \) if \( x = x \).
   - If \( x \neq y \), then \( \text{disc}(x, y) = 1 = \text{disc}(y, x) \) because \( x \neq y \Leftrightarrow y \neq x \).

2. **Property Conditions:**
   - **Zero Distance:** \( \text{disc}(x, x) = 0 \).
   - **Symmetric Property:** \( \text{disc}(x, y) = \text{disc}(y, x) \).

### Function \( \mathbf{pc(x, y)} \)

- Defined based on distances from a point \( c \):
  - \( \text{pc}(x, x) = 0 \) if \( x = x \).
  - For \( x \neq y \), \( \text{pc}(x, y) = d(x, c) + d(y, c) \).

#### Inequality Proof
- Analyze all possibilities for \( x, y, z \) to ensure the inequality \( \text{pc}(x, y) + \text{pc}(y, z) \geq \text{pc}(x, z) \) holds:

  1. **If \( x = y = z \):**  
     \[
     \text{pc}(x, y) = \text{pc}(y, z) = \text{pc}(x, z) = 0
     \]

  2. **If \( x = y \neq z \):**  
     \[
     \text{pc}(x, y) + \text{pc}(y, z) = d(y, c) + d(z, c) = d(x, c) + d(z, c) = \text{pc}(x, z)
     \]

  3. **If \( x \neq y \) and \( y = z \):**  
     \[
     \text{pc}(x, y) + \text{pc}(y, z) = d(x, c) + d(y, c) = d(x, c) + d(z, c) = \text{pc}(x, z)
     \]

  4. **If \( x \neq y \) and \( x = z \):**  
     \[
     \text{pc}(x, y) + \text{pc}(y, z) = d(x, c) + d(y, c) + d(y, c) + d(z, c) \geq 0 = \text{pc}(x, z)
     \]

  5. **If \( x \neq y \neq z \):**  
     \[
     \begin{align*}
     \text{pc}(x, y) + \text{pc}(y, z) & = d(x, c) + d(y, c) + d(y, c) + d(z, c) \\
     & = d(x, c) + d(c, y) + d(y, c) + d(z, c) \\
     & \geq d(x, y) + d(y, c) + d(z, c) \\
     & \geq d(x, c) + d(z, c) = \text{pc}(x, z)
     \end{align*}
     \]

## Examples and Counterexamples

1. **Example Calculation:**

   Consider \( x = (1,2) \), \( y = (3,4) \), and \( z = (5,6) \):

   \[
   f(x, y) + f(y, z) = ((3 - 1)^2 + (4 - 2)^2) + ((5 - 3)^2 + (6 - 4)^2) = 16
   \]

   \[
   f(x, z) = (5 - 1)^2 + (6 - 2)^2 = 32
   \]

   The inequality \( f(x, y) + f(y, z) \geq f(x, z) \) does not hold.

2. **Distance Function:**

   - Since \( g(x, x) = 1 + \text{disc}(x, x) = 1 + 0 = 1 \neq 0 \), the first condition of a distance does not hold.
```

---

```markdown
### Study Notes: Calculus and Algebra

#### Core Concepts and Explanation

**Sphere Definition and Radius:**

- The problem involves a set defined by:
  \[
  B(a,r) = \{(x, y, z) \in \mathbb{R}^3 | (x-1)^2 + (y - \frac{1}{2})^2 + (z-2)^2 < 9\}
  \]
  
- This equation defines a sphere centered at point \( a \), with the boundary points located 3 units away from this center:
  \[
  \{(x, y, z) \in \mathbb{R}^3 : (x-1)^2 + (y - \frac{1}{2})^2 + (z-2)^2 = 9\}
  \]

- The sphere has a **radius of 3** and is **centered at** \( (1, \frac{1}{2}, 2) \).

#### Mathematical Representation

- **Equation Derivation:**
  - The boundary defines a sphere with radius \( 3 \):
    \[
    (x-1)^2 + (y - \frac{1}{2})^2 + (z-2)^2 = 9
    \]

#### Set Union and Closure

- **Closure of the Set:**
  - The union of an open set (like \( B(a, r) \)) and its boundary is closed.
  - Thus, the set:
    \[
    \{(x, y, z) \in \mathbb{R}^3 | (x-1)^2 + (y - \frac{1}{2})^2 + (z-2)^2 \leq 9\}
    \]
    is a closed set.

#### Diagram

- **Diagram Description:**
  - Visual representation of a sphere in a 3-dimensional coordinate system.
  - The sphere is centered at \( (1, \frac{1}{2}, 2) \) with a shaded region indicating the closed area.

#### Key Arguments or Reasoning

- **Open vs. Closed Sets:**
  - An open set does not include boundary points, while closed sets include them.
  - The addition of the boundary to an open set forms a closed set.

- **Application in Real Numbers \( \mathbb{R}^3 \):**
  - The concepts apply within the three-dimensional real number space, emphasizing understanding of geometric shapes and boundaries in 3D.

Remember: The understanding of boundaries, open, and closed sets is crucial in topology and real analysis, especially concerning geometric structures like spheres in mathematical spaces.
```
