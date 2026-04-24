# 2025 - 2026 Calculus and Algebra BBAI Syllabus

```markdown
# Calculus & Algebra Study Notes

## Core Concepts and Explanations

### Calculus
- **Definition:** Calculus is a branch of mathematics that deals with the study of rates of change and quantities under the accumulation process.
- **Core Topics:**
  - **Derivatives:** Measure the rate at which a quantity changes.
  - **Integrals:** Represent accumulation of quantities, such as areas under a curve.
  
### Algebra
- **Definition:** Algebra involves the study of symbols and rules for manipulating those symbols.
- **Core Topics:**
  - **Equations and Inequalities:** Mathematical statements asserting equality/inequality.
  - **Functions:** Relationships between two sets that associate each element of the first set to exactly one element of the second set.

## Definitions

- **Function:** A relationship that uniquely assigns an element from one set to another set.
- **Derivative:** A measure of how a function changes as its input changes.
- **Integral:** A fundamental concept of calculus that involves the area under a curve.

## Formulas and Their Meaning

### Derivatives
- **Formula:** \( f'(x) = \lim_{{h \to 0}} \frac{{f(x+h) - f(x)}}{h} \)
  - **Meaning:** The derivative of \( f \) at \( x \) is the limit of the average rate of change of the function as the interval \( h \) approaches zero.

### Integrals
- **Formula:** \( \int_a^b f(x) \, dx \)
  - **Meaning:** Represents the accumulation of \( f(x) \) over the interval \([a, b]\).

## Examples

### Derivative Example
- Find \( f'(x) \) for \( f(x) = x^2 \):
  - Using the formula: \( f'(x) = 2x \)
  - Interpretation: The rate of change of \( f(x) = x^2 \) is proportional to \( x \).

### Integral Example
- Compute \( \int_0^1 x^2 \, dx \):
  - Result: \( \frac{1}{3} \)
  - Interpretation: The area under \( f(x) = x^2 \) from 0 to 1 is \( \frac{1}{3} \).

## Key Arguments or Reasoning

- **Why Study Calculus and Algebra?**
  - Provides foundational tools for modeling and solving real-world problems.
  - Essential for understanding changes within economic systems, fundamental for business analytics.

- **Reasoning Behind Derivatives and Integrals:**
  - Derivatives help in understanding instantaneous rates of change, crucial for dynamic business environments.
  - Integrals aid in cumulative calculations, important for total cost, profit, and more in business contexts.
```

---

```markdown
# Study Notes

## Core Concepts

### Unit 1: Discrete Mathematics
- **Core Areas**: Logic, Set Theory, Number Theory, Combinatorics, Graph Theory.
- **Definitions**:
  - **Set**: A collection of distinct objects.
  - **Graph**: A set of vertices connected by edges.
- **Key Concepts**:
  - **Boolean Algebra**: Operations on binary variables, foundations for digital circuit design.
  - **Combinatorial Analysis**: Techniques for counting, crucial in probability.

### Unit 2: Foundations of Mathematical Thinking
- **Purpose**: Develop logical reasoning and problem-solving skills.
- **Key Topics**:
  - **Mathematical Proofs**: Direct, contradiction, induction.
  - **Critical Thinking**: Analyzing and constructing arguments.

### Unit 3: Linear Algebra
- **Definitions**:
  - **Vector Space**: A collection of vectors that can be scaled and added together.
  - **Matrix**: A rectangular array of numbers arranged in rows and columns.
- **Formulas and Concepts**:
  - **Matrix Multiplication**: \(AB = C\), associativity holds.
  - **Eigenvalues and Eigenvectors**: \(Av = \lambda v\), characterize linear transformations.
- **Applications**: Used in system of equations, computer graphics, and more.

### Unit 4: Introduction to Multivariable Calculus
- **Core Concepts**:
  - **Functions of Several Variables**: Concepts of limits, continuity, and differentiability.
  - **Partial Derivatives**: Derivative of a function with respect to one variable while keeping others constant.
- **Examples**:
  - Optimizing functions in multiple variables.
  - Multivariate chain rule applications.

## Key Arguments or Reasoning
- The abstraction and generalization capabilities in discrete mathematics form the backbone of computer science and many algorithmic processes.
- Mathematical thinking is not solely about performing calculations but involves constructing coherent arguments and solving complex problems.

## Formulas

### Combinatorial Formulas
- **Permutation**: \(P(n, r) = \frac{n!}{(n-r)!}\)
- **Combination**: \(C(n, r) = \frac{n!}{r!(n-r)!}\)

### Linear Algebra Formulas
- **Determinant**: \(\det(A)\), a scalar representing the volume scaling factor of the transformation.
- **Inverse of a Matrix**: \(A^{-1}\) such that \(AA^{-1} = I\), where \(I\) is the identity matrix.

## Examples

### Linear Algebra
- Solving simultaneous equations using matrices and Gaussian elimination.
- Application of eigenvectors in stability analysis of differential equations.

### Multivariable Calculus
- Finding the maximum profit by optimizing a profit function depending on various market factors.

---

End of study notes.
```

---

```markdown
# 1. Introduction and Course Description

Mathematics is an essential tool to analyze information both quantitatively and qualitatively. It is crucial for creating, assessing, and interpreting models that explain our world and develop structured reasoning processes.

In today's digital age, quantitative data management and analysis are necessary for any business field. Strong abstract reasoning is needed to develop and apply theoretical models and tools.

Calculus and Algebra are foundational for logical and abstract thinking and form the language used by Machine Learning algorithms. It is important for students in the BBAI to be fluent in these subjects.

The Calculus and Algebra course enhances Mathematical reasoning, building on concepts and procedures learned previously. It equips students to address new conditions needing mathematical methods. This involves not just following formulas but understanding the steps to solve new problems.

Students will:
- Analyze situations logically.
- Critically assess practical usefulness of Mathematical results.
- Connect results to applications in Economics and Statistics.
- Discuss practical applications and their theoretical background.

The course aims to understand when, why, and how Calculus and Algebra work.

# Prerequisites

Students must have a strong Mathematics background, particularly in:

1. **Basic Set Theory**: Intersection, union, and complementary.
2. **Equations and Inequalities**: Definition, resolution, and geometric interpretation.
3. **Functions of One Variable**: Definition, domain, range, graph of basic functions.
4. **Limit of a Function**: Concept, basic calculation, and geometric interpretation.
5. **Continuity Function**: Definition, calculation, and geometric interpretation.
6. **Differentiability of a Function**: Definition, calculation, and geometric interpretation.
7. **Integration of Functions on One Variable**: Definition, calculation, and geometric interpretation.
```

---

```markdown
## Calculus & Algebra Syllabus 2025 – 2026

### 2. Learning Objectives and Competencies

This course contributes to the following core learning outcomes of the BBAI Program regarding Knowledge (RAK), Skills (RAS), and Competences (RAC):

#### Knowledge (RAK)
- **RAK3**: Define main concepts and methods of Data Science and Programming to extract and manage information from data.
- **RAK4**: Determine Mathematical and Statistical methods for describing a specific context.
- **RAK5**: Describe algorithmic techniques and their main features.
- **RAK20**: Identify concepts and methods of Artificial Intelligence for designing solutions to Business problems.

#### Skills (RAS)
- **RAS7**: Use concepts from Mathematics, Statistics, Artificial Intelligence, and Computing to build data-based models.
- **RAS8**: Engage with diverse and interdisciplinary teams for inclusive perspective development; respect gender equality and nondiscrimination principles.
- **RAS10**: Analyze personal capacities, strengths, and weaknesses for continuous learning strategies.
- **RAS11**: Examine different parts of a problem to design solutions.
- **RAS12**: Seek new opportunities for job improvement.
- **RAS14**: Synthesize information for developing justifications and recommendations, based on problem analysis.
- **RAS15**: Interpret the impact of business decisions on sustainability.

#### Competences (RAC)
- **RAC18**: Spread information effectively.
- **RAC19**: Facilitate cooperation to achieve team objectives.
```

---

```markdown
# Calculus & Algebra Study Notes

## Learning Objectives

- **Mathematical Language Proficiency**
  - Recognize and use mathematical language fluently in appropriate situations.
  - Reference: (RAK3, RAK5, RAK20, RAS7, RAC18)

- **Communication Skills**
  - Communicate results and underlying justifications orally and in writing in a mathematically meaningful way.
  - Reference: (RAK3, RAK5, RAS7, RAS10, RAS14, RAC18)

- **Analytic Thinking and Reasoning**
  - Prove statements, propositions, and theorems.
  - Reference: (RAK3, RAK4, RAK5, RAK20, RAS11, RAS12, RAS14, RAS15, RAC18)

- **Geometric Interpretations**
  - Find suitable geometric interpretations of problems and solutions.
  - Reference: (RAK4, RAS7, RAS10, RAS11, RAS12, RAS14, RAC18)

- **Problem Solving**
  - Face new problems and identify the right tools for a well-founded solution.
  - Reference: (RAK4, RAK20, RAS7, RAS10, RAS11, RAS12)

- **Ethical Application**
  - Apply concepts and techniques in an ethical manner.
  - Reference: (RAS8, RAS15, RAC19)

## Course Format and Methodology

- **Structure**
  - The course includes 4 units with several topics per unit.
  - Students acquire underlying concepts through off-class work, lecture sessions, and practice sessions.

### Off-class Work

- **Time Commitment**
  - It is expected that students spend at least twice the amount of time on off-class work compared to in-class sessions.

- **Concept Mastery**
  - Students should work on theoretical concepts before and after each session until fully mastered.

- **Sequential Learning**
  - Topics and units are designed sequentially, requiring a strong grasp of previous material to progress.

```

---

```markdown
# Lecture Sessions

- **Attendance Requirement**: Mandatory attendance is required for lecture sessions unless absence is justified by BBAI Program Management.
  
- **Purpose**: Lectures are meant to clarify doubts and discuss issues related to each topic. Active participation is encouraged for better understanding.

- **Preparation**: Students should come prepared, having done prior work, as lectures build on off-class work. They are not a repetition of materials.

- **Duration**: Each session lasts 60 minutes.

# Practice Sessions

- **Attendance Requirement**: Mandatory attendance is required, with absence needing justification from BBAI Program Management.

- **Structure**: Classes are divided into three groups for small team work to deepen topic understanding. Sessions involve guided exercises to explore new theoretical skills.

- **Objective**: Allows students to assess understanding and discuss issues with teammates and professors. 

- **Assessment**: Periodic assessments of progress, which may include:
  - Solving problems using pen & paper.
  - Solving problems with mathematical software.
  - Theoretical questions to develop/prove.

- **Timing**: Practice sessions follow a lecture, with a 10-minute break, lasting 80 minutes.

# Tutoring Sessions

- **Online Support**: Additional online tutoring available to address student questions and issues encountered in the course.
```

---

```markdown
## 4. Course Contents

### Unit 1: Discrete Mathematics

This unit will be learnt by students through off-class work and tutoring sessions for specific doubts.

**Topics:**

- **Modular Arithmetic**:
  - Integer numbers
  - Prime numbers
  - GCD and Euclid's Algorithm
  - Modular Arithmetic

- **Introduction to Cryptography**:
  - Basics of Cryptography
  - Private key Cryptography
  - Public key Cryptography
  - RSA algorithm

### Unit 2: Foundations of Mathematical Thinking

Recaps basic concepts and procedures for the course.

**Topics:**

- **Basic Topology in \(\mathbb{R}^n\)**:
  - Open, closed, bounded, and compact sets
  - Ball of radius \(r\)

- **Proofs**:
  - Basic definitions and rules of logic
  - Basic Mathematical Proofs

- **Geometry**:
  - Definition of Point, Line, Plane, and Hyperplane in \(\mathbb{R}^n\)
  - Trigonometric functions

### Unit 3: Linear Algebra

One of the main units of the course.

**Topics:**

- **Introduction to Matrices**:
  - Recap of basic definitions
  - Systems of equations
  - Gaussian elimination
  - Geometric interpretation
  - Linear maps and matrix of a linear map
  - Kernel and Image of a linear map

- **Matrix Diagonalization and Inner Products**:
  - Eigenvalues & Eigenvectors
  - Diagonalization
  - Dot product and Norm
  - Orthonormal bases
  - Eigenvectors and orthonormal bases
  - Quadratic forms: definition and classification rules
  - Geometric interpretation: quadratic forms in \(\mathbb{R}^3\)
```

---

```markdown
### Unit 4: Introduction to Multivariable Calculus

This unit covers key concepts in multivariable calculus, including:

#### Functions on ℝⁿ
- **Recap of Functions on One Variable**: Revisiting limits and L'Hôpital's rule.
- **Limits in ℝⁿ**: Definition, continuity, and application of the Epsilon-Delta approach.
- **Level Curves and Geometric Interpretation**: Visualization and analysis of functions.
- **Differentiation**:
  - Partial derivatives
  - Gradient vector
  - Hessian matrix
  - Directional derivatives

#### Unconstrained Optimization
- **Recap on One-Variable Functions**: Review of concepts.
- **Optimization of n-Variable Functions**: Techniques include:
  - Taylor approximations
  - Quadratic forms
  - Geometric interpretation

### 5. Assessment

- Students are evaluated on their understanding of concepts and mathematical notation.
- Both individual and team activities are considered in assessment.

#### Final Exam (FE)

- **Grading Scale**: 0 to 10
- **Minimum Average Grade Requirement**: 4 out of 10 on the final exam to pass.
- **Attendance Requirement**: Must attend at least 80% of classes.

**Note**: The exam will significantly impact the final course grade, requiring preparation and understanding of all topics covered.
```

---

```markdown
# Study Notes: Calculus & Algebra

## Final Exam Attendance
- **Attendance Requirement**: Students who are absent for more than 50% of class sessions cannot take the final exam. If absences are justified by Program Management, restrictions might apply.
- **Non-participation Grade**: If attendance requirement is not met, the course grade will be marked as NP (No Pass).
- **Retaking Course**: Students retaking the course without attending new classes will take the final exam, and their grade will be determined by that exam performance.
- **Formula Sheet**: One handwritten page allowed during the final exam.

## Oral Exam (OE)
- **Date**: October 15th, 9:00 to 14:00
- **Content**: Focuses on Unit 1, includes theoretical questions and exercises.
- **Grading**: Score between 0 and 10 points, based on clarity and correctness.
- **Preparation**: Practice sessions will include oral questions assessed out of 1 point. These scores will contribute to the OE grade.

## Class Participation and Teamwork (CP)
- **Grading**: Out of 10 points, determined by Practice sessions professor.
- **Evaluation Criteria**:
  - Class participation
  - Ethical use of electronics
  - Punctuality
  - Team interaction
  - Willingness to learn by doing

### Note:
- The evaluation criteria are listed alphabetically, with no specific order of importance implied.
```

---

```markdown
# Individual Assessment (IA)

- **Structure:** At the end of some practice sessions, students will tackle a problem related to current or past topics. Mathematical software may be necessary.
- **Duration & Grading:** Each IA is approximately 10 minutes, graded between 0-3 points. Exceptional performance can score up to 3.5 points.
- **Units:** Two IAs will occur in Units 2, 3, and 4, with only the best result being counted.
- **Absences:** Missing a session results in 0 points, regardless of justification.
- **Final Calculation:** Best IA grades averaged and converted to a 0-10 scale.

# Written Exercises (WE)

- **Structure:** Post-practice, teams submit their work. Each member receives a grade out of 10.
- **Responsibility & Extra Points:** The student responsible for submission can earn an extra -1 to +1 point based on the justification and clarity.
- **Final Calculation:** Average of all WE grades computed.

# Course Grade

- **Formula:** Course grade \( G \) is calculated using:

  \[
  G = 
  \begin{cases} 
  \frac{FE}{\text{MAX}(0.85FE + 0.15CP , 0.4FE + 0.20E + 0.15(CP + IA) + 0.10WE)} & \text{if } FE < 4 \\
  FE & \text{if } FE \geq 4 
  \end{cases}
  \]

- **Pass Requirement:** \( G \) must be ≥ 5 out of 10 to pass.
- **Distinction:** Students with \( G \geq 10 \) are candidates for honors.

- **Note:** Evaluation considers additional course or program-level policies.
```

---

```markdown
## Retake Exam (RE)

- Students with a course grade, **G**, less than 5 out of 10 have one last opportunity to retake a final exam in January 2026.
- The final grade on the RE must be ≥ 4 points.
- The new grade **G** will be calculated by substituting **FE** (Final Exam) with **RE** (Retake Exam).
  
  - To pass, the new **G** must be ≥ 5 out of 10.
  - Not attending results in a grade of NP ("Not Presented").

- **Retake Exam Allowance**:
  - Students can bring a handwritten, one-page formula sheet.

## Attendance and Etiquette

- **Arrival Time**: 
  - Be in class about 5 minutes before the start to register attendance.
  - Arriving 5 minutes or more late is marked as "Late" (counts as 0.25 of an unjustified absence).
  - Arriving 15 minutes or more late is marked as "Absent" (counts as an unjustified absence).

- **Classroom Behavior**:
  - Behaviors leading to immediate expulsion and attendance marked as "Absent":
    - Using electronic devices unless specified by Teaching staff.
    - Disruptively hindering session flow (e.g., talking, leaving without permission, or eating).
    - Using headphones or earphones.

  - General inappropriate behavior as judged by Teaching staff will result in disciplinary action.
```

---

```markdown
## Faculty Leading the Course

### Francesc Rossell, Coordinator of the Course
- **Background**: Graduated in Mathematics at UPC.
- **Interests**: Passion for Maths & Statistics extends to:
  - Finance
  - Business Administration
  - Teaching (holds a Masters’ degree)
  - Coaching (Professional Certified Coach and member of the International Coach Federation)

#### Teaching and Projects
- **Expertise**:
  - Teaching Mathematics
  - Managing projects in Risk Management and Machine Learning
- **Additional Roles**:
  - Coordinating Capstone Projects for MSc in Business Analytics
  - Managing Business Development Projects of the Executive MIBA
  - Manager of BMST

#### Hobbies
- **Writing**: Author of a Spanish book available at [https://shackletonbooks.com/inicio/325-el-infinito.html](https://shackletonbooks.com/inicio/325-el-infinito.html)
- **Running**: Believes “Best decisions can come in the midst of a Marathon”.

### Nil Agell, Practice Professor
- **Education**: BS in Mathematical Engineering in Data Science (UPF).
- **Career Focus**: Advanced analysis and decision-making modeling.
- **Qualifications**:
  - Master's in Big Data and Artificial Intelligence (Completed in 2024)
  - Specialized in high-performance sports contexts using machine learning.

#### Professional Experience
- **Former Data Analyst**: Worked in an electronic invoicing company with:
  - Financial control
  - Marketing department optimization
- **Current Research**: Since 2023, at ESADE D3 (Institute for Data-Driven Decisions):
  - Aplicación de modelos de red para representar y analizar fenómenos complejos, enfocándose en el estudio del fútbol.

#### Contributions
- Development of analytical models for understanding collective dynamics in sports.
- **Teaching**: Started in 2024, focus on Applied Maths and Statistics in the BBA program.

```

---

```markdown
## Study Notes on Calculus & Algebra

### 1. Discrete Mathematics

- **Modular Arithmetic**:  
  - Off-class work focused on understanding modular systems, often used in cryptography and computer science.
  - **Key Concept**: If \( a \equiv b \pmod{n} \), then \( a \) and \( b \) have the same remainder when divided by \( n \).

- **Introduction to Cryptography**:  
  - Off-class work covering the basics of secure communication.
  - **Key Idea**: The use of algorithms and keys to protect data.

### 2. Foundations of Mathematical Thinking

- **Topology**:  
  - Initial course introduction examining properties of space that are preserved under continuous transformations.
  - **Basic Notion**: Closed and open sets in a topological space.

- **Proofs and Geometry**:  
  - Focus on constructing logical arguments and understanding geometric properties.
  - **Example**: Prove the Pythagorean theorem using algebraic methods.

### 3. Linear Algebra

- **Introduction to Matrices**:  
  - Understanding matrix notation and operations such as addition, multiplication, and finding inverses.

- **Matrix Diagonalization and Inner Products**:  
  - Study of eigenvalues and eigenvectors to simplify matrix operations.
  - **Formula**: If \( A \) is a diagonalizable matrix, \( A = PDP^{-1} \).

- **Vector Spaces**:  
  - Understanding the structure and properties of vector spaces.
  - **Key Example**: \( \mathbb{R}^n \) is a vector space with standard basis vectors.

### 4. Introduction to Multivariable Calculus

- **Functions on \( \mathbb{R}^n \)**:  
  - Focus on functions that map \( n \)-dimensional space into the real numbers.
  - **Basic Concept**: Continuity and differentiability in higher dimensions.

- **Unconstrained Optimization**:  
  - Techniques for finding maxima and minima of functions.
  - **Key Method**: Using gradients and Hessians to analyze critical points.

### Assessments

- **Oral Exam**: Unit 1 content, focusing on basic discrete mathematics concepts and introductory proofs.
- **Final Exam**: Comprehensive covering Units 1 to 4, integrating all core concepts discussed in class.
```

---

```markdown
# ESADE Honor Code

**Quote:**
"I will not lie, cheat or steal to gain an academic advantage. I will respect all ESADE students, faculty and staff with my words and deeds."

## Violations of the ESADE BBAI Honor Code

### Lying
- **Definition:** Knowingly communicating an untruth for unfair academic/employment advantage.

### Cheating
- **Definition:** Involves actions such as:
  - Using unauthorized materials to complete assignments.
  - Copying another’s work.
  - Unauthorized sharing of materials or information (e.g., proprietary course info).
  - Plagiarism.
  - Unauthorized communication between students during exams.
  - Use of notes, books, computers, calculators, or other written material during exams unless approved by the instructor.

### Stealing
- **Definition:** Taking property of another member of the ESADE community without permission, defacing/vandalizing ESADE property, or misusing resources.

### Disrespecting Others and Showing Unprofessional Conduct
- **Definition:** Includes disrespectful treatment of ESADE students, staff, faculty, and external contacts without politeness and cordiality, using abusive language or physical violence.

### Obligations and Governance
- **Moral Obligation:** Students must inform others of their violation of the Honor Code.
- **Community Duty:** Adherence to the Code is required both on-campus and off-campus.
- Violations managed by BBAI Program Management with disciplinary rights.

**Note:** Infractions against the Program’s Rules and Regulations may also breach the Honor Code.

```
