# S5-DigitalCircuits

```markdown
# Computing Foundations: Digital Circuits

## Core Concepts and Explanations

### Digital Circuits
Digital circuits are the building blocks of digital electronics, which use discrete signal levels to represent information. They are fundamental in designing devices like computers, smartphones, and digital watches.

### Definitions

- **Digital Signal**: A type of signal where data is represented by a series of separate values. In digital circuits, these are typically binary numbers (0s and 1s).

- **Logic Gates**: The basic building blocks of digital circuits. Each gate performs a basic function necessary for digital computation, such as AND, OR, NOT, NAND, NOR, XOR, and XNOR.

### Formulas and Their Meaning

- **Boolean Algebra**: A mathematical notation for expressing two-valued logic. It is used to simplify and analyze the operation of digital circuits.

    - **AND operation**: \( A \cdot B \)
    - **OR operation**: \( A + B \)
    - **NOT operation**: \( \overline{A} \)

### Examples

- **Example of a Simple Circuit**: 
  - A digital circuit that uses an AND gate to control a bulb: The bulb lights up (output = 1) only when both switches A and B are closed (inputs are 1). 

  ```text
        A ----|     |----- Output (Bulb)
             | AND |
        B ----|     |----- 
  ```

## Key Arguments or Reasoning

- **Why Use Digital Circuits**: They are less susceptible to noise, more reliable in processing, storing, and transmitting data, and can be easily replicated, scaled, and integrated into larger systems.

## Detailed Descriptions of Graphs, Charts, or Diagrams

No specific graphs, charts, or diagrams to detail in this segment.

```

---

```markdown
## Previously

### Boolean Algebra

- **Mathematical foundation for manipulating logical variables** using logical operators
- **Logical variables** take two values: true/false or 1/0
- **Logical operators** are applied to logical variables and result in logical variables
- Basic operators are **AND, OR, NOT**
- **All logical functions can be expressed using basic operators**
- **De Morgan’s laws** → any logical function can be written using only:
  - AND + NOT
  - OR + NOT
```

---

```markdown
# Hardware Foundations – From Theory to Technology

- **Transistors**: 
  - Tiny electronic devices capable of representing two states and switching between them.
  - They are the **fundamental hardware elements**.

- **Logic Gates**:
  - Built from **transistors** and serve as an abstraction layer over these low-level devices.
  - Used to physically implement **Boolean operators** (AND, OR, NOT).

- **Functionally Complete Gate Sets**:
  - Examples: {AND, NOT}, {OR, NOT}, {NAND}, {NOR}.
  - **Any Boolean function** can be built using only one of these sets.

- **Boolean Operations Representations**:
  - **Logical expressions/algebraic functions**
  - **Truth tables**
  - **Circuits**
```

---

```markdown
# From Logic Gates to Digital Circuits

- **Gates** are the **building blocks** of modern digital electronics devices.

- With any **functionally complete set of gates**, we can build any **combinational logic circuit**.

  - A **combinational circuit** consists of:
    - **n input wires** (binary inputs)
    - **gates** connected by wires
    - **m output wires** (binary outputs)
  
  - A combinational circuit can be defined in three ways:
  
    - **Boolean equation**: Each output signal is expressed as a Boolean function of its input signals.
    - **Truth table**: `2^n` possible combinations of inputs with their corresponding output.
    - **Graphical symbols**: Represent the interconnected layout of gates.

- Once a **circuit** is designed, it can be viewed as an **abstraction** that implements some **logic**, mapping inputs to outputs.
```

---

```markdown
# Design of Circuits

1. **Build a truth table with the desired logic**
   - A truth table represents the function of logic gates by listing all possible input combinations and their corresponding output.

2. **Construct the Boolean function represented by the truth table**
   - **There are different alternative functions:**
     - Using simple Boolean operators
     - Using specific combinations of NOT, AND, and OR gates – **Sum of Products (SOP)**
       - SOP format involves OR'ing together multiple AND'ed variables.
     - Using specific combinations of NOT, AND, and OR gates – **Product of Sums (POS)**
       - POS format involves AND'ing together multiple OR'ed variables.
     - Using a universal gate type, NAND or NOR
       - NAND and NOR gates are universal gates and can be used to construct any other gate.

3. **Convert the expression to circuit design using wires and gates**
   - Circuit design entails creating a physical circuit that implements the derived Boolean expression using electrical components.
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Step 1: Build a Truth Table with the Desired Logic

| A | B | Output |
|---|---|--------|
| 0 | 0 |   1    |
| 0 | 1 |   0    |
| 1 | 0 |   0    |
| 1 | 1 |   1    |

### Explanation

- **Purpose**: The circuit is designed to compare two bits and determine if they are equal.
- **Truth Table**: 
  - When both bits A and B are `0`, the output is `1` (indicating equality).
  - When both bits A and B are `1`, the output is `1` (indicating equality).
  - When the bits are different, the output is `0` (indicating inequality).

### Key Concepts

- The circuit essentially acts as an equality comparator.
- The output is high (`1`) only when the inputs are equal.

### Circuit Logic

- This functionality can be implemented using basic logic gates:
  - **XNOR Gate**: A common implementation, as the XNOR gate directly outputs `1` when both inputs are the same.
```

---

```markdown
# Design of a Circuit That Compares Two Bits for Equality

## Steps to Design the Circuit:

1. **Build a truth table with the desired logic**
   
2. **Construct the Boolean function represented by the truth table**
   - There are different alternative functions, such as:
     - Using simple Boolean operators

## Truth Table

| A | B | Output |
|---|---|--------|
| 0 | 0 |   1    |
| 0 | 1 |   0    |
| 1 | 0 |   0    |
| 1 | 1 |   1    |

- The output does not correspond to any of the basic Boolean operations: **NOT, AND, OR, NAND, NOR, XOR**
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Steps to Design

1. **Build a Truth Table with the Desired Logic**
   - A truth table displays all possible inputs and the corresponding output for a logic circuit.

2. **Construct the Boolean Function Represented by the Truth Table**
   - Various functions can be formed using Boolean algebra.

### Truth Table for Equality

| A | B | Output |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 1      |

- The output is `1` when both bits are equal, i.e., `(A = B)`.

## Sum of Products (SOP) Procedure

- Construct the algebraic logic function by combining inputs that result in an output of `1`.

### SOP Function for Equality

- Use combinations of NOT, AND, and OR gates.

#### Expression
- **f(A, B)**: \(\overline{A} \cdot \overline{B} + A \cdot B\)
  - The function outputs `1` when:

    - **NOT(A) AND NOT(B)**: Both inputs are `0`.
    - **A AND B**: Both inputs are `1`.

- This represents the logical conditions:

  - The Boolean function outputs `1` when `NOT(A) AND NOT(B) OR when A AND B`.
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Steps for Design

1. **Build a Truth Table** with the desired logic.

   | A | B | Output |
   |---|---|--------|
   | 0 | 0 | 1      |
   | 0 | 1 | 0      |
   | 1 | 0 | 0      |
   | 1 | 1 | 1      |

2. **Construct the Boolean Function** represented by the truth table.
   - **Sum of Products (SOP) Procedure**: Create an expression using specific combinations of NOT, AND, and OR gates.
   
   ### Boolean Function:
   \[
   f(A, B) = \overline{A} \cdot \overline{B} + A \cdot B
   \]

3. **Convert the Expression to Circuit Design** using wires and gates.

   - **Explanation of Circuit Design**:
     - Use NOT gates to invert inputs A and B.
     - Use AND gates to combine the inverted inputs and direct inputs.
     - Use an OR gate to combine the outputs of the AND gates, generating the final output.

   ![Circuit Diagram](circuit-diagram-placeholder)

   - *The circuit consists of*: 
     - Two NOT gates for negating inputs.
     - Two AND gates for product terms.
     - One OR gate for the sum of products.

```

---

```markdown
## Design of a Circuit that Compares Two Bits for Equality

### Steps to Design the Circuit:

1. **Build a Truth Table**: 
   - Construct a truth table with the desired logic.

   | A | B | Output |
   |---|---|--------|
   | 0 | 0 |   1    |
   | 0 | 1 |   0    |
   | 1 | 0 |   0    |
   | 1 | 1 |   1    |

2. **Construct the Boolean Function**:
   - Represent the logic defined in the truth table as a Boolean function.
   - Alternative functions can be derived using specific combinations of gates.
   - **Sum of Products (SOP) Procedure**:
     - The Boolean function for equality comparison is: 
       \[
       f(A, B) = \overline{A} \cdot \overline{B} + A \cdot B
       \]
     - This function outputs `1` when both inputs are equal, i.e., (A=0, B=0) or (A=1, B=1).

3. **Convert Expression to Circuit Design**:
   - Translate the Boolean expression into a circuit design using wires and logic gates.
   - The design utilizes NOT, AND, and OR gates to achieve the desired output.

   ![Diagram of 1-bit Comparator Circuit with inputs A and B and an Output](insert-diagram-here)

### Diagram Explanation:

- **1-bit Comparator Circuit**:
  - The circuit compares two single-bit inputs (`A` and `B`).
  - The output is `1` when `A` is equal to `B` (either both are `0` or both are `1`).
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Steps to Design the Circuit:

1. **Build a Truth Table with the Desired Logic**

2. **Construct the Boolean Function Represented by the Truth Table**
   - There are different alternative functions:
     - Using specific combinations of NOT, AND, and OR gates through the **Product of Sums (POS) procedure**

## Truth Table for Two-Bit Comparison

| A | B | Output |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 1      |

## Product of Sums (POS) Procedure:

- Construct the algebraic logic function by negating all combinations of inputs that cause the output to be 0.

## Boolean Function 

- **Formula:**
  \[
  f(A, B) = (\overline{A} + B) \cdot (A + \overline{B})
  \]

- **Explanation:**
  - The Boolean function outputs 1 when:
    - NOT(NOT(A) AND B) 
    - AND 
    - NOT(A AND NOT (B))

### Detailed Explanation:
- The POS procedure specifically targets input combinations that result in a zero output and negates these to create the desired Boolean function outputting 1.

- For the given truth table, the output is 1 when both bits (A and B) are equal, which leads to the simplified Boolean expression through POS as shown above.
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Steps for Designing the Circuit

1. **Build a Truth Table**  
   - Define the logic for comparison:
     - **A = 0, B = 0:** Output = 1
     - **A = 0, B = 1:** Output = 0
     - **A = 1, B = 0:** Output = 0
     - **A = 1, B = 1:** Output = 1

2. **Construct the Boolean Function**
   - Represented by the truth table.
   - Different alternative functions are possible:
     - Use specific combinations of NOT, AND, and OR gates.
     - Apply the Product of Sums (POS) procedure.

3. **Convert the Expression to Circuit Design**
   - Use wires and gates to implement the logic.

## Truth Table

| A | B | Output |
|---|---|--------|
| 0 | 0 | 1      |
| 0 | 1 | 0      |
| 1 | 0 | 0      |
| 1 | 1 | 1      |

## Boolean Function

- Using De Morgan’s law:
  \[
  f(A, B) = \overline{A} \cdot \overline{B} + A \cdot B = (A + \overline{B}) \cdot (\overline{A} + B)
  \]

- Explanation:
  - The function evaluates equality by checking if both inputs are the same.
  - This involves comparing conditions where both A and B are zero, or both are one.
```

---

```markdown
# Design of a Circuit That Compares Two Bits for Equality

## Steps to Design the Circuit

1. **Build a Truth Table**
   - Define the desired logic outputs based on input combinations.

   | A | B | Output |
   |---|---|--------|
   | 0 | 0 |   1    |
   | 0 | 1 |   0    |
   | 1 | 0 |   0    |
   | 1 | 1 |   1    |

2. **Construct the Boolean Function**
   - Represent the truth table using Boolean expressions.
   - Explore different function alternatives:
     - Use specific combinations of NOT, AND, and OR gates.
     - Apply the Product of Sums (POS) procedure.

   - **Boolean Expression Using POS:**

     \[
     f(A, B) = \bar{A} \cdot \bar{B} + A \cdot B
     \]

   - **Rewriting Using De Morgan's Law:**

     \[
     f(A, B) = (\bar{A} + B) \cdot (A + \bar{B})
     \]

3. **Convert to Circuit Design**
   - Use wires and logic gates to realize the Boolean expression.

   - **Circuit Diagram:**
     - Inputs: A, B
     - NOT gates used to find complements: \(\bar{A}\) and \(\bar{B}\)
     - OR gates combine inputs and inverted inputs.
     - The final AND gate combines results from OR gates to produce the output.

   ![Logic Circuit Diagram](image)

## Key Concepts

- **Truth Table:** A tabular representation of all possible input combinations and their corresponding output.

- **Boolean Function:** A mathematical expression using logical operations (AND, OR, NOT) representing the truth table behavior.

- **De Morgan's Law:** A transformation rule which states:
  - \(\overline{A \cdot B} = \bar{A} + \bar{B}\)
  - \(\overline{A + B} = \bar{A} \cdot \bar{B}\)

- **Product of Sums (POS):** A method of simplifying Boolean expressions where each term is an OR operation, and the terms are combined by AND.

## Example Application

- This design example illustrates how to create a logic circuit that checks for the equality of two bits (A and B).
- If A equals B, the output is 1; otherwise, the output is 0.
```

---

```markdown
# Design of a Circuit that Compares Two Bits for Equality

## Steps:

1. **Build a Truth Table** with the desired logic.

   | A | B | Output |
   |---|---|--------|
   | 0 | 0 | 1      |
   | 0 | 1 | 0      |
   | 1 | 0 | 0      |
   | 1 | 1 | 1      |

2. **Construct the Boolean Function** represented by the truth table.

   - There are different alternative functions:
     - Using specific combinations of NOT, AND, and OR gates:
       - **Product of Sums (POS) Procedure**

   - Boolean Function:

     - \( f(A, B) = \overline{A} \cdot \overline{B} + A \cdot B \)
     - Applying De Morgan's Law:
       - \( = (A + \overline{B}) \cdot (\overline{A} + B) \)

3. **Convert the Expression to Circuit Design** using wires and gates.

   - **Diagram Description**:
     - Input Wires: A, B
     - Circuit Block: 1-bit Comparator Circuit
     - Output Wire: Output

   - The circuit checks if two input bits (A and B) are equal.

   - **Using De Morgan's Law**:
     - The expression \( (A + \overline{B}) \cdot (\overline{A} + B) \) involves using OR and AND gates.

```

---

```markdown
## Design of Circuits

1. **Build a truth table with the desired logic**

2. **Construct the Boolean function represented by the truth table**
   - There are different alternative functions:
     - Using simple Boolean operators
     - Using specific combinations of NOT, AND, and OR gates – **Sum of Products (SOP)**
     - Using specific combinations of NOT, AND, and OR gates – **Product of Sums (POS)**
     - Using a universal gate type, NAND or NOR

   - **Choose the function with fewer terms!**

3. **Convert the expression to circuit design using wires and gates**
   - **Reuse gates!**
```

---

```markdown
# Design of Circuits

## Circuits with More Than One Output

- **Each output corresponds to:**
  - A **Boolean function** from the inputs
  - A **column** in the circuit truth table
  - An **output wire** in the circuit design
```

---

```markdown
# Design a 1-bit Adder Circuit

## Building a Truth Table with Desired Logic

### Inputs and Outputs:

- **Inputs:**
  - Input1
  - Input2
  - Carry In

- **Outputs:**
  - Carry Out
  - Sum

### Truth Table for the One Bit Adder Logic:

| input1 | input2 | carry in | carry out | sum |
|--------|--------|----------|-----------|-----|
| 0      | 0      | 0        | 0         | 0   |
| 0      | 0      | 1        | 0         | 1   |
| 0      | 1      | 0        | 0         | 1   |
| 0      | 1      | 1        | 1         | 0   |
| 1      | 0      | 0        | 0         | 1   |
| 1      | 0      | 1        | 1         | 0   |
| 1      | 1      | 0        | 1         | 0   |
| 1      | 1      | 1        | 1         | 1   |

### Diagram Description:
The diagram includes a block named "1-bit Adder Circuit" with the following:

- **Inputs:**
  - Input 1
  - Input 2
  - Carry In

- **Outputs:**
  - Sum
  - Carry Out

This setup illustrates how the 1-bit adder circuit takes three binary inputs and produces a binary sum and a carry out, following the logic defined in the truth table.

```

---

```markdown
# Design a 1-bit Adder Circuit

## Construct the Boolean functions represented by the truth table

### Inputs and Outputs

Inputs:
- **input1**
- **input2**
- **carry in**

Outputs:
- **carry out**
- **sum**

### Truth Table for the One Bit Adder Logic

| input1 | input2 | carry in | carry out | sum |
|--------|--------|----------|-----------|-----|
| 0      | 0      | 0        | 0         | 0   |
| 0      | 0      | 1        | 0         | 1   |
| 0      | 1      | 0        | 0         | 1   |
| 0      | 1      | 1        | 1         | 0   |
| 1      | 0      | 0        | 0         | 1   |
| 1      | 0      | 1        | 1         | 0   |
| 1      | 1      | 0        | 1         | 0   |
| 1      | 1      | 1        | 1         | 1   |

### Two Outputs, Two Boolean Functions

#### Approach

- Use the **SOP (Sum of Products) approach**: Construct the function as the combination of inputs causing the output to be 1.

#### Sum Function

\[ f_{sum}(\text{input1}, \text{input2}, \text{carry in}) = \overline{\text{input1}} \cdot \overline{\text{input2}} \cdot \text{carry in} + \overline{\text{input1}} \cdot \text{input2} \cdot \overline{\text{carry in}} + \text{input1} \cdot \overline{\text{input2}} \cdot \overline{\text{carry in}} + \text{input1} \cdot \text{input2} \cdot \text{carry in} \]

#### Carry Out Function

\[ f_{\text{carry out}}(\text{input1}, \text{input2}, \text{carry in}) = ? \]

- The carry out function is to be constructed similarly by identifying combinations where the carry out is 1.
```

---

```markdown
## Design a 1-bit adder circuit

### 2. Construct the Boolean functions represented by the truth table

#### Truth Table for the One Bit Adder Logic

| input1 | input2 | carry in | carry out | sum |
|--------|--------|----------|-----------|-----|
| 0      | 0      | 0        | 0         | 0   |
| 0      | 0      | 1        | 0         | 1   |
| 0      | 1      | 0        | 0         | 1   |
| 0      | 1      | 1        | 1         | 0   |
| 1      | 0      | 0        | 0         | 1   |
| 1      | 0      | 1        | 1         | 0   |
| 1      | 1      | 0        | 1         | 0   |
| 1      | 1      | 1        | 1         | 1   |

### Outputs and Boolean Functions

- **2 Outputs, 2 Boolean Functions**

#### Sum Function (`f_sum`)

Using the Sum of Products (SOP) approach, construct the function as the combination of inputs that cause the output to be 1.

\[ 
f_{\text{sum}}(\text{input1}, \text{input2}, \text{carry in}) = \overline{\text{input1}} \cdot \overline{\text{input2}} \cdot \text{carry in} + \text{input1} \cdot \overline{\text{input2}} \cdot \overline{\text{carry in}} + \overline{\text{input1}} \cdot \text{input2} \cdot \overline{\text{carry in}} + \text{input1} \cdot \text{input2} \cdot \text{carry in} 
\]

#### Carry Out Function (`f_carry_out`)

Using the SOP approach, construct the function as the combination of inputs that cause the output to be 1.

\[
f_{\text{carry\_out}}(\text{input1}, \text{input2}, \text{carry in}) = \text{input1} \cdot \overline{\text{input2}} \cdot \text{carry in} + \overline{\text{input1}} \cdot \text{input2} \cdot \text{carry in} + \text{input1} \cdot \text{input2} \cdot \overline{\text{carry in}} + \text{input1} \cdot \text{input2} \cdot \text{carry in}
\]
```

---

```markdown
# Design a 1-bit Adder Circuit

## Converting Expressions to Circuit Design
- Use wires and gates to create circuit designs derived from expressions.

### Functions

#### Sum Function
- **Formula**: 
  \[
  f_{\text{sum}}(\text{input1, input2, carry in}) = \overline{\text{input1}} \cdot \overline{\text{input2}} \cdot \text{carry in} + \overline{\text{input1}} \cdot \text{input2} \cdot \overline{\text{carry in}} + \text{input1} \cdot \overline{\text{input2}} \cdot \overline{\text{carry in}} + \text{input1} \cdot \text{input2} \cdot \text{carry in}
  \]

#### Carry Out Function
- **Formula**:
  \[
  f_{\text{carry out}}(\text{input1, input2, carry in}) = \overline{\text{input1}} \cdot \text{input2} \cdot \text{carry in} + \text{input1} \cdot \overline{\text{input2}} \cdot \text{carry in} + \text{input1} \cdot \text{input2} \cdot \overline{\text{carry in}} + \text{input1} \cdot \text{input2} \cdot \text{carry in}
  \]

### Circuit Design Diagram
- **Inputs**: input1, input2, carry in
- **Gates Used**:
  - NOT gates for inverting inputs
  - AND gates for combining inputs as per formula
  - OR gates to produce output sum and carry out

- **Outputs**:
  - **Sum**: The final result of addition
  - **Carry Out**: The carry value that moves to the next bit position

- **Reuse Tip**: The circuit design suggests reusing certain gates to optimize the design.

### Diagram Descriptions
- The diagram shows a logical representation of a 1-bit adder using basic gates.
- The connections between NOT, AND, and OR gates represent combinations needed to derive the sum and carry out.
- The diagram effectively visualizes how logical operations are transformed into a functioning circuit.

```

---

```markdown
# Design a 1-bit adder circuit

## Key Points

### Objective
- Convert expressions to circuit design using wires and gates.

### Inputs and Outputs
- **Inputs**: `input1`, `input2`, `carry in`
- **Outputs**: `sum`, `carry out`

### Circuit Diagram
- A block diagram of a "1-bit Adder Circuit" is shown with:
  - Three inputs: `input1`, `input2`, `carry in`
  - Two outputs: `sum`, `carry out`

### Formulas
1. **Sum Calculation (`f_sum`)**:
   \[
   f_{\text{sum}}(input1, input2, carry\ in) = \overline{input1} \cdot \overline{input2} \cdot carry\ in + \overline{input1} \cdot input2 \cdot \overline{carry\ in} + input1 \cdot \overline{input2} \cdot \overline{carry\ in} + input1 \cdot input2 \cdot carry\ in
   \]

2. **Carry-out Calculation (`f_carry_out`)**:
   \[
   f_{\text{carry\ out}}(input1, input2, carry\ in) = \overline{input1} \cdot \overline{input2} \cdot carry\ in + \overline{input1} \cdot input2 \cdot carry\ in + input1 \cdot \overline{input2} \cdot carry\ in + input1 \cdot input2 \cdot \overline{carry\ in}
   \]

### Explanation
- **1-bit Adder Circuit**:
  - The circuit receives three binary inputs.
  - It computes the sum of these inputs and an additional carry-out bit for cascading to the next column in binary addition.

- **Boolean Logic**:
  - The formulas provided describe the use of Boolean logic to compute the `sum` and `carry out`.
  - The expressions use `AND`, `OR`, and `NOT` operations represented by `·`, `+`, and `overline{}`, respectively.
  - Each operation corresponds to a basic logic gate used in constructing the circuit.

### Design Process
1. Begin with the logical expressions for a full adder.
2. Translate these expressions into a wiring diagram using standard logic gates.
3. The function uses combinations of the inputs to achieve desired outputs for the `sum` and `carry out`.
```

---

```markdown
# Design of Circuits

## Exercises from Assignment 3

### XOR Circuit

- **Objective**: Design the XOR logic at the gate level.
- **Steps**:
  1. Derive the XOR function from the truth table.
  2. Implement the logic using fundamental gates (AND, OR, and/or NOT).

### 2-bit Adder Circuit

- **Objective**: Design the 2-bit adder using a chip-level approach.
- **Components**:
  - Use a pre-designed 1-bit adder as a "black box".
  - Combine multiple chips to construct the full 2-bit adder.
  - Ensure necessary connections between these chips to build the logic.
```

---

```markdown
# Why Transistors?

- **Core Concepts:**
  - Various types of devices can physically represent and manipulate binary data.

- **Types of Devices:**
  - **Mechanical Devices**

- **Example:**
  - The Harwell Dekatron computer (1950)

---

**Image Description:**

The slide includes an image of the Harwell Dekatron computer from 1950. This computer represents an early example of mechanical devices used to process binary data.

---

**Key Argument:**
- The evolution from mechanical devices, like the Harwell Dekatron, to transistors marks a significant advancement in the ability to efficiently handle binary data.

---

**Understanding Transistors:**
Transistors are fundamental in modern computing due to their ability to efficiently switch and amplify electronic signals, thus enabling complex computation in a compact form.

---
```

---

```markdown
# Why Transistors?

- There are various types of devices that can **physically represent** and **manipulate binary data**:
  - **Mechanical devices**
  - **Electronic devices**

![Atanasoff-Berry computer 1942](image-link-placeholder)

### Key Points:

- **Mechanical Devices:** These were among the earliest forms of computing technologies, often using moving parts to process data.
  
- **Electronic Devices:** Utilized electronic components like vacuum tubes and later transistors, leading to smaller, more efficient, and faster computers.

#### Example:

- **Atanasoff-Berry Computer (1942):**
  - One of the earliest electronic computers.
  - Used vacuum tubes.

![Vacuum tubes](image-link-placeholder)

- **Vacuum Tubes:**
  - Early electronic devices that could act as an on/off switch, similar to the function of transistors in modern computers.
  - Larger and less reliable than modern transistors.

### Transition to Transistors:

- Transistors replaced vacuum tubes due to their smaller size, greater reliability, and energy efficiency.
- This transition paved the way for modern computing technology advancements.

```

---

```markdown
# Why Transistors?

## Why choose transistors?

- **Compact.**
  - Transistors are incredibly small, allowing for high-density circuits.

- **Fast.**
  - They can switch on and off at extremely high speeds, enabling rapid processing.

- **Power-efficient.**
  - Transistors consume less power, making them ideal for energy-efficient systems.

- **Reliable.**
  - They are less prone to failures, generate less heat, and have a longer lifespan compared to other options.

- **Silent.**
  - Transistors operate quietly, with no moving parts.

## Example: CPU Processor INTEL Core i3

- **Package size:** 
  - 37.5mm x 37.5mm

- **Die size:**
  - 81mm²

- **Number of transistors:**
  - 382 million

- **Processor base frequency:**
  - 3.06 GHz → 3 billion times per second

- **Transistor size:**
  - 32nm
```

---

```markdown
# The "Size" of a Transistor

## Schematic of a Common Transistor

- **Gate (G)**: 
  - Metallic electrode.

- **Insulating Layer**:
  - Made of silicon oxide.
  
- **Source Electrode (S)**:
  - Modified silicon to turn it into a metallic material.
  
- **Drain Electrode (D)**:
  - Modified silicon to turn it into a metallic material.

- **Silicon Substrate**:
  - Usual semi-conducting silicon.

- **Impurities**:
  - Phosphorus that have extra electrons.

- **"Size"**:
  - The length of the gate in transistors which is a critical dimension affecting transistor operation.

## Transistor Size over the Years

- **10 μm** – 1971
- **6 μm** – 1974
- **3 μm** – 1977
- **1.5 μm** – 1981
- **1 μm** – 1984
- **800 nm** – 1987
- **600 nm** – 1990
- **350 nm** – 1993
- **250 nm** – 1996
- **180 nm** – 1999
- **130 nm** – 2001
- **90 nm** – 2003
- **65 nm** – 2005
- **45 nm** – 2007
- **32 nm** – 2009
- **22 nm** – 2012
- **14 nm** – 2014
- **10 nm** – 2016
- **7 nm** – 2018
- **5 nm** – 2020
- **3 nm** – 2022

## Future Predictions

- **2 nm** ~ 2025
- **1 nm** ~ 2027

---

This document illustrates the trend of decreasing transistor sizes over the years. The continuous miniaturization of transistors is fundamental to advancements in computing power and efficiency.

```

---

```markdown
# Moore's “Law”

- **Moore's Law** is the observation that the number of transistors in an integrated circuit (IC) doubles about every two years.

- The **highest transistor count** in a consumer microprocessor as of **March 2025** is **184 billion transistors**, in Apple's ARM-based dual-die M3 Ultra SoC, which is fabricated using TSMC's **3 nm semiconductor manufacturing process**.

## Chart: Moore's Law - Transistor Count Over Time

- The chart illustrates the historical trend described by Moore's Law, showing the **transistor count** on microchips from 1970 to 2020. 
- **Axes**:
  - Y-axis represents **Transistor Count**, on a logarithmic scale, ranging from 1,000 to 50,000,000,000 (50 billion transistors).
  - X-axis represents the **Year** in which the microchip was first introduced, ranging from 1970 to 2020.

- **Data Points**: Each point on the graph represents a specific microchip and its transistor count at the time of its release. Examples of chips plotted on the graph include:
  - **Intel 4004** in 1971
  - **Pentium Pro** in mid-1990s
  - **AMD Ryzen** and **Intel i9** in the latter years
  
- The graph visually confirms the trend that transistor counts have consistently increased, supporting Moore’s observation.

[Moore’s Law: Transistor count](https://ourworldindata.org/)
```

---

```markdown
# Integrated Circuits (IC): Chips

- **Definition**: A chip is a single piece of semiconducting material, typically silicon, upon which electronic circuits and logic gates are fabricated. The resulting product is referred to as an integrated circuit (IC).

- **Key Concepts**:
  - **Encapsulation of Transistors**:
    - The encapsulation of transistors in a logic gate circuit is the first level of integration of digital circuits.
  
  - **Miniaturization and Integration**:
    - Large numbers of miniaturized transistors and other electronic components are integrated together on the chip.
  
  - **Electrical Interconnection**:
    - The elements of an IC are inseparably associated and electrically interconnected. It is indivisible for the purposes of construction and commerce.

- **Diagram Description**:
  - The provided diagram illustrates a "Chip" and a "Packaged Chip," highlighting the relationship between individual gates and the larger chip structure.

- **Additional Resource**:
  - For more information on how integrated circuits are made, visit: [YouTube Video](https://www.youtube.com/watch?v=bor0gLifjz4)
```

---

```markdown
# What's next?

## Hardware Components in Computer Architecture

### ● Arithmetic Logic Unit (ALU)
- **Definition**: The ALU is a critical component of the processor (CPU) responsible for carrying out arithmetic and logical operations.
- **Functions**:
  - Performs basic arithmetic operations such as addition, subtraction, multiplication, and division.
  - Executes logical operations including AND, OR, NOT, and XOR.

### ● Storage Circuits
- **Description**: These circuits are essential for storing data temporarily or permanently within a computer.
- **Components**:
  - **Gated Latch**: 
    - A basic storage element which can hold a single bit of data and keep it unless told to change by the control signals.
  - **Registers**: 
    - Small, fast storage locations within the CPU used to store intermediate results and control information.
  - **RAM (Random Access Memory)**:
    - Volatile memory used for storing data and machine code currently being used. It allows data to be read and written flexibly in any order.

### ● Processor (CPU)
- **Definition**: The CPU, or Central Processing Unit, is the main unit of a computer responsible for executing instructions.
- **Role**:
  - Fetches instructions from memory.
  - Decodes the instructions.
  - Executes the decoded instructions using the ALU.
- **Importance**: The CPU is often considered the "brain" of the computer due to its central role in processing data and executing programs.

```

---

```markdown
# Study Notes: Assignment 3 Preparation

## Core Concepts and Explanations

- **Understanding Assignment Requirements:**
  - Focus on identifying the core objectives of Assignment 3.
  - Ensure you have grasped the key topics and skills needed for successful completion.

- **Key Skills to Master:**
  - Analytical thinking and problem-solving within the context of the course.
  - Application of course concepts in practical scenarios.

## Definitions and Formulas

- **Definition: Key Terms in the Assignment**
  - Ensure you clearly understand all terms and concepts that are critical for this assignment.

- **Formulas: How to Use Them**
  - Review any mathematical or theoretical formulas relevant to the assignment.
  - Practice how and when to apply these formulas in various situations.

## Examples

- **Application of Concepts:**
  - Look at past examples or case studies discussed in the course.
  - Relate those examples to the objectives of Assignment 3.

## Key Arguments or Reasoning

- **Building Strong Arguments:**
  - Develop coherent and logical arguments based on evidence from course materials.
  - Understand how to present your reasoning clearly and persuasively.

## Detailed Descriptions of Graphs, Charts, or Diagrams

- **Graph Interpretation:**
  - If applicable, focus on understanding and interpreting any graphs or charts that might be part of the assignment.
  - Practice creating your own diagrams to illustrate key concepts and data.

### Motto

**Do Good. Do Better.** - A reminder to strive for excellence and continuous improvement in your work.

---
```

---

```markdown
# Questions?

## Core Concepts

- Open floor for inquiries and clarifications on discussed topics.

## Key Arguments

- Encourages engagement through questions.
- Facilitates understanding and retention of the subject matter.

## Call to Action

- "Do Good. Do Better." — A motivational statement prompting continuous improvement and ethical action.

## Conclusion

- This slide marks the transition to an interactive segment, encouraging participants to seek further clarification and deepen their understanding through questions.
```

---

```markdown
# Activity: The Human Computer

## The Three-Body Problem

### Novel
- **Title**: The Three-Body Problem
- **Author**: Liu Cixin
- **Genre**: Science Fiction
- **Background**: A renowned Chinese science fiction novel that explores complex scientific concepts and philosophical ideas.

### TV Series
- **Adaptation**: 3 Body Problem
- **Type**: American science fiction television series

## Additional Resource

### Video
- **Title**: The Human Computer
- **Link**: [Watch on YouTube](https://www.youtube.com/watch?v=DFgRNY6fpOc)
```
