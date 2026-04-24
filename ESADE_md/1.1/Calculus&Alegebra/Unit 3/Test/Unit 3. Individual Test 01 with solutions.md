# Unit 3. Individual Test 01 with solutions

```markdown
# UNIT 3: LINEAR ALGEBRA

## Individual Test on Unit 3

### Problem Statement

Let \( A \in M_{n \times n} \) be a symmetric matrix whose \( n \) eigenvalues are equal to \( 1, 2, \ldots, n \), and let \( V_i \) be an eigenvector of eigenvalue \( i \), \( 1 \leq i \leq n \).

1. **[1 point]** Prove that \( A \) defines a dot product.
2. **[1 point]** Let \( n_i \) be the Euclidean norm of \( V_i \). Using the dot product defined by \( A \), calculate the norm of \( V_5 \) and of \( W = \frac{1}{5n_5} V_5 \).
3. **[1 point]** Calculate \( V_i \cdot_A V_j \) and \( V_i \cdot V_j \) (i.e., the Euclidean dot product), for \( i \neq j \).

   **Hint:** \( V_i \cdot_A V_j = V_j \cdot_A V_i \)

---

### Solutions

1. **Dot Product Definition**

   Since \( A \) is symmetric and it is positive definite (because all its eigenvalues are positive), \( A \) defines a dot product.

2. **Norm Calculation**

   \[
   \|V_5\|_A = \sqrt{V_5^T A V_5} = \sqrt{V_5^T (5V_5)}
   \]
   Because \( V_5 \) is an eigenvector of eigenvalue 5; since \( n_5 \) is the Euclidean norm of \( V_5 \), we have that

   \[
   \|V_5\|_A = \sqrt{5V_5^T V_5} = 5n_5 = \sqrt{5}n_5.
   \]

   Now,

   \[
   \|W\|_A = \left \| \frac{1}{5n_5}V_5 \right \|_A = \frac{1}{5n_5} \|V_5\|_A = \frac{1}{\sqrt{5}n_5}.
   \]

3. **Dot Product for \( i \neq j \)**

   \[
   V_i \cdot_A V_j = V_i^T A V_j = j(V_j \cdot V_j), \text{ which is equal to } V_j \cdot_A V_i = V_j^T A V_i = i(V_i \cdot V_j). 
   \]

   Since \( V_j \cdot V_i = V_i \cdot V_j \) and \( i \neq j \), the only possibility to have \( j(V_j \cdot V_i) = i(V_j \cdot V_i) \) is that \( V_j \cdot V_i = 0 \). Therefore, for \( i \neq j \) both \( V_j \cdot V_i \) and \( V_j \cdot_A V_i = 0 \).
```
