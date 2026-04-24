# Unit 3. Applied Problems 06 with solutions

```markdown
# Calculus and Algebra

## Unit 3. Linear Algebra

### Applied Problems 06 with Solutions

#### Problem Questions

**Vector Spaces**

1. **Determine a basis for the four fundamental subspaces of matrix**  
   \[
   A = \begin{bmatrix}
   2 & -1 \\
   8 & -4
   \end{bmatrix}
   \]  
   Justify the basis and confirm the three equations as per the second theorem referenced.

2. **Matrix \(A \in \mathbb{M}_{3 \times 2}\):**  
   Given that \(\text{Col}(A) = \text{span} \left\{ \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \begin{pmatrix} 0 \\ -1 \\ 3 \end{pmatrix} \right\}\).  
   - Find the dimension and a basis of \(\text{Null}(A^T)\).

3. **For matrix**  
   \[
   B = \begin{bmatrix}
   2 & 1 & 3 \\
   -1 & 0 & -1
   \end{bmatrix}
   \]
   a) Find a basis for each of the 4 fundamental subspaces of \(B\).  
   b) Obtain vectors \(X_R \in \text{Row}(B)\) and \(X_N \in \text{Null}(B)\) such that  
   \[
   \begin{pmatrix} 4 \\ 0 \\ 5 \end{pmatrix} = X_R + X_N
   \]

4. **Find a basis of the Null space of matrix**  
   \[
   M = \begin{bmatrix}
   4 & 0 & -2 \\
   6 & 0 & -3 \\
   -2 & 0 & 1
   \end{bmatrix}
   \]
```

---

```markdown
# Calculus and Algebra

## Vector Spaces

### 1. 

#### a) Column Space of A
- **Col(𝐴)**: The column space is defined by \( \text{span} \left( \left\{ \begin{pmatrix} 2 \\ 8 \end{pmatrix}, \begin{pmatrix} -1 \\ -4 \end{pmatrix} \right\} \right) \). 
- Since both vectors are multiples of \( \begin{pmatrix} 1 \\ 4 \end{pmatrix} \), this simplifies to \( \text{span} \left( \left\{ \begin{pmatrix} 1 \\ 4 \end{pmatrix} \right\} \right) \).
- Therefore, \( \left\{ \begin{pmatrix} 1 \\ 4 \end{pmatrix} \right\} \) is a basis of Col(𝐴).
- **Dimension**: \( \text{dim(Col(𝐴))} = 1 \).

#### b) Row Space of A
- Transpose of \( A \), \( 𝐴^T \): 
  \[
  A^T = \begin{pmatrix} 2 & 8 \\ -1 & -4 \end{pmatrix}
  \]
- **Row(𝐴)**: Defined by \( \text{span} \left( \left\{ \begin{pmatrix} 2 \\ -1 \end{pmatrix}, \begin{pmatrix} 8 \\ -4 \end{pmatrix} \right\} \right) \).
- Since \( \begin{pmatrix} 8 \\ -4 \end{pmatrix} = 4 \begin{pmatrix} 2 \\ -1 \end{pmatrix} \), the space simplifies to \( \text{span} \left( \left\{ \begin{pmatrix} 2 \\ -1 \end{pmatrix} \right\} \right) \).
- Thus, \( \left\{ \begin{pmatrix} 2 \\ -1 \end{pmatrix} \right\} \) is a basis of Row(𝐴).
- **Dimension**: \( \text{dim(Row(𝐴))} = 1 \).

#### c) Null Space of A
- **Null(𝐴)**: The null space is the solution set of:
  \[
  A \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
  \]
  Results in system: 
  \[
  \begin{align*}
  2a - b &= 0 \\
  8a - 4b &= 0
  \end{align*}
  \]
- General solution: \( X = \begin{pmatrix} a \\ 2a \end{pmatrix} \) for any \( a \in ℝ \), leading to \( \text{span} \left( \begin{pmatrix} 1 \\ 2 \end{pmatrix} \right) \).
- **Basis**: \( \left\{ \begin{pmatrix} 1 \\ 2 \end{pmatrix} \right\} \).
- **Dimension**: \( \text{dim(Null(𝐴))} = 1 \).

#### d) Left Null Space of A
- **Null(𝐴^T)**: Solution set of:
  \[
  A^T \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
  \]
  Results in system:
  \[
  \begin{align*}
  2a + 8b &= 0 \\
  -a - 4b &= 0
  \end{align*} 
  \]
- General solution: \( X = \begin{pmatrix} -4b \\ b \end{pmatrix} \) for any \( b \in ℝ \), leading to \( \text{span} \left( \begin{pmatrix} -4 \\ 1 \end{pmatrix} \right) \).
- **Basis**: \( \left\{ \begin{pmatrix} -4 \\ 1 \end{pmatrix} \right\} \).
- **Dimension**: \( \text{dim(Null(𝐴^T))} = 1 \).

#### Summary of Dimensions:
- \( \text{dim(Col(𝐴))} = \text{dim(Row(𝐴))} = 1 \)
- \( \text{dim(Row(𝐴))} + \text{dim(Null(𝐴))} = 2 \) (The number of columns)
- \( \text{dim(Col(𝐴))} + \text{dim(Null(𝐴^T))} = 2 \) (The number of rows)

### 2. Basis for Column Space of A
- Given basis: 
  \[
  \left\{ \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \begin{pmatrix} 0 \\ -1 \\ 3 \end{pmatrix} \right\}
  \]
- These vectors are linearly independent, forming a valid basis for Col(𝐴).

- **Null Space of A^T**: For vectors \( X = \begin{pmatrix} a \\ b \\ c \end{pmatrix} \):
  - System:
  \[
  \begin{align*}
  a + 2c &= 0 \\
  -b + 3c &= 0
  \end{align*}
  \]
- General solution: \( X = \begin{pmatrix} -2c \\ 3c \\ c \end{pmatrix} \) for any \( c \in ℝ \).
- **Null(𝐴^T)**: \( \text{span} \left( \begin{pmatrix} -2 \\ 3 \\ 1 \end{pmatrix} \right) \).
- **Basis**: \( \left\{ \begin{pmatrix} -2 \\ 3 \\ 1 \end{pmatrix} \right\} \).
- **Dimension**: \( 1 \).
```

---

```markdown
## Calculus and Algebra

### Core Concepts

#### Column Space and Row Space

- **Column Space (Col)**: The column space of a matrix \(B\) is defined by the set of column vectors.
  
  - Example:
    \[
    \text{Col}(B) = \text{span} \left\{ \begin{pmatrix} 2 \\ -1 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \begin{pmatrix} 3 \\ -1 \end{pmatrix} \right\} = \text{span} \left\{ \begin{pmatrix} 2 \\ -1 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \end{pmatrix} \right\} 
    \]
    - The vector \(\begin{pmatrix} 3 \\ -1 \end{pmatrix}\) is a linear combination of the first two vectors.
    - Therefore, \(\{\begin{pmatrix} 2 \\ -1 \end{pmatrix}, \begin{pmatrix} 1 \\ 0 \end{pmatrix}\}\) is a basis of \(\text{Col}(B)\).

- **Row Space (Row)**: The row space is determined by the set of row vectors from the transpose of \(B\).

  - Example:
    \[
    B^T = \begin{pmatrix} 2 & -1 \\ 1 & 0 \\ 3 & -1 \end{pmatrix} \rightarrow \text{Row}(B) = \text{span} \left\{ \begin{pmatrix} 2 & 1 & 3 \end{pmatrix}, \begin{pmatrix} -1 & 0 & -1 \end{pmatrix} \right\}
    \]
    - This set is linearly independent, hence a basis for \(\text{Row}(B)\).

#### Null Space and Orthogonality

- **Null Space (Null)**: Consists of all solutions to \(B \mathbf{x} = \mathbf{0}\).

  - Example:
    \[
    B = \begin{pmatrix} 2 & 1 & 3 \\ -1 & 0 & -1 \end{pmatrix}, \quad X = \begin{pmatrix} a \\ b \\ c \end{pmatrix}
    \]
    \[
    \begin{align*}
    2a + b + 3c &= 0 \\
    -a - c &= 0 \\
    \end{align*}
    \]
    \[
    \Rightarrow b + c = 0, \quad a = -c
    \]
    \[
    X = \begin{pmatrix} -c \\ -c \\ c \end{pmatrix}, \quad \text{so } \text{Null}(B) = \text{span} \left\{ \begin{pmatrix} -1 \\ -1 \\ 1 \end{pmatrix} \right\}
    \]
    - Basis for \(\text{Null}(B)\) is \(\left\{\begin{pmatrix} -1 \\ -1 \\ 1 \end{pmatrix}\right\}\).

- **Null Space of Transpose**:
  
  \[
  \text{Null}(B^T) = \{0^2\} \text{ as dimension is zero}.
  \]

### Example Calculations

1. **Solving Linear Combinations**:

   \[
   \begin{pmatrix} 4 \\ 0 \\ 5 \end{pmatrix} = a \begin{pmatrix} 2 \\ 1 \\ 3 \end{pmatrix} + b \begin{pmatrix} -1 \\ 0 \\ -1 \end{pmatrix} + c \begin{pmatrix} -1 \\ -1 \\ 1 \end{pmatrix}
   \]
   \[
   \begin{align*}
   2a - b - c &= 4 \\
   a - c &= 0 \\
   3a - b + c &= 5 \\
   \end{align*}
   \]
   \[
   \Rightarrow \{b = -\frac{11}{3}, a = \frac{1}{3}, c = \frac{1}{3}\}
   \]
   \[
   X_R = \frac{1}{3} \begin{pmatrix} 13 \\ 1 \\ 14 \end{pmatrix}, \quad X_N = \frac{1}{3} \begin{pmatrix} -1 \\ -1 \\ 1 \end{pmatrix}
   \]

2. **Null Space of Matrix \(M\)**:

   - \(V = \begin{pmatrix} x \\ y \\ z \end{pmatrix} \in \text{Null}(M)\)

   \[
   CV = 0^3 \Leftrightarrow \begin{pmatrix} 4 & 0 & -2 \\ 6 & 0 & -3 \\ -2 & 0 & 1 \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix} = 0^3
   \]
   \[
   \Rightarrow z = 2x
   \]
   \[
   V = x \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix} + y \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}
   \]
   \[
   \Rightarrow \left\{\begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\right\} \text{ is a basis of } \text{Null}(M).
   \]
```
