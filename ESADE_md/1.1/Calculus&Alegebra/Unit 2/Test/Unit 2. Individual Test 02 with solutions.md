# Unit 2. Individual Test 02 with solutions

```markdown
# Unit 2: Foundations of Mathematical Thinking

## Individual Test on UNIT 2

### Key Concepts and Definitions

- **Euclidean Dot Product**: For two vectors \( \mathbf{u} = (u_1, \ldots, u_n) \) and \( \mathbf{v} = (v_1, \ldots, v_n) \) in \( \mathbb{R}^n \), the dot product \( \mathbf{u} \cdot \mathbf{v} \) is defined as:

  \[
  \sum_{i=1}^{n} u_i v_i
  \]

### Questions and Solutions

1. **Calculate** 

   Calculate \( (5, 7, 8, 4, 2) \cdot (-2, 3, -1, 0, 0) \):

   \[
   = -10 + 21 - 8 + 0 + 0 = 3
   \]

2. **Proof for Planes**:

   - Given a plane \( \rho \) with the equation \( Ax + By + Cz + D = 0 \), show that \( \mathbf{n} = (A, B, C) \) is such that \( \mathbf{n} \cdot \mathbf{v} = 0 \) for vectors \( \mathbf{v} \) from any two points on \( \rho \).

   - Take points \( P = (p_1, p_2, p_3), Q = (q_1, q_2, q_3) \in \rho \). Clearly, \( Ap_1 + Bp_2 + Cp_3 = -D \) and \( Aq_1 + Bq_2 + Cq_3 = -D \). Therefore, vector \( PQ = (q_1 - p_1, q_2 - p_2, q_3 - p_3) \).

   - Substitute into the equation:

     \[
     (A, B, C) \cdot (q_1 - p_1, q_2 - p_2, q_3 - p_3) = Aq_1 + Bq_2 + Cq_3 - (Ap_1 + Bp_2 + Cp_3)
     \]

     \[
     = -D - (-D) = 0
     \]

3. **Find General Equation of a Plane \( \pi \)**:

   - Given \( \pi = \begin{cases} 
     x = 2 + \lambda - \mu \\ 
     y = \mu \\ 
     z = -2 + 3 \lambda 
     \end{cases} \), find the general equation.

   - Expressing \( \lambda \) and \( \mu \) in terms of \( x, y, z \), use equations:

     \[
     \mu = y
     \]

     \[
     \lambda = \frac{z + 2}{3}
     \]

   - Equation:

     \[
     x = 2 + \frac{z + 2}{3} - y \quad \Rightarrow \quad x + y - \frac{1}{3}z = \frac{8}{3}
     \]

   - With components \( (A, B, C) = (1, 1, -\frac{1}{3}) \).

   - Confirm values using vectors such as \( (1, 0, 3) \) and \( (-1, 1, 0) \) showing that the vectors' dot product with \( (A, B, C) \) equals zero. Thus, the derived values are correct:

     \[
     (1, 1, -\frac{1}{3}) \cdot (1, 0, 3) = 0 \quad \text{and} \quad (1, 1, -\frac{1}{3}) \cdot (-1, 1, 0) = 0
     \]
```
