# Unit 2. Individual Test 01 with solutions

```markdown
## Unit 2: Foundations of Mathematical Thinking

### Geometric Progression (GP)

- **Definition**: A sequence of numbers which differ from each other by a given ratio \( r \).
- **General Formula**: After setting the first term of the sequence \( a_0 \) and the ratio \( r \), the \( i^{th} \) term of the progression is \( a_i = a_0 r^i \).

#### Examples:
- The GP with \( a_0 = 3 \) and \( r = 2 \): \( \{3, 6, 12, 24, \ldots, 3 \cdot 2^n, \ldots\} \)
- The GP with \( a_0 = 5 \) and \( r = \frac{1}{2} \): \( \{5, \frac{5}{2}, \frac{5}{4}, \frac{5}{8}, \ldots, \frac{5}{2^n}, \ldots\} \)

### Tasks and Solutions

1. **Prove the Sum Formula of GP**:
   - **Objective**: Prove that the sum of the elements of a GP up to \( a_n \) is equal to \( \frac{a_{n+1} - a_0}{r - 1} \).

   #### Inductive Proof:
   - **Base Case** (\( n = 0 \)):  
     The sum is equal to \( a_0 \).  
     Formula: \( \frac{a_0 r - a_0}{r - 1} = a_0 \), therefore, the formula works.

   - **Inductive Step**:
     - Assume the formula is true for a given \( n \).
     - Then, \( \sum_{i=0}^{n+1} a_i = \sum_{i=0}^n a_i + a_{n+1} = \frac{a_{n+1} - a_0}{r - 1} + a_{n+1} \).
     - Simplifying gives us \( \frac{a_{n+2} - a_0}{r - 1} \), proving the formula by induction.

2. **Calculate \(\sum_{i=0}^{4} \left( \frac{1}{2} \right)^i\)**:
   - Applying the formula:
     \[
     \sum_{i=0}^{4} \left( \frac{1}{2} \right)^i = \frac{1 - \left( \frac{1}{32} \right)}{\frac{1}{2} - 1} = 1 + \frac{15}{16}
     \]

### Geometric Interpretation
- **Visualization**: The sum can be viewed as the sum of several areas of rectangles.
- Geometrically, this creates a visual representation where the total area converges to \( 1 + \frac{15}{16} \).

  ![Geometric Representation](#)
```

---

```markdown
# Calculus and Algebra Study Notes

## Sum of an Infinite Series

### Core Concept

In the context of evaluating sums that extend to infinity, it is essential to understand the behavior of the sequence as it progresses towards infinity. The key to evaluating such sums lies in examining the limit of the elements in the sequence.

### Explanation

The sum of an infinite series can often be evaluated by finding the limit of its terms as the term index approaches infinity. If the sequence approaches a finite value, the sum can be calculated using formulas for geometric series.

### Formula and Meaning

For a geometric series where each term can be defined as \( a_n = \frac{34}{3^n} \):

\[
\lim_{n \to \infty} a_n = \lim_{n \to \infty} \frac{34}{3^n} = 0
\]

This indicates that the terms in the series approach zero as \( n \) grows large.

### Example of Evaluating an Infinite Series

To find the sum of the series \(\sum \frac{34}{3^i} \) from \( i = 0 \) to infinity:

1. Identify the first term \( a = 34 \) and the common ratio \( r = \frac{1}{3} \).
2. Use the formula for the sum of an infinite geometric series:
   \[
   S = \frac{a}{1 - r} 
   \]
3. Substitute the values into the formula:
   \[
   S = \frac{34}{1 - \frac{1}{3}} = \frac{34}{\frac{2}{3}} = \frac{34 \times 3}{2} = 51
   \]

### Conclusion

The sum of the infinite series \(\sum \frac{34}{3^i} \) is 51. This result is derived by applying the formula for the sum of an infinite geometric series where the common ratio \( |r| < 1 \).
```
