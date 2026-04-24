# Final Exam Calculus and Algebra with answers

## Calculus and Algebra Study Notes

### Core Concepts

#### Calculus
- **Differentiation:** Process of finding the derivative of a function, which represents the rate of change of the function with respect to a variable.
- **Integration:** Process of finding the integral of a function, which represents the area under the curve of the function.

#### Algebra
- **Equations and Inequalities:** Understanding and solving different types of algebraic equations and inequalities.
- **Functions and Graphs:** Analysis of functions and their graphical representations.

### Definitions

- **Derivative:** Measures how a function changes as its input changes. The derivative of a function \( f(x) \) is often denoted as \( f'(x) \) or \( \frac{df}{dx} \).
- **Integral:** Represents the accumulation of quantities, such as areas under a curve. The integral of a function \( f(x) \) from \( a \) to \( b \) is denoted as \( \int_{a}^{b} f(x) \, dx \).

### Formulas and Their Meaning

1. **Power Rule (Differentiation):** 
   \[
   \frac{d}{dx} [x^n] = nx^{n-1}
   \]
   - **Meaning:** Useful for differentiating polynomial functions.

2. **Chain Rule (Differentiation):**
   \[
   \frac{d}{dx} [f(g(x))] = f'(g(x)) \cdot g'(x)
   \]
   - **Meaning:** Used for differentiating composite functions.

3. **Fundamental Theorem of Calculus:**
   - **Part 1:** 
     \[
     \frac{d}{dx} \left( \int_{a}^{x} f(t) \, dt \right) = f(x)
     \]
   - **Part 2:** 
     \[
     \int_{a}^{b} f(x) \, dx = F(b) - F(a)
     \]
   - **Meaning:** Connects differentiation and integration, providing a way to evaluate definite integrals.

### Examples

1. **Finding the Derivative:**
   - Given \( f(x) = x^3 \), find \( f'(x) \).
   - **Solution:** Using the power rule:
     \[
     f'(x) = 3x^2
     \]

2. **Evaluating an Integral:**
   - Evaluate \( \int_{1}^{3} x^2 \, dx \).
   - **Solution:** 
     \[
     \int x^2 \, dx = \frac{x^3}{3} + C
     \]
     \[
     \left[ \frac{x^3}{3} \right]_{1}^{3} = \frac{27}{3} - \frac{1}{3} = 9 - \frac{1}{3} = \frac{26}{3}
     \]

### Key Arguments or Reasoning

- **Implications of Derivatives:** Understanding how changing a variable affects a function and utilizing derivative rules for practical applications such as optimization problems.
- **Area and Accumulation via Integrals:** Application in diverse fields to calculate areas, volumes, and other accumulative functions.
- **Solving Equations:** Importance in predicting outcomes by solving algebraic equations to find unknown values.
- **Function Analysis:** Insight into behavior and characteristics of functions via their derivatives and integrals for informed decision making.

---

```markdown
# Dynamics 365 Business Central: Table of Content

## Part I: Introduction to Dynamics 365 Business Central
- **Overview**: Dynamics 365 Business Central is a comprehensive business management solution designed for small to medium enterprises. It helps streamline business processes and improve customer interactions.
  
## Part II: Core Functionalities
- **Financial Management**
  - **General Ledger**: Central repository for financial transactions. 
    - **Key Components**:
      - Chart of Accounts
      - Financial Reporting
  - **Accounts Payable/Receivable**: Manage incoming and outgoing payments.
  
- **Sales and Service Management**
  - **Sales Order Processing**: Create, process, and manage sales orders.
  - **Customer Service**: Tools for managing customer inquiries and support.

- **Supply Chain Management**
  - **Inventory Management**: Track and manage stock levels, orders, sales, and deliveries. 
  - **Purchasing**: Automate and manage purchase orders and supplier interactions.

## Part III: Advanced Features
- **Project Management**: Plan, execute, and evaluate project activities.
- **Data Analysis and Reporting**: Use insights and reports to drive decision-making.
  - **Power BI Integration**: Visualize data for advanced insights.

## Part IV: Implementation and Customization
- **Deployment Options**: On-premises vs. Cloud.
- **Customization**: Adapt Business Central to specific business needs.

## Part V: Security and Compliance
- **Security Measures**: Role-based access control and data protection.
- **Compliance**: Adherence to regional and industry-specific regulations.

## Diagrams
- **Figure 1: Business Central Architecture**
  - Describes system architecture, including user interface and integrations.

## Examples
- **Scenario: Streamlining Sales Operations**
  - Walkthrough of optimizing sales orders using built-in tools.

## Key Arguments
- **Efficiency**: Integration of operations minimizes manual tasks and errors.
- **Scalability**: Flexible options for growing businesses.

## Formulas
- **Net Profit Calculation**: 
  - `Net Profit = Total Revenue - Total Expenses`
    - Helps evaluate financial health.

## Definitions
- **ERP (Enterprise Resource Planning)**: Integrated systems to manage core business processes.
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts and Explanations

### Vector Spaces and Basis
- **Orthogonal Vectors**: Two vectors are orthogonal if their dot product is zero.
- **Basis of a Vector Space**: A set of vectors in a vector space 𝕍 is a basis if they are linearly independent and span 𝕍.

### Matrix Theory
- **Hessian Matrix**: In the context of functions from ℝⁿ to ℝ, the Hessian matrix is a square matrix of second-order partial derivatives of the function.
- **Eigenvalues**: Values that characterize the behavior of a matrix, particularly related to its invariance under linear transformations.

### Calculus
- **Directional Derivative**: The rate at which a function changes at a point in the direction of a given vector.
- **Maximum of a Function**: A point where a function achieves its greatest value locally or globally.

## Questions and Explanations

1. **(2.2 points) True or False Statements**

   - **Statement 1**: Let 𝑉₁ and 𝑉₂ be two orthogonal vectors in a given vector space, 𝕍, of dimension 53; then ℬ = {𝑉₁, 𝑉₂} will be a basis of 𝕍.
     - **Answer**: FALSE. ℬ will be a basis of a vector space of dimension 2, but not 53.

   - **Statement 2**: The Hessian matrix of 𝑓:ℝ⁵→ℝ is a symmetric 5×5 matrix the eigenvalues of which are positive.
     - **Answer**: FALSE. For example, 𝑓(𝑥₁,…,𝑥₅)=−𝑥₁² is such that the eigenvalues of its Hessian matrix are equal to −2 and 0.

   - **Statement 3**: The directional derivative of 𝑓:ℝⁿ→ℝ in the direction of a given vector 𝑉∈ℝⁿ, at a given point 𝑃, is the instantaneous rate of change of 𝑃 with respect to 𝑉.
     - **Answer**: FALSE. It is the instantaneous rate of change of 𝑓 to a small movement in 𝑃 in the direction given by 𝑉.

   - **Statement 4**: If 𝑃∈ℝⁿ is such that 𝑓(𝑃)=0, for a given 𝑓:ℝⁿ→ℝ, then 𝑃 will never be a maximum of 𝑓.
     - **Answer**: FALSE. For example, for 𝑛=1, let’s take 𝑓(𝑥)=−𝑥²; 𝑝=0 is such that 𝑓(𝑝)=0 and 𝑝 is the global maximum of 𝑓.

   - **Statement 5**: Let 𝑉₁ and 𝑉₂ be two orthogonal vectors in a given vector space, 𝕍, of dimension 53; then the orthogonal complement of span({𝑉₁,𝑉₂}) will be a vector subspace, and its dimension will be equal to 1/2.
     - **Answer**: FALSE. The dimension of a vector subspace and that of its orthogonal complement are such that the sum is equal to the dimension of the whole vector space; in this case, the dimension of the orthogonal complement of span({𝑉₁,𝑉₂}) will have dimension 51.
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts and Explanations

### Directional Derivative
- The **directional derivative** of a function \( f: \mathbb{R}^n \to \mathbb{R} \) in the direction of a given vector \( V \in \mathbb{R}^n \) at a point \( P \) is the projection of \( \nabla f(P) \) onto the vector space \(\text{span}(\{V\})\). 
- **Explanation**: \( V \) acts as a basis for its span, and the projection size is the dot product with an orthonormal vector.

### Diagonal Matrix Diagonalizability
- It is **false** that a diagonal matrix \( D \) is not diagonalizable if some diagonal elements are zero. All diagonal matrices are naturally diagonalizable without any transformation.

### Level Curves and Direction Vectors
- **False Statement**: At a level curve of \( f: \mathbb{R}^2 \to \mathbb{R} \), \(\nabla f(X) \cdot V = 0\) for every \( X \in D(f) \), given \( V \) is a direction vector of the level curve.
- Example: For  \( f(x,y) = (x^2 - 1)y + 2x \), \( \nabla f = (2xy + 2, x^2 - 1) \), the dot product with \( V \) is not zero throughout \( \mathbb{R}^2 \).

### Openness and Closedness of Sets
- A set \( S \) that is not open is not necessarily closed. Example: The set \( S = [0,3) \) is neither open nor closed.

## Definitions and Formulas

### Stationary Points
- A vector \( \nabla f = 0 \) denotes a **stationary point**. 
- Example: For \( f(x,y,z,t) = 3x + 10y + 15z + 5t \) with domain \( D(f) = [0,1] \times [2,3] \times [4,5] \times [6,7] \), there are no stationary points because \( \nabla f = (3, 10, 15, 5) \neq 0 \).

## Examples

### Directional Derivative Example
- For a specific function \( f(x,y) \), calculating the directional derivative in a given direction demonstrates how projections and dot products are utilized in gradient evaluation.

### Diagonal Matrix
- A clear example illustrating why zero elements on the diagonal do not affect the matrix's ability to be diagonalized.

```

---

```markdown
## Calculus and Algebra Study Notes

### Problem 2

#### Function Analysis

Function: 

\[ f(x, y) = \frac{x^4}{4} - 2x^3 + \frac{11}{2}x^2 - 6x + y^2 - 2y + 1 \]

**a) Domain Endpoints and Non-Differentiability Points**

- **Domain**: \( D(f) = \mathbb{R}^2 \)
- **Differentiability**: Function \( f \) is differentiable everywhere.
- **Result**: No domain endpoints and no points of non-differentiability.

**b) Gradient of \( f \)**

- **Gradient \( \nabla f(x, y) \)**: 

  \[ \nabla f(x, y) = (x^3 - 6x^2 + 11x - 6, 2y - 2) \]

- **Verification**:
  - Factorization: \((x - 1)(x - 2)(x - 3) = x^3 - 6x^2 + 11x - 6\)
  - Therefore, 

  \[ \nabla f(x, y) = ((x - 1)(x - 2)(x - 3), 2(y - 1)) \]

**c) Stationary Points**

- **Condition for Stationary Points**:

  \[
  \nabla f(x, y) = (0, 0) \Rightarrow 
  \begin{cases} 
  (x - 1)(x - 2)(x - 3) = 0 \\
  2(y - 1) = 0 
  \end{cases}
  \]

- **Solution**:
  - \( x \in \{1, 2, 3\} \)
  - \( y = 1 \)
- **Stationary Points**: \( P = (1, 1) \), \( Q = (2, 1) \), \( R = (3, 1) \)

**d) Maxima, Minima, and Saddle Points**

- **Hessian Matrix \( \mathcal{H} f(x, y) \)**:

  \[
  \mathcal{H} f(x, y) = 
  \begin{pmatrix} 
  3x^2 - 12x + 11 & 0 \\ 
  0 & 2 
  \end{pmatrix}
  \]

- **Evaluations**:
  - \( \mathcal{H} f(P) = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} \)  
    - **Classification**: Positive definite, thus \( P \) is a local minimum.
  
  - \( \mathcal{H} f(Q) = \begin{pmatrix} -1 & 0 \\ 0 & 2 \end{pmatrix} \)  
    - **Classification**: Indefinite, thus \( Q \) is a saddle point.

  - \( \mathcal{H} f(R) = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} \)  
    - **Classification**: Positive definite, thus \( R \) is a local minimum.
```

---

```markdown
# Calculus and Algebra Study Notes

## Core Concepts and Formulas

### Norm of the Gradient Vector
- **Gradient Vector at a Point**: For a function \( f \) at point \( P=(0,0) \), the gradient vector is given by \(\nabla f(P) = (-6, -2)\).
- **Norm of the Gradient**: The norm of the gradient vector at \( P \) is calculated as:
  \[
  \|\nabla f(P)\| = \sqrt{36 + 4} = \sqrt{40}
  \]

### Directional Derivative
- **Definition**: The directional derivative of \( f \) at a point \( P \) in the direction of a vector \( V \) measures the rate of change of the function \( f \) at \( P \) in the direction of \( V \).

#### Calculating Directional Derivatives
1. **Direction of Vector \( V=(3, 4) \)**:
   - **Unit Vector**: 
     \[
     \hat{V} = \frac{1}{\|V\|}V = \frac{1}{\sqrt{3^2 + 4^2}}(3, 4) = \left(\frac{3}{5}, \frac{4}{5}\right)
     \]
   - **Directional Derivative**: 
     \[
     f'_V(P) = \nabla f(P) \cdot \hat{V} = (-6, -2) \cdot \left(\frac{3}{5}, \frac{4}{5}\right) = -\frac{26}{5} = -5.2
     \]

2. **Direction of Vector \( W=(-4, 3) \)**:
   - **Unit Vector**: 
     \[
     \hat{W} = \frac{1}{\|W\|}W = \frac{1}{\sqrt{3^2 + 4^2}}(-4, 3) = \left(-\frac{4}{5}, \frac{3}{5}\right)
     \]
   - **Directional Derivative**:
     \[
     f'_W(P) = \nabla f(P) \cdot \hat{W} = (-6, -2) \cdot \left(-\frac{4}{5}, \frac{3}{5}\right) = \frac{18}{5} = 3.6
     \]

### Key Argument: Pythagorean Theorem
- **Orthogonality and Right Triangle**: When vectors \( V \) and \( W \) are orthogonal, the gradient vector and the two directional derivatives form a right triangle. 
- **Verification using Pythagoras' Theorem**:
  \[
  (\sqrt{40})^2 = (-5.2)^2 + 3.6^2
  \]

The calculations confirm the Pythagorean theorem.
```

---

```markdown
# Calculus and Algebra Study Notes

## Vector Subspaces and Matrices

### Problem 3: Vector Subspace and Matrix

Let \( \mathbb{S} \subseteq \mathbb{R}^n \) be a vector subspace, let \( \mathcal{B} = \{V_1, \ldots, V_k\} \) be a basis of \( \mathbb{S} \) with \( 4 \leq k \leq n \), and let \( B \in \mathbb{M}_{n \times k} \) be the matrix whose \( i \)-th column is \( V_i \).

#### a) Calculate the Dimension of \( \mathbb{S} \) and \( \mathbb{S}^\perp \).

- **Dimension Calculation:**  
  - Since \( \mathcal{B} \) consists of \( k \) vectors, \( \text{dim}(\mathbb{S}) = k \).
  - Therefore, \( \text{dim}(\mathbb{S}^\perp) = n - k \).

#### b) Dimensions of the 4 Fundamental Spaces of \( B \).

- **Fundamental Dimensions:**
  - **Column Space:** \( \text{dim}(\text{Col}(B)) = k \) (The \( k \) columns of \( B \) are linearly independent).
  - **Row Space:** \( \text{dim}(\text{Row}(B)) = k \) (by the fundamental theorem of Linear Algebra).
  - **Null Space of Transpose:** \( \text{dim}(\text{Null}(B^T)) = n - k \) (because \( \text{Null}(B^T) = \text{Col}(B)^\perp \)).
  - **Null Space:** \( \text{dim}(\text{Null}(B)) = 0 \) (since \( \text{Null}(B) = \text{Row}(B)^\perp \)).

#### c) Find values of \( \lambda \) and \( \mu \) for \( \mathcal{C} \).

Given the set \( \mathcal{C} = \{V_1 + \lambda V_2, V_2 + \mu V_3, V_1 + \lambda V_2 + \mu V_3, V_4, \ldots, V_k\} \), find values of \( \lambda \) and \( \mu \) so \( \mathcal{C} \) is also a basis of \( \mathbb{S} \).

- **Linear Independence:**
  - \( V_4, \ldots, V_k \) are linearly independent to each other.
  - \( V_1, V_2, V_3 \) in \( \mathcal{B} \) are linearly independent to \( V_4, \ldots, V_k \). Thus, \( V_1 + \lambda V_2, V_2 + \mu V_3, V_1 + \lambda V_2 + \mu V_3 \) should also be linearly independent to \( V_4, \ldots, V_k \).

- **Express Conditions for Independence:**
  - Consider \( a, b, c \) such that:
    \[
    a(V_1 + \lambda V_2) + b(V_2 + \mu V_3) + c(V_1 + \lambda V_2 + \mu V_3) = 0_n
    \]
    - Solving gives:
      \[
      a(V_1 + \lambda V_2) + b(V_2 + \mu V_3) + c(V_1 + \lambda V_2 + \mu V_3) = (a+c)V_1 + (a\lambda + b + c\lambda)V_2 + (b\mu + c\mu)V_3 = 0
      \]

    - Resulting equations from linear independence:
      \[
      \begin{align*}
      a + c &= 0 \\
      b + \lambda(a + c) &= 0 \\
      \mu(b + c) &= 0
      \end{align*}
      \]

- **Derive Conditions:**
  - From \( a + c = 0 \), we get \( b = 0 \).
  - From \( \mu(b + c) = 0 \), requiring \( b = 0 \), implies \( \mu \neq 0 \) for linear independence.
  - Thus, any \( \lambda \), with \( \mu \neq 0 \), ensures \( \mathcal{C} \) is a basis of \( \mathbb{S} \).
```

---

```markdown
# Calculus and Algebra

## Core Concepts

- **Homogeneous System of Equations**: A system of linear equations is considered homogeneous if all of the constant terms are zero. The general form is \( A\mathbf{x} = \mathbf{0} \).

## Definitions and Formulas

- **Four Fundamental Spaces**:
  - **Column Space (\( \text{Col}(C) \))**: The span of the columns of matrix \( C \).
  - **Row Space (\( \text{Row}(C) \))**: The span of the rows of matrix \( C \).
  - **Null Space (\( \text{Null}(C) \))**: The set of all vectors \( \mathbf{x} \) such that \( C\mathbf{x} = \mathbf{0} \).
  - **Left Null Space (\( \text{Null}(C^T) \))**: The null space of the transpose of \( C \), i.e., the set of all vectors \( \mathbf{y} \) such that \( C^T\mathbf{y} = \mathbf{0} \).

## Problem Example

- Given \( \lambda = \mu = 1 \), find the dimension of the four fundamental spaces of a matrix \( C \in \mathcal{M}_{n \times k} \), where the \( i \)-th column is the \( i \)-th vector of \( \mathcal{C} \).
  
  - **Solution Observation**:
    - Since \( \mu \neq 0 \), \( \mathcal{C} \) forms a basis of space \( \mathbb{S} \).
    - Therefore, the dimensions of the four fundamental spaces of \( C \) are equivalent to those of another basis \( \mathcal{B} \), which spans the same vector space \( \mathbb{S} \).

## Key Arguments

- **Dimension Equivalency**:
  - If \( \mathcal{B} \) and \( \mathcal{C} \) are bases for the same space, then:
    - \( \dim(\text{Col}(C)) = \dim(\text{Row}(C)) = k \).
    - \( \dim(\text{Null}(C^T)) = \dim(\text{Null}(C)) = n - k \).

- **Reasoning**:
  - The dimensions of the column space and row space remain constant due to the properties of bases in linear algebra.
  - The dimensions of the null spaces are calculated using the rank-nullity theorem, given that matrix transposition does not affect the rank.

```

---

```markdown
# Calculus and Algebra - Study Notes

## Core Concepts and Explanations

### Vector Spaces and Fundamental Spaces of Matrices

- **Vectors and Inner Product**  
  Let 𝒱 = {𝑉₁, 𝑉₂, 𝑉₃} where:  
  𝑉₁ = \(\begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}\),  
  𝑉₂ = \(\begin{pmatrix} 4 \\ -3 \\ 2 \\ -1 \end{pmatrix}\),  
  𝑉₃ = \(\begin{pmatrix} 13 \\ 10 \\ -11 \\ 0 \end{pmatrix}\).

### Calculation

- **Inner Products**  
  To calculate the inner products of the vectors:
  - 𝑉₁ ∙ 𝑉₂ = \(\begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}^T \begin{pmatrix} 4 \\ -3 \\ 2 \\ -1 \end{pmatrix}\) = 0
  - 𝑉₂ ∙ 𝑉₃ = \(\begin{pmatrix} 4 \\ -3 \\ 2 \\ -1 \end{pmatrix}^T \begin{pmatrix} 13 \\ 10 \\ -11 \\ 0 \end{pmatrix}\) = 0
  - 𝑉₁ ∙ 𝑉₃ = \(\begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}^T \begin{pmatrix} 13 \\ 10 \\ -11 \\ 0 \end{pmatrix}\) = 0

### Definitions

- **Orthogonality**  
  A vector 𝑉₄ is orthogonal to 𝑉₁, 𝑉₂, and 𝑉₃ if its inner product with each is zero.

## Example

- **Finding an Orthogonal Vector**  
  From the vectors 𝑉₁, 𝑉₂, 𝑉₃, forming a basis of Col(𝑉), their orthogonal complement is Null(𝑉ᴛ). To find a vector 𝑉₄ that is orthogonal to all three:
  1. Consider the system \( 𝑉ᴛ𝑉₄ = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \).
  2. Perform Gaussian elimination:
  \[
  \begin{pmatrix} 
  1 & 2 & 3 & 4 \\ 
  0 & 11 & 10 & 17 \\ 
  0 & 0 & 390 & 300 
  \end{pmatrix}
  \]
  3. Solve for a non-null vector as a particular solution:
     - \( 𝑣_{4,1} = 0 \)
     - \( 𝑣_{4,2} = -\frac{11}{13}t \)
     - \( 𝑣_{4,3} = -\frac{10}{13}t \)
     - \( 𝑣_{4,4} = t \)

  Taking \( t = 13 \):
  - 𝑉₄ = \(\begin{pmatrix} 0 \\ -11 \\ -10 \\ 13 \end{pmatrix}\)
```

---

```markdown
# Calculus and Algebra Notes

## Orthonormal Basis of a Span

### Core Concepts and Definitions

- **Orthonormal Basis**: A basis where all vectors are orthogonal and of unit length.

### Problem c) Find an Orthonormal Basis, ℬ, of \( \mathbb{S} = \text{span}(\{V_1, V_2, V_3\}) \)

- Given vectors \( V_1, V_2, V_3 \) form an orthogonal basis.
- The orthonormal basis \( \mathcal{B} = \{\hat{V}_1, \hat{V}_2, \hat{V}_3\} \).

#### Formula for Orthonormal Basis
\[ 
\hat{V_i} = \frac{1}{\sqrt{c_i}}V_i 
\]
- For \(\mathcal{B}\):
  \[
  \mathcal{B} = \left\{ \frac{1}{\sqrt{30}} V_1, \frac{1}{\sqrt{30}} V_2, \frac{1}{\sqrt{390}} V_3 \right\}
  \]

### Problem d) Add Necessary Vectors to Form Orthonormal Basis of \( \mathbb{R}^4 \)

- **Additional Vector**: \( \hat{V}_4 \)
- Since \( V_4 \) is orthogonal to \( \mathcal{B} \), normalize \( V_4 \) to add:
  \[
  \hat{V}_4 = \frac{1}{\sqrt{390}} V_4 
  \]

### Problem e) Find the Projection Vector of \( U = \begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix} \) onto \(\mathbb{S}^\perp\)

#### Projection onto Orthogonal Complement
- **Orthonormal Basis of \( \mathbb{S}^\perp \)**: \( \hat{V}_4 \)
- **Projection Formula**:
  \[
  \text{Projection of } U \text{ onto } \mathbb{S}^\perp = (U \cdot \hat{V}_4) \hat{V}_4 
  \]
  
#### Calculation Steps
1. Calculate inner product:
   \[
   U \cdot \hat{V}_4 = \frac{1}{\sqrt{390}} (1, 1, 1, 1) \cdot \begin{pmatrix} 0 \\ -11 \\ -10 \\ 13 \end{pmatrix}
   \]

2. Resulting Projection:
   \[
   = -\frac{8}{390} \begin{pmatrix} 0 \\ -11 \\ -10 \\ 13 \end{pmatrix} 
   = \begin{pmatrix} 0 \\ \frac{44}{195} \\ \frac{8}{39} \\ -\frac{4}{15} \end{pmatrix}
   \]

### Key Arguments and Reasoning

- Correct identification of required additional vectors based on orthogonality.
- Application of orthogonal projection formula to determine the vector in the orthogonal complement.

#### Points and Mistakes

- Full points for correct formulation and answers.
- Deductions for numerical and conceptual errors.

---
```

---

```markdown
# Calculus and Algebra

## Problem 5 Discussion

### Function Analysis

Let \( f: \mathbb{R}^3 \to \mathbb{R} \) be defined as:

\[ f(x, y, z) = \sin(xyz) + e^{2x} - 4x^2 - 2xz + y^3 + y - z + 2025 \]

- **Domain of \( f \):**  
  \( D(f) = \mathbb{R}^3 \)  
  _Reasoning:_ Because \( f \) is composed of a sine function and a polynomial of degree 3 which can accept any real number inputs.

- **Range of \( f \):**  
  \( R(f) = \mathbb{R} \)  
  _Example:_ By evaluating \( f(0, 0, z) = 2026 - z \), which can take any real value, illustrating the line equation.

### Tangent Hyperplane and Approximations

**Calculate the tangent hyperplane of \( f \) at \( P = (0, 0, 0) \):**

- **Gradient \(\nabla f(x, y, z)\):**

  \[
  \nabla f = 
  \begin{pmatrix}
  yz \cos(xyz) + 2e^{2x} - 8x - 2z \\
  xz \cos(xyz) + 3y^2 + 1 \\
  xy \cos(xyz) - 2x - 1 
  \end{pmatrix}
  \]

- **Gradient at \( P = (0, 0, 0) \):**  
  \(\nabla f(P) = 
  \begin{pmatrix}
  2 \\
  1 \\
  -1 
  \end{pmatrix}
  \)

- **Tangent Hyperplane Expression:**

  \[
  h(x, y, z) = f(P) + \nabla f(P) \cdot 
  \begin{pmatrix}
  x \\
  y \\
  z 
  \end{pmatrix}
  \]

  \( f(P) = 2026, \) so:

  \[
  h(x, y, z) = 2026 + 2x + y - z
  \]

- **Approximate Values:**
  - \( f(0.1, 0.1, 0.1) \approx h(0.1, 0.1, 0.1) = 2026.2 \)
  - \( f(1, 1, 1) \approx h(1, 1, 1) = 2028 \)
```

---

```markdown
## Calculus and Algebra Study Notes

### Key Concepts and Formulas

- **Polynomial Approximation**:
  - The polynomial of degree 2 that best fits \( f \) around \( P \) is the second-order Taylor polynomial of \( f \) at \( P \).
  - The formula for this polynomial is:
    \[
    P_2(x, y, z) = h(x, y, z) + \frac{1}{2} (x, y, z) \cdot \mathcal{H}f(P) \cdot \begin{pmatrix} x \\ y \\ z \end{pmatrix}
    \]
    where \( h(x, y, z) \) is the tangent hyperplane of \( f \) at \( P \).

- **Hessian Matrix**:
  - The Hessian matrix \( \mathcal{H}f(x, y, z) \) is given by:
    \[
    \begin{bmatrix}
    -y^2z^2\sin(xyz) + 4e^{2x} - 8 & z\cos(xyz) - xyz^2\sin(xyz) & y\cos(xyz) - xy^2z\sin(xyz) - 2 \\
    z\cos(xyz) - xyz^2\sin(xyz) & -x^2z^2\sin(xyz) + 6y & x\cos(xyz) - x^2yz\sin(xyz) \\
    y\cos(xyz) - xy^2z\sin(xyz) - 2 & x\cos(xyz) - x^2yz\sin(xyz) & -x^2y^2\sin(xyz)
    \end{bmatrix}
    \]

- **Specific Example**:
  - For specific point \( P \), the Hessian matrix becomes:
    \[
    \mathcal{H}f(P) = \begin{bmatrix} -4 & 0 & -2 \\ 0 & 0 & 0 \\ -2 & 0 & 0 \end{bmatrix}
    \]
  - Therefore, the Taylor polynomial is:
    \[
    P_2(x, y, z) = 2026 + 2x + y - z - 2x^2 - 2xz
    \]
  - Approximation results:
    - \( f(0.1, 0.1, 0.1) \approx P_2(0.1, 0.1, 0.1) = 2026.16 \)
    - \( f(1, 1, 1) \approx P_2(1, 1, 1) = 2024 \)

### Explanation of Results

- At point \( (0.1, 0.1, 0.1) \), both approximations (linear and quadratic) are similarly accurate, with the linear being slightly better.
- At point \( (1, 1, 1) \), \( P_2 \) provides a worse approximation than the tangent hyperplane \( h \) due to the distance from \( P \), making it less reliable.

```

---

```markdown
# Core Concepts and Explanations

## Fermat's Little Theorem

Fermat's Little Theorem states that if 𝑝 is a prime number and 𝑘 is an integer such that \(1 \leq 𝑘 < 𝑝\), then \(𝑘^𝑝 \equiv 𝑘 \ (\text{mod} \ p)\). This theorem has useful applications in number theory, particularly in the realms of cryptography and algorithm design.

## Exercises

### Proving Fermat's Little Theorem

#### Part a) Prove that 𝑝 divides \(\binom{𝑝}{𝑘}\)

- **Formula**: \(\binom{𝑝}{𝑘} = \frac{𝑝!}{𝑘!(𝑝−𝑘)!}\)
- **Explanation**:
  - The denominator \(\(𝑘!(𝑝−𝑘)!\)\) consists of factors all less than 𝑝.
  - Since 𝑝 is a factor of the numerator \(𝑝!\), the fraction is an integer.
  - Hence, 𝑝 divides \(\binom{𝑝}{𝑘}\).

#### Part b) Prove \((𝑎+𝑏)^𝑝 \equiv 𝑎^𝑝 + 𝑏^𝑝 \ (\text{mod} \ 𝑝)\)

- **Formula**: \((𝑎+𝑏)^𝑝 = \sum_{𝑖=0}^{𝑝} \binom{𝑝}{𝑖} 𝑎^{𝑝−𝑖}𝑏^{𝑖}\)
- **Explanation**:
  - For \(𝑖 = 0\) and \(𝑖 = 𝑝\), terms are \(𝑎^𝑝\) and \(𝑏^𝑝\).
  - All intermediate terms in the sum have 𝑝 dividing \(\binom{𝑝}{𝑖}\) (from part a)).
  - Thus, these terms are congruent to zero modulo 𝑝.
  - Therefore: \((𝑎+𝑏)^𝑝 \equiv 𝑎^𝑝 + 𝑏^𝑝 \ (\text{mod} \ p)\).

#### Part c) Induction Proof: \(𝑘^𝑝 \equiv 𝑘 \ (\text{mod} \ 𝑝)\)

- **Base Case**: For \(𝑘=1\), \(1^𝑝 \equiv 1 \ (\text{mod} \ 𝑝)\) is true.
- **Inductive Step**:
  - Assume \(𝑘^𝑝 \equiv 𝑘 \ (\text{mod} \ 𝑝)\) for some 𝑘.
  - Show \((𝑘+1)^𝑝 \equiv (𝑘^𝑝 + 1^𝑝) \equiv 𝑘 + 1 \ (\text{mod} \ 𝑝)\) using part b).
- The induction holds, therefore proving Fermat's Little Theorem.
```

---

```markdown
## Fermat’s Little Theorem

**Statement**: If \( p \) is a prime number and \( k \in \mathbb{Z} \) is such that \( 1 \leq k \leq p-1 \), then:

\[ k^{p-1} \equiv 1 \ (\text{mod} \ p) \]

### Proof
- From part c), it is given that \( k^p = k \cdot k^{p-1} \equiv k \ (\text{mod} \ p) \).
- Therefore, there exists some \( n \in \mathbb{Z} \) such that:

  \[ k^p - k = np \]

  which simplifies to:

  \[ k(k^{p-1} - 1) = np \]

  or:

  \[ k^{p-1} - 1 = \frac{np}{k} \]

- Since \( \frac{np}{k} \in \mathbb{Z} \) because \( k^{p-1} - 1 \in \mathbb{Z} \), and \( k \nmid p \) as \( 1 \leq k \leq p-1 \) and \( p \) is prime, we have:

  \[ \frac{n}{k} = m \in \mathbb{Z} \]

  hence:

  \[ k^{p-1} - 1 = mp \]

  or equivalently:

  \[ k^{p-1} \equiv 1 \ (\text{mod} \ p) \]

**Point Allocation**: 0.4 points if the result is proven, 0 points otherwise.

## Using Fermat’s Little Theorem

### Statement

If \( p \) is a prime number and \( k \in \mathbb{Z} \) is such that \( 1 \leq k < p \), then \( k \) has an inverse modulo \( p \). In other words, there exists \( l \in \mathbb{Z} \), \( 1 \leq l < p \) such that:

\[ kl \equiv 1 \ (\text{mod} \ p) \]

### Proof

**Case**: \( p = 2 \)
- Since \( 1 \leq k \leq 2-1 \), \( k = 1 \) and clearly:

  \[ 1 \cdot 1 \equiv 1 \ (\text{mod} \ 2) \]

  Hence, the inverse of \( k = 1 \) is \( l = 1 \).

**Case**: \( p > 2 \)
- Take \( l = k^{p-2} \).
- From part d), it is known:

  \[ kl = k \cdot k^{p-2} = k^{p-1} \equiv 1 \ (\text{mod} \ p) \]

  Therefore, \( l \) is an inverse of \( k \) modulo \( p \).

**Point Allocation**: 0.4 points if the result is proven, 0 points otherwise.
```

---

## Calculus and Algebra

### Core Concepts and Explanations

Calculus and algebra form the foundational building blocks for various applications in engineering, physics, economics, and more. Understanding the principles and the interconnectivity of these disciplines is crucial.

### Definitions

- **Calculus**: A branch of mathematics that studies continuous change, encompassing differentiation and integration.
- **Algebra**: A field of mathematics dealing with symbols and the rules for manipulating those symbols.

### Formulas and Their Meaning

1. **Derivative**: 
   \[
   \frac{d}{dx} f(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}
   \]
   The derivative represents the rate of change of the function \(f(x)\) with respect to \(x\).

2. **Integral**: 
   \[
   \int f(x) \, dx
   \]
   The integral computes the accumulation of quantities, which can be visualized as the area under the curve of the function \(f(x)\).

3. **Quadratic Formula**: 
   \[
   x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
   \]
   Solves the quadratic equation \(ax^2 + bx + c = 0\).

### Examples

- **Derivative Example**: To find the derivative of \(f(x) = x^2\), apply the power rule:
  \[
  \frac{d}{dx} x^2 = 2x
  \]
  This indicates that the slope of the tangent to any point on \(y = x^2\) is \(2x\).

- **Integral Example**: The integral of \(f(x) = x^2\) from \(0\) to \(1\) is:
  \[
  \int_0^1 x^2 \, dx = \left[ \frac{x^3}{3} \right]_0^1 = \frac{1}{3}
  \]
  This represents the area under the curve from \(x = 0\) to \(x = 1\).

### Key Arguments or Reasoning

Understanding the relationship between derivatives and integrals, as described by the Fundamental Theorem of Calculus, is vital. It bridges the concept of an integral as an accumulation function with the concept of a derivative as a rate of change. The theorem states:

- If \(f\) is continuous on \([a, b]\), and \(F\) is the antiderivative of \(f\) on \([a, b]\), then:
  \[
  \int_a^b f(x) \, dx = F(b) - F(a)
  \]
