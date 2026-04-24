# Assignment3

```markdown
# Assignment 3 Guidelines: Computing Foundations

## Core Concepts and Explanations

- This assignment focuses on key computing concepts and foundational theories that are essential for computational problem-solving and software development.

### Definitions

- **Algorithm**: A step-by-step procedure or formula for solving a problem. Algorithms are essential components of software and are designed to process data, perform calculations, and automate reasoning.

### Formulas and Their Meaning

- **Binary Arithmetic**: The process of performing arithmetic operations like addition, subtraction, multiplication, and division in binary, which is the base-2 numeral system used by computers.

### Examples

- **Example of an Algorithm**: Sorting algorithms such as Bubble Sort, Merge Sort, and Quick Sort. Each algorithm has its own mechanism for organizing data in a particular order.

### Key Arguments or Reasoning

- Understanding different algorithm efficiencies and complexities involve Big O notation, which helps to classify algorithms according to their running time or space requirements in the worst-case scenario.

### Detailed Descriptions of Diagrams

- **Flowchart Diagrams**: These visual representations help in mapping out an algorithm's flow, illustrating each step, decision condition, and the pathway to a solution efficiently.
  
```

---

```markdown
# Boolean Algebra & Digital Circuits

## 1. Logical Expression Equivalence

Determine if the following logical expressions are equivalent. If not, provide variable values that prove they are different. To compare, write their corresponding truth tables.

- Expression 1: \((A \cdot \overline{B} \cdot \overline{C}) + (A \cdot \overline{C} \cdot B) + (B \cdot \overline{C} \cdot \overline{A})\)
- Expression 2: \(B \cdot (A \cdot \overline{C} + C \cdot \overline{A})\)

## 2. Prove DeMorgan's Laws

Construct truth tables to prove DeMorgan's Laws for two variables.

## 3. Simplify Boolean Expressions

Apply DeMorgan's Laws to simplify the following expressions:

- \(A + B + C\)
- \(\overline{A} + B + \overline{C} + \overline{D}\)

## 4. Four-input NAND Gate

Write the Boolean expression and create the truth table for a four-input NAND gate.

## 5. XOR Function

The XOR (exclusive OR) logic function outputs true if only one of the inputs is true. Create a truth table for a two-input XOR function.

### Implementing XOR

- **Using Gates:** Implement this XOR function using AND, OR, and/or NOT gates.
- **Circuit Design:** Create two different circuits that implement the XOR logic.

## 6. Logic Functions for 3-bit Numbers

Let X be a 3-bit number represented by \(x_2, x_1, x_0\). Define logic functions true under these conditions:

- **Function 1:** True if and only if X contains exactly one 0.
- **Function 2:** True if and only if X contains an even number of 0s.
- **Function 3:** True if and only if X, as an unsigned binary, is less than 4.
- **Function 4:** True if and only if X, as a signed 3-bit two’s complement, is negative.

### Circuit Design

Design logic circuits to implement the above conditions.
```

---

```markdown
## 7. Truth Table for a 2-bit Binary Adder

### 4 Inputs:
- **a₁, a₀**: Two bits representing the first number (with a₁ as the most significant bit and a₀ as the least significant bit).
- **b₁, b₀**: Two bits representing the second number (with b₁ as the most significant bit and b₀ as the least significant bit).

### 3 Outputs:
- **Carry-out**: The carry-out bit from the sum.
- **r₁, r₀**: The result bits of the sum.

**Note**: The adder uses simple binary in unsigned binary encoding to add a₁a₀ and b₁b₀.

## 8. Design a 2-bit Adder Circuit
- Utilize a 1-bit adder as a "black box" or abstraction.
- Treat the 1-bit adder as a pre-designed module (chip).
- Make necessary connections and use the required chips to create a full 2-bit adder.

## 9. Performing Operations Using the Truth Table
- Compute the following binary additions:
  - 11 + 01 = ?
  - 10 + 11 = ?
  - 01 + 10 = ?

**Question**: Could the same logic be used in signed binary form? Provide explanations or examples to support reasoning.

## 10. Truth Table for the Circuit

### Circuit Diagram
- The diagram illustrates logical connections using AND, OR, and NOT gates.
- Outputs from these gates are labeled as Out0, Out1, and Out2.

To solve the circuit:
- Examine each logical gate.
- Identify the input combinations for A, B, C, D.
- Determine the output values for Out0, Out1, Out2 based on logical operations.

**Core Concepts**:
- **Binary Addition**: Adding binary numbers using logical gates.
- **Understanding Unsigned vs. Signed Binary**: Unsigned for non-negative integers, signed for representing positive and negative integers.
- **Logical Gates**: Operations performed to achieve desired outputs in digital circuits.

### Key Reasoning:
- A 2-bit binary adder adds two binary numbers, each composed of two bits.
- The "black box" approach simplifies complex circuit designs by using pre-designed modules.
- Understanding the implications of binary addition in signed vs. unsigned forms helps in designing circuits for specific applications.
```
