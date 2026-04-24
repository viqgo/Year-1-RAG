# Unit 3. Individual Test 02 with solutions

```markdown
# Unit 3: Linear Algebra - Individual Test with Solutions

## Individual Test on Unit 3

Let 

\[ M = \begin{pmatrix} 1 & 0 & -27 \\ 0 & 1 & 20 \\ 0 & 0 & -\frac{1}{2} \end{pmatrix} \]

### Questions

1. **[1 point]** Find the dimension of each of the 4 fundamental subspaces of \( M \).

2. **[1 point]** Prove that the set

   \[
   \left\{ \begin{pmatrix} \frac{1}{\sqrt{30}} \\ \frac{2}{3} \\ \frac{4}{3} \end{pmatrix}, \begin{pmatrix} \frac{-13}{\sqrt{175}} \\ 1 \\ 2 \end{pmatrix} \right\}
   \]

   is an orthonormal basis of \(\text{Null}(M)\).

3. **[1 point]** Determine the vector in \(\text{Null}(M)\) that is closest to 

   \[ V = \begin{pmatrix} 4 \\ -3 \\ -1 \end{pmatrix} \].

### Solutions

1. **Dimensions of Fundamental Subspaces:**

   - The first two columns of \( M \) are linearly independent, so \(\dim(\text{Col}(M)) = 2\).
   - Similarly, the first two rows of \( M \) are linearly independent, so \(\dim(\text{Row}(M)) = 2\).
   - \(\dim(\text{Null}(M^T)) = 0\) because \(\dim(\text{Col}(M)) + \dim(\text{Null}(M^T)) = 2\).
   - \(\dim(\text{Null}(M)) = 2\) because \(\dim(\text{Row}(M)) + \dim(\text{Null}(M)) = 4\).

2. **Orthonormal Basis of \(\text{Null}(M)\):**

   - Let \(\vec{X} = \begin{pmatrix} \frac{1}{\sqrt{30}} \\ \frac{2}{3} \\ \frac{4}{3} \end{pmatrix}\) and \(\vec{Y} = \begin{pmatrix} \frac{-13}{\sqrt{175}} \\ 1 \\ 2 \end{pmatrix}\).
   - \(\vec{X} \cdot \vec{Y} = \frac{1}{\sqrt{30}} \cdot \frac{-13}{\sqrt{175}} + \frac{2}{3} \cdot 1 + \frac{4}{3} \cdot 2 = 0\).
   - Both \(\|\vec{X}\|\) and \(\|\vec{Y}\|\) are 1, so \(\text{span}(\{\vec{X}, \vec{Y}\})\) has dimension 2.
   - \( M\vec{X} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \) and \( M\vec{Y} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \), so both vectors are in \(\text{Null}(M)\).
   - \(\text{span}(\{\vec{X}, \vec{Y}\}) = \text{Null}(M)\), proving \(\{\vec{X}, \vec{Y}\}\) is an orthonormal basis.

3. **Vector in \(\text{Null}(M)\) Closest to \( V \):**

   - Use orthonormal projection: 
   \(\text{proj}_{\text{Null}(M)}(V) = (\vec{X} \cdot V) \vec{X} + (\vec{Y} \cdot V) \vec{Y}\).
   - Calculations:
     - \(\vec{X} \cdot V = 0\) and \(\vec{Y} \cdot V = \frac{-55}{\sqrt{175}}\).
     - \(\text{proj}_{\text{Null}(M)}(V) = \frac{-55}{\sqrt{175}} \begin{pmatrix} \frac{-13}{\sqrt{175}} \\ 1 \\ 2 \end{pmatrix} = \begin{pmatrix} -\frac{11}{35} \\ -\frac{13}{35} \\ -\frac{11}{35} \end{pmatrix} \).
```
