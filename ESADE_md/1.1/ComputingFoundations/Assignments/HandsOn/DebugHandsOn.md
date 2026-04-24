# DebugHandsOn

```markdown
# Debugging Hands-on: Computing Foundations

## Core Concepts

- **Debugging**: The process of identifying and removing errors from computer hardware or software.
  - Involves systematic checking of code to eliminate bugs.

## Key Concepts

1. **Types of Bugs**:
   - **Syntax Errors**: Mistakes in the use of the language, such as typos or misuse of operators.
   - **Runtime Errors**: Errors occurring during the execution of the program, such as dividing by zero.
   - **Logical Errors**: Errors in the algorithm that produce incorrect results.

2. **Debugging Techniques**:
   - **Code Review**: Walking through the code to identify errors.
   - **Testing**: Running tests to check for expected outcomes.
   - **Print Debugging**: Using print statements to understand the flow and state of the program.

## Examples

- **Syntax Error Example**:
  ```python
  print("Hello, world!)  # Missing closing quote
  ```

- **Runtime Error Example**:
  ```python
  result = 10 / 0  # Division by zero
  ```

- **Logical Error Example**:
  ```python
  if (a = b):  # Should be == for comparison
      print("Equal")
  ```

## Formulas and Reasoning

- **Algorithm Correction**:
  - Start by verifying each part of the algorithm with known inputs and outputs.

- **Trace Tables**:
  - Create tables to track variable changes and validate logic flow step-by-step.

## Graphs and Diagrams

- **Flowchart for Debugging Process**:
  1. **Start**
  2. **Identify Symptoms** -> What is behaving unexpectedly?
  3. **Locate the Cause** -> Where is the problem in the code?
  4. **Repair the Fault** -> Fix and test changes.
  5. **Retest** -> Ensure the issue is resolved without introducing new bugs.
  6. **End**

---
```

---

```markdown
# Debugging with VS Code

The **debugger** is an essential tool when working on complex programs, as it allows you to stop the program at any point during execution and execute its instructions step by step. At the same time, you can inspect the values of all the program's variables.

The debugger we are using in this hands-on is integrated into the Visual Studio Code IDE, however, all debuggers share the same principles of functioning.

Before debugging a program, it is necessary to set **breakpoints**, that is, points within the code where execution will pause to begin debugging. To add a breakpoint, we need to click on the left margin of the line where we want to insert it. A red dot will appear, as shown in the following figure:

![Breakpoint in VS Code](your-image-link)

### Code Example

```python
a = int(input("Enter a: "))
b = int(input("Enter b: "))

if a < b:
    aux = b
    b = a
    a = aux
res = a % b

while res != 0:
    aux = a
    a = b
    b = aux % b
    res = a % b

print("The GCD is", b)
```

- **Breakpoints**: Red dot at the line margin. In the example, a breakpoint is set before the `while` loop to pause execution for debugging.
- **Variables Inspection**: During execution, inspect variables such as `a`, `b`, `aux`, and `res` to understand the program's state at any point.

By setting breakpoints and inspecting variables, you can effectively analyze and understand the behavior of your code, making debugging a more intuitive process.
```

---

```markdown
## Debugging in Python using VS Code

To initiate the debugging of a program in VS Code, follow these steps:

1. **Select Debugging Option**: 
   - Go to the `Run or Debug...` menu.
   - Choose the `Debug Python File` option.

2. **Debugging Interface**: 
   - **Run and Debug Tab**: Click on the `Run and Debug` tab on the left menu to start debugging.
   - **Variables Dropdown**: Open the `Variables` dropdown for real-time monitoring of variable values.

3. **Debugging Toolbar**:
   - Utilize the `Debug Toolbar` to control the debugging process.

### Example Program for Debugging:

```python
a = int(input("Enter a: "))
b = int(input("Enter b: "))

if a < b:
    aux = b
    b = a
    a = aux
    res = a * b

while res != 0:
    aux = a
    a = b
    b = aux % b
    res = a * b

print(f"The GCD is {b}")
```

- **Understanding the Program**: 
  - This Python script calculates the GCD (Greatest Common Divisor) of two numbers.
  - It swaps `a` and `b` if `a` is less than `b`, ensuring `a` starts off as the larger number.
  - It uses the Euclidean algorithm, iterating until `res` is zero, with `b` eventually holding the GCD value.

### Visual Guide

- **Diagram 1**: Shows the `Debug Python File` option selection from the menu.
- **Diagram 2**:
  - **Step 1**: Highlighted icon to access debugging tabs.
  - **Step 2**: Variables dropdown to monitor values during debugging.
  - **Step 3**: Debugging toolbar to execute step-by-step or resume the debugging.

These steps and tools provide an efficient pathway to troubleshoot and refine the code within VS Code.
```

---

```markdown
# Debug Toolbar Controls

Through the Debug Toolbar, you can control the program’s execution step by step.

![Debug Toolbar](image-link)

### The most important options are:

- **Continue (F5)**: 
  - Resumes normal execution until the next breakpoint is reached.

- **Step Over (F10)**: 
  - Executes the current line of code; if it contains a function call, the function runs entirely without stepping inside it.

- **Step Into (F11)**: 
  - Executes the current line and, if it includes a function call, moves into that function to debug it line by line.

- **Step Out (Shift + F11)**: 
  - Finishes executing the current function and returns to the line where it was called.

- **Restart (Ctrl + Shift + F5)**: 
  - Stops and immediately restarts the debugging session.

- **Stop Debugging (Shift + F5)**: 
  - Ends the debugging session.
```

---

```markdown
# Debugging Concepts

## Debugging Process

- **Program Execution with Breakpoints:**
  - When debugging, the program runs normally until it hits a breakpoint, pausing execution.
  - The line to be executed next is highlighted in yellow, indicating it's the next line to execute.

## Debugging Features

- **Viewing Program Variables:**
  - A key feature of the debugger is viewing variable values during execution.
  - These values are displayed in the Variables panel.

## Example Code

### Python Debugging Example

```python
if a > b:
    aux = b
    b = a
    a = aux

res = a % b
while res != 0:
    aux = b
    b = res
    res = a % b

print(f'The GCD is {b}')
```

- **Variable Values:**
  - During debugging, the variables show specific values, such as `a=87`, `b=45`, `res=42`.

### Terminal Input

- **User Input:**
  - Enter values during execution: `Enter a: 45` and `Enter b: 87`.

```
Enter a: 45
Enter b: 87
```

## Summary

- Debugging enables precise tracking of code execution and variable states, allowing for efficient problem identification and debugging processes.
```

---

```markdown
# Exercise 1: Greatest Common Divisor (GCD)

To familiarize yourself with the debugger, create a program that calculates the Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm.

## Euclidean Algorithm:
1. **For two numbers a and b (where a > b):**
   - While the division is not exact:
     - Replace a with b, and b with the remainder of a % b.
   - When the remainder becomes 0, the last nonzero divisor is the GCD.

## Program Code Example:

```python
a = int(input("Enter a: "))
b = int(input("Enter b: "))
if a < b:
    aux = b
    b = a
    a = aux

rem = a % b
while rem != 0:
    aux = a
    a = b
    b = aux % b
    rem = a % b

print(f"The GCD is {b}")
```

### Steps in the Program:
- **Input**: Ask the user to enter two integers.
- **Swap if Necessary**: Ensure that a > b.
- **Calculate GCD**:
  - Continuously replace the larger number by the remainder of the division until the remainder is 0.
  - The last nonzero remainder is the GCD.
- **Output**: Display the GCD.

This program demonstrates the Euclidean algorithm for finding the GCD, which is efficient and straightforward to implement.
```

---

```markdown
# Using the Debugger

Run the program in debug mode and fill in the following table. Observe how the values of a, b, and rem change in each iteration.

| a    | b   | Number of iterations of the loop | List of remainders | GCD |
|------|-----|---------------------------------|--------------------|-----|
| 40   | 16  |                                 |                    |     |
| 120  | 13  |                                 |                    |     |
| 616  | 165 |                                 |                    |     |
| 1024 | 64  |                                 |                    |     |
| 701  | 443 |                                 |                    |     |

## Concept Summary

### Greatest Common Divisor (GCD)
- The **GCD** of two numbers is the largest positive integer that divides both numbers without leaving a remainder.
- Can be determined using **Euclidean Algorithm**, which iteratively reduces the problem size using remainders.

### Euclidean Algorithm
1. Given two numbers `a` and `b`, where `a > b`.
2. Compute the remainder `rem = a % b`.
3. Replace `a` with `b`, and `b` with `rem`.
4. Repeat the process until `b` becomes 0.
5. The GCD is the last non-zero remainder.

### Debug Mode Analysis
- When analyzing an algorithm in debug mode, observe each step of the calculation.
- Note how variables change with each iteration to understand the process.

### Example
For `a = 40` and `b = 16`:
1. `rem = 40 % 16 = 8`
2. `a = 16`, `b = 8`
3. `rem = 16 % 8 = 0`
4. `a = 8`, `b = 0`  (Stop as `b = 0`)
5. GCD is 8.

Fill in the table with these calculations for each pair `(a, b)`.
```

---

```markdown
# Exercise 2: Greatest Common Divisor (GCD) as a Function

Turn your previous code into a function that receives `a` and `b` as parameters and returns their GCD.

### Function Definition:

```python
def gcd(a, b):
    if a < b:
        aux = b
        b = a
        a = aux

    rem = a % b
    while rem != 0:
        rem = a % b
        aux = a
        a = b
        b = aux % b
    return b

a = int(input("Enter a: "))
b = int(input("Enter b: "))
gcd = gcd(a, b)

print(f"The GCD of {a} and {b} is {gcd}")
```

### Debugging Practice

#### Steps:

1. Run the program with test values (e.g., 40 and 16). Check if the output is correct.
2. Use the debugger to step through the while loop and observe how `a`, `b`, and `rem` change.
3. Fill in the table below for `a = 40` and `b = 16`.
4. Identify the bug and fix it.
5. Test again to verify the function works correctly.

| a  | b  | Number of iterations of the loop | List of remainders | GCD |
|----|----|---------------------------------|--------------------|-----|
| 40 | 16 |                                 |                    |     |

### Key Concepts:

- **GCD (Greatest Common Divisor):** The largest number that divides both `a` and `b` without leaving a remainder.
- **Euclidean Algorithm:** An efficient method for computing the GCD, based on the principle that the GCD of two numbers also divides their difference. This is implemented using a loop that continues until the remainder is zero.

### Potential Bug:

- The condition inside the loop may need adjustment to ensure variables update correctly, ensuring a valid GCD computation.

### Example Debugging:

- By analyzing the steps and ensuring correct value updates of `a`, `b`, and `rem`, it is possible to pinpoint the bug and correct the logic for an accurate GCD calculation.

```
```
