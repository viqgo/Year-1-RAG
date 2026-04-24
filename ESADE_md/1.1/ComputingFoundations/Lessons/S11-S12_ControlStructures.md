# S11-S12_ControlStructures

```markdown
# Control Structures in Python

## Core Concepts and Explanations

Control structures are fundamental in programming as they determine the flow of execution of a program. In Python, control structures can broadly be divided into three types:

1. **Conditional Statements**: Used to perform different actions based on different conditions.

   - **if Statement**: Executes a block of code if a specified condition is true.
     ```python
     if condition:
         # block of code
     ```

   - **if-else Statement**: Executes one block of code if a condition is true, and another block if it is false.
     ```python
     if condition:
         # block of code if true
     else:
         # block of code if false
     ```

   - **if-elif-else Statement**: Checks multiple expressions for true and executes corresponding code blocks.
     ```python
     if condition1:
         # block if condition1 is true
     elif condition2:
         # block if condition2 is true
     else:
         # block if none are true
     ```

2. **Loops**: Allow us to execute a block of code repeatedly.

   - **for Loop**: Iterates over a sequence (like a list, tuple, or string).
     ```python
     for variable in sequence:
         # block of code
     ```

   - **while Loop**: Repeatedly executes a block of code as long as the condition is true.
     ```python
     while condition:
         # block of code
     ```

3. **Control Flow Tools**: Modify the execution of loops and conditionals.

   - **break Statement**: Terminates the loop's execution.
     ```python
     for i in range(10):
         if i == 5:
             break
     ```

   - **continue Statement**: Skips the current iteration of the loop and moves to the next one.
     ```python
     for i in range(10):
         if i == 5:
             continue
         # block of code
     ```

   - **pass Statement**: Acts as a placeholder. It is syntactically necessary but does not perform any operation.
     ```python
     if condition:
         pass
     ```

## Examples

### If-else Example
```python
age = 18
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
```

### For Loop Example
```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

### While Loop Example
```python
count = 0
while count < 5:
    print(count)
    count += 1
```

### Break and Continue Examples
```python
# Using break
for num in range(10):
    if num == 7:
        break
    print(num)

# Using continue
for num in range(10):
    if num == 7:
        continue
    print(num)
```

## Key Arguments or Reasoning

- Control structures are vital for decision making and iteration within programs.
- They allow breaking out of loops and skipping iterations, managing the program's control flow effectively.
- Understanding these structures is crucial for developing algorithms and solving complex problems in a structured way.
```

---

```markdown
## Control Flow Statements

**Control flow statements** are essential for determining the **order** in which your code is executed. They help you **make decisions, repeat actions, and create structured program flow**.

When creating a program, we need to:

- **Conditional Statements**: to execute one set of statements or another depending on certain conditions.

- **Iterative Statements**: to execute a set of statements a certain number of times.
```

---

```markdown
# Conditional Statements

Conditional statements allow performing logical checks to **execute different blocks of code based on whether certain conditions are met**.

The primary conditional statements in Python are:
- **if**
- **if-else**
- **if-else-if**
```

---

```markdown
# if Statement

It allows executing a group of statements if a specific condition is true.

## Syntax:
```
if <condition>:
    <expression>
    <expression>
    ...
```

## Key Concepts

- **Condition**: A statement that evaluates to either true or false.

- **Data Type of Condition**: Once evaluated, the condition results in a boolean (`bool`) data type.

## Flowchart Explanation

1. **Start**: Begin the execution process.
2. **If Statement**: Evaluate the specified condition.
   - **Condition**: Determines the flow based on whether it evaluates to TRUE or FALSE.
3. **TRUE Branch**: If the condition is true, execute the body of the `if`.
   - **Body of if**: Contains the statements to be executed.
4. **FALSE Branch**: If the condition is false, skip the body and end the process.
5. **End**: Concludes the execution process.

[Flowchart](if-statement flowchart):
- The flowchart visually represents the logic of an `if` statement.
- It begins with a start node, checks a condition, executes the body of `if` if true, and ends after executing or skipping the body.

```

---

```markdown
# if - example

Write a Python program that determines whether a user-input integer is even.

1. **Design an Algorithm**: Determine if a number is even.
2. **Code the Program**: Implement your algorithm in Python.
3. **Identify Condition and Body**: Identify the condition expression and the body of it.

![if-statement flowchart](if-statement-flowchart)

## Key Concepts

- **Algorithm Design**: An outline for solving the problem. For determining if a number is even, the algorithm involves checking if the number modulo 2 equals zero.

- **Coding**: Implement the designed algorithm using Python's `if` statement to check the condition.

- **Condition Expression**: In this context, the condition you will check is if the input integer modulo 2 equals zero (`number % 2 == 0`).

- **Body of `if` Statement**: This is the block of code that executes if the condition is true, which generally includes notifying the user that the number is even.

## Example Code

```python
# Get user input
number = int(input("Enter an integer: "))

# Check if the number is even
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
```

## Diagram Explanation

- **Start**: Entry point of the flowchart.
- **Condition**: Evaluates if the number is even by using the expression `number % 2 == 0`.
- **Body of if**: Executes if the condition is true. In our example, it would print "The number is even."
- **End**: Completion of the flowchart process.

This flowchart helps visualize the decision-making process of determining whether a number is even using an if-statement in Python.
```

---

```markdown
# if - example

## Task
Write a Python program that determines whether a user-input integer is even.

## Algorithm Design

### Objective
To determine if a number is even.

### Steps

- **Input:** Request the user to input an integer number.

- **Step 1:** Compute the modulo (remainder) of the input number by 2.
- **Step 2:** Check if the modulo by 2 equals 0.

- **Output:** If the modulo by 2 equals 0, output a sentence specifying that the number is even.

## Flowchart Explanation

1. **Start:** Begin the process.
2. **If Statement:** Evaluate a condition.
   - The condition is whether the number modulo 2 equals 0.
3. **Condition:**
   - If **TRUE,** proceed to the "body of if."
   - If **FALSE,** go directly to "End."
4. **Body of if:** 
   - Execute actions specified for when the condition is true (indicating the number is even).
5. **End:** Complete the process.

![if-statement flowchart](#)
```

---

```markdown
# if - example

Write a Python program that determines whether a user-input integer is even.

1. **Design an algorithm to determine if a number is even**
2. **Code the program implementing your algorithm**

```python
num = int(input("Input an integer: "))
if num % 2 == 0:
    print(f"The input {num} is even.")
```

## Flowchart Description

- **Start**: The program begins.
- **If Statement (Condition)**: Check if the input number is even.
  - **Condition**: `num % 2 == 0`
- **True Path**: If the condition is true, execute the body of the `if` statement.
  - **Body of if**: Print that the number is even.
- **End**: If the condition is false, the program ends without further operations.

### Key Concepts

- **Algorithm Design**: The process of creating a step-by-step method for solving a problem.
- **If Statement**: A control structure that executes code blocks based on specified conditions.
- **Modulo Operator `%`**: Used to find the remainder of a division. `num % 2` checks for evenness; if the remainder is 0, the number is even.

### Example Code Explanation

- **Input**: Prompt the user to enter an integer using `input()` and convert it into an integer with `int()`.
- **Condition Check**: Use the `if` statement to determine if the integer is even by checking if `num % 2` equals 0.
- **Output**: If the condition is true, print a message indicating the number is even.
```

---

```markdown
## if - example

Write a Python program that determines whether a user-input integer is even.

### Steps
1. **Design an algorithm** to determine if a number is even
2. **Code the program** implementing your algorithm
3. Identify the **condition expression** and the **body** of it

### Python Code Example
```python
num = int(input("Input an integer: "))
if num % 2 == 0: # condition
    print(f"The input {num} is even.") # body
```

### Flowchart

![if-statement flowchart](link-to-flowchart)

- **Start**: Program begins
- **Condition**: Evaluate if the input number is even
  - The condition checks if `num % 2 == 0`
- **Body of if**: This part is executed if the condition is `TRUE`. It outputs that the number is even.
- **End**: Program ends after evaluating the condition and executing the body if true

### Understanding the Code
- **Condition**: `num % 2 == 0`
  - This checks if the remainder is zero when num is divided by 2, indicating that the number is even.
- **Body**: `print(f"The input {num} is even.")`
  - This line is executed if the condition is true, printing that the number is even.
```

---

```markdown
# if-else

It allows executing a group of statements if a specific **condition** is true or a different group of statements if the condition is false.

## Syntax:
```python
if <condition>:
    <expression>
    <expression>
    …
else:
    <expression>
    <expression>
    …
```

- The **condition** evaluates to **true** or **false**.

## Flowchart

- **Start**: Begin the process.
- **Condition**: Check the condition.
  - If **TRUE**, execute the **body of if**.
  - If **FALSE**, execute the **body of else**.
- **End**: End the process.

![flowchart](if-else statement flowchart)
```

---

```markdown
# if-else - Example

## Objective
Write a Python program that determines whether a user-input integer is **even** or **odd**.

## Python Code Example
```python
num = int(input("Input an integer: "))
if num % 2 == 0:
    print(f"The input {num} is even.")
else:
    print(f"The input {num} is odd.")
```

### Explanation
- `num = int(input("Input an integer: "))`: Prompts the user to input an integer, which is then converted to an integer type.

- `if num % 2 == 0`: Checks if the number is evenly divisible by 2 (i.e., the remainder is zero), which indicates that the number is even.

- `print(f"The input {num} is even.")`: Prints a message indicating the number is even if the condition is met.

- `else`: This block executes if the condition is not met.

- `print(f"The input {num} is odd.")`: Prints a message indicating the number is odd if the number is not evenly divisible by 2.

## if-else Statement Flowchart

![Flowchart](if-else_statement_flowchart.png)

### Flowchart Description
1. **Start**: Begin the process.
2. **Condition**: Evaluate the if-statement condition (`num % 2 == 0`).
3. **TRUE Path**: If the condition is true, proceed to the "body of if" (print even message).
4. **FALSE Path**: If the condition is false, proceed to the "body of else" (print odd message).
5. **End**: The program execution ends after either path.
```

---

```markdown
# if-else - Example

### Objective
Write a Python program that determines whether a user-input integer is **even or odd**.

### Python Code Example

```python
num = int(input("Input an integer: "))
if num % 2 == 0: 
    print(f"The input {num} is even.") # body of if
else:
    print(f"The input {num} is odd.")  # body of else
```

- **num = int(input("Input an integer: "))**
  - Prompts the user to input an integer and converts it to an integer type.

- **if num % 2 == 0:**
  - Condition to check if the number is even.
  - Uses the modulo operator `%` to determine the remainder of dividing `num` by 2.

- **print(f"The input {num} is even.")**
  - Executes if the condition is true (i.e., if `num` is even).

- **else:**
  - Executes if the condition is false (i.e., if `num` is odd).

- **print(f"The input {num} is odd.")**
  - Outputs that the number is odd if the `if` condition is not met.

### Flowchart Explanation

- **Start**: Indicates the beginning of the program flow.

- **Condition**: The decision point to determine if the input integer is even or odd.
  - Labeled as "Condition" with arrows showing the flow of logic.

- **TRUE path**: 
  - Leads to the "body of if", where the program confirms the integer is even.

- **FALSE path**: 
  - Leads to the "body of else", where the program confirms the integer is odd.

- **End**: Marks the termination of the program’s logic flow.

[Flowcharts](#) like this can help visualize the decision-making process in programming logic.
```

---

```markdown
# if-else-if

It allows executing different groups of statements depending on more than one specific condition.

## Syntax:

```python
if <condition>:
    <expression>
    ...
elif <condition>:
    <expression>
    ...
else:
    <expression>
    ...
```

- **if**: Checks the 1st condition and executes a block of code if it is true.
- **elif**: *(else if)* Provides an alternative condition to check if the preceding conditional statement is false. As many `elif` statements as needed to check multiple conditions.
- **else**: Executes code when none of the preceding conditions are true.

## Diagram

### Flowchart

```plaintext
   Start
    |
  if statement
    |
  (Condition)
   /   \
FALSE  TRUE
 |      |
 |    body of if
 |      |
 |   (Condition of elif)
 |   /     \
 | FALSE  TRUE
 |   |      |
 |   |   body of elif
 |   |      |
 +---+ Body of else
    |
   End
```

[if-else-if statement flowchart](link)
```

---

```markdown
# if-else-if - Example

Write a python program to compare two real numbers

1. **Design an algorithm** to determine the relation between two user-input real numbers.
2. **Code the program** implementing your algorithm.
3. Identify the **conditions** expressions and the **bodies** of it.

## Flowchart

### If-else-if Statement Flowchart

- **Start**: Begin the program.
- **Condition**: Use an `if` statement to check the first condition.
  - If **TRUE**, execute the **body of if**.
  - If **FALSE**, proceed to check the next **Condition of elif**.
    - If **TRUE**, execute the **body of elif**.
    - If **FALSE**, execute the **body of else**.
- **End**: Finish the program.

---

### Explanation

- **Condition**: This represents a boolean expression that determines the path execution will follow.
- **Body of if**: Executed if the initial condition is true.
- **Condition of elif**: Checked if the initial `if` condition is false.
- **Body of elif**: Executed if the `elif` condition is true.
- **Body of else**: Executed if none of the preceding conditions is true.

### Python Program Example

This flowchart can be translated into a Python program to compare two real numbers:

```python
# Get user input
num1 = float(input("Enter first real number: "))
num2 = float(input("Enter second real number: "))

# Compare numbers using if-elif-else
if num1 > num2:
    print("First number is greater.")
elif num1 < num2:
    print("Second number is greater.")
else:
    print("Both numbers are equal.")
```

- **User Input**: The program accepts two real numbers from the user.
- **Comparison Logic**:
  - If the first number is greater than the second, print that the first is greater.
  - If the first number is less than the second, print that the second is greater.
  - If neither, they must be equal, so print that they are equal.

This if-else-if logic allows the program to handle multiple conditions and execute the appropriate code block.
```

---

```markdown
# if-else-if - Example

**Objective:** Write a Python program to compare two real numbers.

## Steps to Design the Algorithm

1. **Input Requirements:**
   - Request the user to input two real numbers, naming them `num1` and `num2`.

2. **Comparison Process:**
   - **Equality Check:**
     - Check if `num1` is equal to `num2`. If they are equal, output a message indicating that they are equal.

   - **Greater Check:**
     - Check if `num1` is greater than `num2`. If this condition is true, output a message indicating that `num1` is greater than `num2`.

   - **Lesser Check:**
     - If none of the above conditions are met, it means `num1` is less than `num2`. Output a message indicating that `num1` is less than `num2`.

## Flowchart Explanation

- The flowchart illustrates the logic of an if-else-if statement:
  - **Start:** Begin the process.
  - **Condition Check:**
    - If the condition is TRUE, execute the `body of if`.
    - If FALSE, proceed to `condition of elif`.
  - **Condition of Elif:**
    - If TRUE, execute the `body of elif`.
    - If FALSE, execute the `body of else`.
  - **End:** Terminate the process.
  
**Diagram Note:** The flowchart visually guides through decision making based on the conditions stated, directing to the appropriate code block.
```

---

```markdown
## if-else-if - example

### Task:
Write a Python program to compare two real numbers.

1. **Design an algorithm** to determine the relation between two user-input real numbers.
2. **Code the program** implementing your algorithm.

### Python Code Example:
```python
num1 = float(input("Input the first real number: "))
num2 = float(input("Input the second real number: "))

if num1 == num2:
    print(f"{num1} = {num2}")
elif num1 > num2:
    print(f"{num1} > {num2}")
else:
    print(f"{num1} < {num2}")
```
- **`if num1 == num2:`** checks if both numbers are equal.
- **`elif num1 > num2:`** checks if the first number is greater than the second.
- **`else:`** handles the case where the first number is less than the second.

### Flowchart:
- **Start:** Begin the program.
- **Condition:** Evaluate if statement.
  - **TRUE:** Execute the body of the `if`.
  - **FALSE:** Check the `elif` condition.
    - **TRUE:** Execute the body of `elif`.
    - **FALSE:** Execute the body of `else`.
- **End:** Conclude the process.

### Flowchart Explanation:
- The flowchart illustrates the logical flow of an `if-else-if` structure:
  - **Condition of if:** Decision point checking the initial condition.
  - **Condition of elif:** Second decision point if the first condition is false.
  - **Body of if, elif, else:** Blocks that execute based on the evaluated condition.

**Illustration:**
- The flowchart mirrors the decision-making process of the code, guiding through paths based on input conditions.
```

---

```markdown
# if-else-if - Example

## Objective

**Write a Python program to compare two real numbers.**

### Steps

1. **Design an Algorithm:**
   - Determine the relationship between two user-input real numbers.

2. **Code the Program:**
   - Implement the designed algorithm.

3. **Identify:**
   - The conditions expressions and their corresponding bodies.

### Example Code

```python
num1 = float(input("Input the first real number: "))
num2 = float(input("Input the second real number: "))

if num1 == num2:  # 1st condition
    print(f"{num1} = {num2}")  # body of if
elif num1 > num2:  # condition of elif
    print(f"{num1} > {num2}")  # body of elif
else:
    print(f"{num1} < {num2}")  # body of else
```

### Flowchart Explanation

- **Flowchart Stages:**
  - **Start:** Begin the process.
  - **If Statement:**
    - **Condition:** Check if `num1 == num2`.
      - **TRUE:** Follow the path to `body of if`.
      - **FALSE:** Check the `Condition of elif`.
  - **Condition of elif:**
    - Check if `num1 > num2`.
      - **TRUE:** Follow the path to `body of elif`.
      - **FALSE:** Move to `body of else`.
  - **End:** The process finishes here.

- **Components:**
  - **Diamond Shapes:** Represent conditions to evaluate.
  - **Rectangles:** Represent actions or bodies of the conditions (e.g., print statements).
  - **Arrows:** Indicate flow direction based on condition outcomes.
```

---

```markdown
## Indentation

**Indentation** in programming refers to adding **spaces at the beginning of a line of code**.

- It is used to define **blocks of code**.
- Proper indentation makes code more **readable** and helps programmers and interpreters understand the logical structure of the code.
- It is part of Python’s **syntax** and affects how the code is interpreted: incorrect or inconsistent indentation can lead to syntax errors.

---

### Example Code

```python
PI = 3.1416
print('Volume Calculation')
type_input = input("Enter E for sphere or C for cylinder: ")
radius = float(input("Enter the radius: "))

if type_input == 'E':
    volume = (4 * PI * radius**3) / 3.0
    print("The volume of the sphere is: ", volume)
elif type_input == 'C':
    height = float(input("Enter the height: "))
    volume = PI * radius**2 * height
    print("The volume of the cylinder is: ", volume)
else:
    print("The character entered is not valid")
```

- **PI = 3.1416**: This defines a constant for pi.
- **print('Volume Calculation')**: Outputs a message indicating that volume calculation is being performed.
- **`type_input`**: Requests the user to input 'E' for sphere or 'C' for cylinder.
- **`radius`**: Requests the user to input the radius and converts it to a float.

#### Logic:

- **if `type_input == 'E'`**: 
  - Calculates the volume of a sphere using the formula \((4 * \text{PI} * \text{radius}^3) / 3.0\).
  - Prints the volume of the sphere.
  
- **elif `type_input == 'C'`**:
  - Requests additional input for `height` and converts it to a float.
  - Calculates the volume of a cylinder using the formula \(\text{PI} * \text{radius}^2 * \text{height}\).
  - Prints the volume of the cylinder.

- **else**:
  - Prints that the character entered is not valid, ensuring error handling for incorrect input.
```

---

```markdown
## Indentation

**Indentation** in programming refers to add **spaces at the beginning of a line of code**. It is used to define **blocks of code**. Proper indentation makes code more **readable** and helps programmers and interpreters understand the logical structure of the code. It is part of the Python’s **syntax** and affects how the code is interpreted: incorrect or inconsistent indentation can lead to syntax errors.

### Example Code

```python
PI = 3.1416
print('Volume Calculation')
type_input = input("Enter E for sphere or C for cylinder: ")
radius = float(input("Enter the radius: "))

if type_input == 'E':
    volume = (4 * PI * radius**3) / 3.0
    print("The volume of the sphere is: ", volume)
elif type_input == 'C':
    height = float(input("Enter the height: "))
    volume = PI * radius**2 * height
    print("The volume of the cylinder is: ", volume)
else:
    print("The character entered is not valid")
```

### Key Points

- **PI Constant**: Defined as `3.1416` for calculations.
- **User Input**: Prompts for sphere or cylinder to calculate volume.
- **Conditional Logic**: 
  - Checks if input is 'E' for sphere and calculates volume with formula `(4 * PI * radius**3) / 3.0`.
  - Checks if input is 'C' for cylinder and calculates volume with formula `PI * radius**2 * height`.
- **Error Handling**: Provides a message "The character entered is not valid" if input is neither 'E' nor 'C'.

### Importance

- **Readability**: Indentation helps in understanding which code belongs to which part of logic.
- **Error Avoidance**: Ensures the program executes as intended without syntax errors due to missing or incorrect indentation.
```

---

```markdown
## Indentation

**Definition:**
Indentation in programming refers to adding spaces at the beginning of a line of code. It is crucial for defining blocks of code.

**Purpose:**
- **Readability**: Proper indentation makes code more readable.
- **Logical Structure**: Helps programmers and interpreters understand the logical structure.

**Importance in Python:**
- Part of the Python's **syntax**.
- Affects how code is interpreted.
- Incorrect or inconsistent indentation can lead to syntax errors.

**Example Code:**
```python
PI = 3.1416
print('Volume Calculation')
type_input = input("Enter E for sphere or C for cylinder: ")
radius = float(input("Enter the radius: "))

if type_input == 'E':
    volume = (4 * PI * radius**3) / 3.0
    print("The volume of the sphere is: ", volume)
elif type_input == 'C':
    height = float(input("Enter the height: "))
    volume = PI * radius**2 * height
    print("The volume of the cylinder is: ", volume)
else:
    print("The character entered is not valid")
```

**Common Error:**
- **IndentationError: unexpected indent**: This occurs when there is an inconsistency in indentation, such as mixing tabs and spaces or indenting where not needed.

**Solution:**
Ensure consistent use of spaces or tabs for indentation across the entire block of code.
```

---

```markdown
# Nesting Conditional Statements

A **conditional** can be **nested** inside another.

```python
num = int(input("Input an integer: "))
if num > 0:
    if num < 10:
        print(f"The number {num} is positive and has only one digit")
```

## Key Concepts

- **Nesting**: Placing a conditional statement inside another conditional statement.
- **Conditionals**: Expressions that evaluate to either true or false to determine the execution path.

### Example Code Explanation

1. The program prompts the user to input an integer and assigns it to the variable `num`.
2. The first condition checks if `num` is greater than 0.
   - If true, it moves to the next condition.
3. The nested condition checks if `num` is less than 10.
   - If both conditions are true, it prints that the number is positive and has only one digit.

## Flowchart Description

- **Start**: The flowchart starts with the input of an integer.
- **If Statement**: The first diamond shape represents the first condition (`num > 0`).
- **Condition**: If true, it proceeds to the next condition (`num < 10`).
- **Body of If**: If both conditions are true, it proceeds to execute the body of the if-statement.
- **End**: The process ends after executing the body or when any condition is false.

**Diagram Note**: The flowchart visually represents the decision path of the nested conditions, indicating how the program logically processes input based on the conditions provided.

```

---

```markdown
# Nesting Conditional Statements

A **conditional** can be **nested** inside another.

```python
num = int(input("Input an integer: "))  
if num > 0:  # 1st condition
    if num < 10:  # nested condition
        print(f"The number {num} is positive and has only one digit")
```

- **Core Concept**: This example demonstrates how to check multiple conditions by nesting an `if` statement inside another `if` statement.
- **Explanation**: 
  - The program takes an integer input.
  - The first `if` checks if the number is greater than 0.
  - If true, the nested `if` checks if the number is also less than 10.
  - If both conditions are met, it prints a message confirming the number is positive and single-digit.

## Diagram: Nesting Two `if` Conditions Flowchart

1. **Start**: The process begins.
2. **If statement**: Evaluate the first condition.
3. **Condition**:
   - **TRUE**: Move to the nested condition.
   - **FALSE**: End process.
4. **Nested Condition**:
   - **TRUE**: Execute the body of the nested `if`.
   - **FALSE**: End process.
5. **End**: Conclude if all conditions have been processed.

- **Flowchart Explanation**:
  - This flowchart visualizes the logic of nested conditions.
  - It guides the process through decision points, showing what happens when conditions are true or false.
```

---

```markdown
# Nesting Conditional Statements

A **conditional** can be **nested** inside another.

## Code Example

```python
num = int(input("Input an integer: "))
if num > 0:
    if num == 10:
        print("The number is 0")
    else:
        print("The number is positive")
else:
    print("The number is negative")
```

## Explanation

- **Nesting:** Placing a `conditional` statement within another.
- **Purpose:** Allows for more complex decision-making processes within a program.
- **Example Flow:**
  - If `num` (integer inputted by user) is greater than 0:
    - Checks if `num` is equal to 10.
      - If true, prints "The number is 0".
      - If false, prints "The number is positive".
  - If `num` is not greater than 0:
    - Prints "The number is negative".

## Flowchart Overview

- **Start**: Begin the process.
- **If Statement**: Evaluate the initial condition.
  - **Condition**: Determines if the initial criterion is met.
    - **TRUE Path**:
      - **Nested Condition**: Further evaluates additional criteria.
        - **Body of Nested If**: Executes if nested condition is true.
        - **Body of Nested Else**: Executes if nested condition is false.
    - **FALSE Path**:
      - **Body of Else**: Executes if the initial condition is not met.
- **Statements Below If**: Executes following the evaluation of the condition(s).
- **End**: Terminate the process.

### Note
The flowchart represents the logic flow of two if-else conditions, illustrating how nested conditions function within a program.
```

---

```markdown
# Nesting Conditional Statements

A **conditional** can be **nested** inside another.

### Example Code
```python
num = int(input("Input an integer: "))
if num > 0:  # 1st condition
    if num == 10:  # nested condition
        print("The number is 0")  # body of nested if
    else:
        print("The number is positive")  # body of nested else
else:
    print("The number is negative")  # body of else
```

### Key Concepts

- **Nesting Conditionals**: Placing an `if` statement inside another `if` statement.
- **Outer Condition**: The initial `if` statement that determines the first branch.
- **Nested Condition**: The `if` statement inside the outer `if`, providing additional checks and branches.

### Flowchart Explanation

- **Start**: Begins the process.
- **If Statement**:
  - **Condition**: Evaluates the first `if`.
  - **TRUE Path**: Proceeds if the condition is true.
    - **Nested Condition**: Another `if` statement is evaluated.
      - **TRUE**: Executes the body of nested `if`.
      - **FALSE**: Executes the body of nested `else`.
  - **FALSE Path**: Executes the body of `else`.
- **End**: Process concludes after conditions are evaluated.

The flowchart illustrates the logical flow of nested conditionals, showing how different paths are taken based on truth values.
```

---

```markdown
# Iterative Statements

Iterative statements enable the **repetition of a specific block of code**, allowing the execution of the same set of instructions multiple times **based on a defined condition or iteration criteria**.

## Loops

Loops control the repetition of a set of instructions through:

- **Condition evaluation using `while` loops**
- **Counter control using `for` loops**
```

---

```markdown
# Iterative Statements

Iterative statements enable the **repetition of a specific block of code**, allowing the execution of the same set of instructions multiple times **based on a defined condition or iteration criteria**.

## Loops

Loops control the repetition of a set of instructions through:

- **Condition evaluation** using `while` loops
- **Counter control** using `for` loops

The number of repetitions may or may not be known in advance.

### Example:

- Calculate the sum of ten numbers.
- Calculate the sum of the digits of an integer.
```

---

```markdown
## While Statement

**Definition:**
It enables the repeated execution of a group of statements as long as a specified condition remains true.

### Syntax:
```
while <condition>:
    <expression>
    <expression>
    …
```

- **Condition:** Evaluates to `true` or `false`.
- **Execution:**
  - If `<condition>` is `true`, all statements within the `while` loop are executed.
  - `<condition>` is re-evaluated after each loop iteration.
  - This process repeats until `<condition>` becomes `false`.
  - The body of the `while` must contain logic to eventually make the condition `false` and allow for loop termination.

### Flowchart:

- **Start**: Begin loop evaluation.
- **Condition**: Check if `true` or `false`.
  - If `TRUE`:
    - Execute the **body of while**.
    - Re-evaluate **Condition**.
  - If `FALSE`:
    - **End** loop.

[Flowchart Diagram of While Loop](#)
```

---

```markdown
# While Loop Example

## Objective
Write a Python program to calculate the sum of the digits of a user-input integer.

## Steps

1. **Design the Algorithm.**
2. **Code the Program Implementing Your Algorithm.**
3. **Identify the Condition Expression and the Body of It.**

## Algorithm Design
- Start with an integer input from the user.
- Initialize a variable to store the sum of digits.
- Use a loop to iterate through the digits of the number.
- In each iteration, extract the last digit and add it to the sum.
- Remove the last digit from the number.
- Continue the loop until all digits are processed.

## Python Code Example
```python
number = int(input("Enter an integer: "))
sum_of_digits = 0

while number > 0:
    digit = number % 10
    sum_of_digits += digit
    number //= 10

print("Sum of digits:", sum_of_digits)
```

## Flowchart Description

- **Start**: Initiate the process.

- **While Statement**:
   - **Condition**: 
     - Check if the number is greater than 0.
   - **TRUE**: Execute the body of the while loop.
   - **FALSE**: Exit the loop and end the process.

- **Body of While**:
   - Extract the last digit using modulus operation.
   - Add the digit to the cumulative sum.
   - Remove the last digit from the number using integer division.

## Flowchart Key Elements

- **Start/End**: Indicate the beginning and conclusion of the algorithm.
- **Condition**: Determines whether the loop continues or ends.
- **Body of While**: Contains operations carried out in each iteration.

### Note
The above flowchart helps visualize the logical sequence of operations in a `while` loop, specifically for summing the digits of a number. It illustrates the cyclical nature of loops and the importance of condition checks.

![While Loop Flowchart](while-loop-flowchart)
```

---

```markdown
## while - example

**Task:** Write a Python program to calculate the sum of the digits of a user-input integer.

### 1. Design the Algorithm

- **Input:** Request the user to input an integer number, let's call it `num`.

- **Steps:**
  - **Step 1:** Initialize a result variable to 0.
  - **Step 2:** Repeat the following steps until `num` equals 0:
    - Get the last digit of `num` and add it to the result variable.
    - Remove the last digit of `num`.

- **Output:** Print the resulting sum stored in the result variable.

### Diagram Description

A flowchart is provided to visually represent the while loop process:

- **Start:** 
  - Initialize the process.

- **While Statement:**
  - **Condition:** Check if `num` is not equal to 0.
  - **Body of While:** 
    - Perform the operations to add the last digit to the result and remove the last digit from `num`.
  - **End:** 
    - Conclude the loop when `num` equals 0.

This flowchart guides the implementation of the algorithm using a while loop in Python.

### Relevant Python Code Example

```python
# Request input from user
num = int(input("Enter an integer: "))

# Initialize result variable
result = 0

# Loop to sum digits
while num > 0:
    # Add last digit to result
    result += num % 10
    # Remove last digit
    num = num // 10

# Output the result
print("Sum of the digits is:", result)
```
```

---

```markdown
## While Loop - Example

**Task:**  
Write a Python program to calculate the sum of the digits of a user-input integer.

### Steps:

1. **Design the Algorithm:**  
   - Input an integer from the user.
   - Initialize `suma` to 0.
   - Use a `while` loop to iterate as long as the integer is not 0.
   - Within the loop, add the last digit of the integer to `suma`.
   - Remove the last digit from the integer.
   - Once the loop ends, `suma` will contain the sum of the digits.

2. **Code Implementation:**  
   ```python
   num = int(input("Input an integer: "))
   init_num = num
   suma = 0
   while num != 0:
       suma = suma + num % 10
       num = num // 10
   print(f"The sum of the digits of {init_num} is {suma}")
   ```

### Flowchart Explanation:

- **Start:** Begin the flowchart.
- **While Statement:** Check the condition of the loop.
- **Condition:** Evaluate if the integer is not equal to 0.
  - **TRUE:** If true, execute the body of the `while` loop.
  - **FALSE:** If false, terminate the loop.
- **Body of While:** 
  - Add the last digit to `suma`.
  - Remove the last digit from the integer.
- **End:** Complete the program after exiting the loop.

*Note: The diagram visually represents the flow of logic for a `while` loop, highlighting the condition check and loop execution.*
```

---

```markdown
# While Loop - Example

**Objective**: Write a Python program to calculate the sum of the digits of a user-input integer.

### Steps to Solve the Problem:

1. **Design the Algorithm**:
   - Understand the task: Summing the digits of a number.
   - Approach: Use a loop to repeatedly extract and sum each digit.

2. **Code the Program Implementing Your Algorithm**:
   - Use a `while` loop to iterate over each digit.

3. **Identify the Condition Expression and the Body of the Loop**:
   - **Condition**: The loop continues while `num` is not zero.
   - **Body of the While**: Add the last digit to the sum and remove the last digit from `num`.

### Example Code:

```python
num = int(input("Input an integer: "))
init_num = num
suma = 0
while num != 0:  # condition
    suma = suma + num % 10  # body of while
    num = num // 10

print(f"The sum of the digits of {init_num} is {suma}")
```

### Explanation of the Code:

- **Input**: The user inputs an integer.
- **Variables**:
  - `init_num`: Stores the original number for printing later.
  - `suma`: Accumulates the sum of the digits.
- **While Loop**:
  - **Condition**: `num != 0` ensures the loop continues until all digits have been processed.
  - **Operations in the Loop**:
    - `suma = suma + num % 10`: Extracts the last digit and adds it to `suma`.
    - `num = num // 10`: Removes the last digit from `num`.

### Flowchart:

- **Start**: Begin at the entry point.
- **While Statement**: Check the condition.
  - **Condition**: Is `num != 0` true?
  - **TRUE**: Execute the body of the while loop.
  - **FALSE**: Exit the loop.
- **Body of While**:
  - Add the last digit to `suma`.
  - Remove the last digit from `num`.
- **End**: Exit the process after completing the loop.

The while loop continues to process each digit of the number until all digits are added to `suma`, at which point the loop ends and the final sum is printed.
```

---

```markdown
# For Statement - In Sequence

1. **For statement using a sequence**: Enables iteration over a sequence, executing a specified block of code for each element.

## Syntax

```python
for <variable> in <seq>:
    <expression>
```

- **For each iteration of the loop**:
  - **In the 1st iteration**:
    - `<variable>` takes the first value of `<seq>`.
  - **In subsequent iterations**:
    - `<variable>` takes the next value of `<seq>`.

- This continues until `<variable>` reaches the last element of `<seq>`.

- **Data type of `<variable>`**:
  - It is the same as the elements in `<seq>`.

## Flowchart Explanation

1. **Start**: Begin the for loop process.
2. **Item from seq/range**: Select an item from the sequence or range.
3. **Execute statements(s)**: Run the block of code for the current item.
4. **Update next item in seq/range**: Move to the next item in the sequence or range.
5. **If no more item in seq/range**: 
   - If there are more items, loop back to step 2.
   - If no more items, proceed to the end.

6. **End**: Concludes the iteration process once all elements are processed.

*For loop flowchart* clearly illustrates the process of iterating over a sequence using a for loop.
```

---

```markdown
## For Statement - In Sequence

1. **For statement using a sequence**: It enables the iteration over a sequence, executing a specified block of code for each element.

### Syntax
```python
for <variable> in <seq>:
    <expression>
    …
```

- **For each iteration of the loop**, `<variable>` takes a different value:
  - **In the 1st iteration**:
    - `<variable>` takes the first value of `<seq>`
  - **In subsequent iterations**:
    - `<variable>` takes the next value of `<seq>`
- This continues until `<variable>` reaches the last element of `<seq>`.

### Example
```python
name = input("Input your name: ")
for letter in name:
    print(letter)
```

### Diagram: For loop flowchart

1. **Start**: Begin the loop.
2. **For variable in seq/range**: Check if there are more items in the sequence/range.
3. **Item from seq/range**: Get the current item from the sequence/range.
4. **Execute statement(s)**: Perform operations for the current item.
5. **Update next item in seq/range**: Move to the next item in the sequence/range.
6. **If no more item in seq/range**: If there are no more items, proceed to end.
7. **End**: Finish the loop execution.
```

---

```markdown
# For Statement - In Range

## Overview
- **For statement using a range**: Enables iteration over a range of values, executing a specified block of code for each value in the range.

## Syntax
```python
for <variable> in range(<some_num>):
    <expression>
```

- `<some_num>`: A positive integer value.
- **Iterations**:
  - **1st Iteration**: `<variable>` takes the value 0.
  - **Subsequent Iterations**: `<variable>` takes the previous value +1.
- Continues until `<variable>` reaches the last element of the range: `<some_num> - 1`.

## Data Type
- `<variable>` is of data type: **int**

## Flowchart Description
- **Start**: Initiate the loop.
- **Item from seq/range**: Begin with the initial item.
- **Execute statements(s)**: Perform the operations or expressions inside the loop.
- **Update**: Move to the next item in seq/range.
- **End**: Exit the loop when all items have been iterated over.

```
```

---

```markdown
# For Statement - In Range

## Core Concepts

- **For statement using a range**: Enables iteration over a range of values, executing a specified block of code for each value in the range.

### Syntax
```plaintext
for <variable> in range(<some_num>):
    <expression>
    ...
```

- `<some_num>`: A positive integer value.
- For each iteration of the loop, `<variable>` takes a different value:
  - **In the 1st iteration**: `<variable>` takes the value `0`.
  - **In subsequent iterations**: `<variable>` takes the previous value + 1.
- This continues until `<variable>` reaches the last element of the range: `<some_num> - 1`.

### Example
```python
for i in range(5):
    print(i)
```

## Flowchart Description

- **Start**: Indicates the beginning of the loop process.
- **Item from Sequence/Range**: Retrieves the next item from the sequence or range.
- **Execute Statement(s)**: The block of code executed for each item in the range.
- **If No More Item in Sequence/Range**: Checks if there are more items. If not, the loop ends.
- **End**: Marks the conclusion of the loop process.

### Flowchart Steps
1. **Start**: Begin the for loop process.
2. **Item from Sequence/Range**: Initialize the loop variable with the first item in the range.
3. **Execute Statement(s)**: Perform the loop's code block.
4. **Update Next Item in Sequence/Range**: Move to the next item.
5. If the end of the range is reached, end the loop. Otherwise, repeat from step 2.

This flowchart provides a visual representation of how the for loop processes each element in a specified range.
```

---

```markdown
# For statement - in range (start, stop, step)

## Concept

The `for` statement using a **range** enables the iteration over a range of values, executing a specified block of code for each value in the range.

## Syntax

```python
for <variable> in range(<start>,<stop>,<step>):
    <expression>
```

- `<start>`, `<stop>`, `<step>` are integers defining the iteration space.
  
## Iteration Process

- **1st iteration**: 
  - `<variable>` takes the `<start>` value.
  
- **Subsequent iterations**:
  - `<variable>` takes the previous value + `<step>`.

This continues until `<variable>` reaches the last element of the range `<stop>` - 1.

## Default Values

- `<start>` = 0
- `<step>` = 1
```

---

```markdown
# For Statement - In Range (Start, Stop, Step)

### Concept
The `for` statement using a range enables iteration over a range of values, executing a specified block of code for each value in the range.

### Syntax
```python
for <variable> in range(<start>, <stop>, <step>):
    <expression>
    …
```

### Explanation
- `<start>`, `<stop>`, `<step>` are integers defining the iteration space.
- For each iteration of the loop, `<variable>` takes a different value:
  - **1st Iteration**: `<variable>` takes the `<start>` value.
  - **Subsequent Iterations**: `<variable>` takes the previous value + `<step>`.
- This process continues until `<variable>` reaches the last element of the range `<stop> - 1`.

### Example
```python
for i in range(-1, 6, 2):
    print(i)
```
```
Output:
-1
1
3
5
```
```
```

---

```markdown
# For Statement - in range (start, stop, step)

## For Loop with Range

A for statement using a **range** enables the iteration over a range of values, executing a specified block of code for each value in the range.

### Syntax

```python
for <variable> in range(<start>,<stop>,<step>):
    <expression>
```

- `<start>`, `<stop>`, `<step>` are integers defining the iteration space.

### Iteration Explanation

- **1st Iteration**:
  - `<variable>` takes the `<start>` value

- **Subsequent Iterations**:
  - `<variable>` takes the previous value + `<step>`

This continues until `<variable>` reaches the last element of the range `<stop>-1`.

### Example

```python
for i in range(5, 11):
    print(i)
```

```python
for i in range(5, 11, 2):
    print(i)
```
```
```

---

```markdown
## For Loop Example

### Task
Write a Python program to calculate and print the sum of the first 5 natural numbers.

### Steps

1. **Design the Algorithm.**
   - Understand the problem: Calculate the sum of the first 5 natural numbers (1, 2, 3, 4, 5).

2. **Code the Program Implementing Your Algorithm Using a For Statement.**
   ```python
   total_sum = 0
   for number in range(1, 6):
       total_sum += number
   print("Sum of the first 5 natural numbers is:", total_sum)
   ```

3. **Identify the Start, Stop, Step Values, and the Body of the Loop.**

   - **Start:** 1
   - **Stop:** 6 (The `range` function is non-inclusive of the stop value, hence it stops at 5.)
   - **Step:** Default is 1 (implicit in `range(1, 6)`)
   - **Body of the Loop:** `total_sum += number` (This accumulates the sum of the numbers.)

### Flowchart Explanation

- **Start**: Begin the process.
- **For Loop Structure**: 
  - *Initialization*: `for variable in seq/range:`
  - *Sequence Execution*:
    - Retrieve `item from seq/range`.
    - Execute the statements.
  - *Check for more items*: If no more items in `seq/range`, proceed to end.
  - *Iteration*: Update the next item in `seq/range` and repeat the process.
- **End**: Conclude the loop once all items have been processed.
```

---

```markdown
# For - Example

Write a Python program to calculate and print the sum of the first 5 natural numbers.

## 1. Design the Algorithm

- **Input:** empty

- **Steps:**
  - Step 1: Initialize a result variable to 0.
  - Step 2: Use an iteration variable to iterate from 1 to 6.
    - At each iteration, add the current number of the iteration variable to the sum.

- **Output:** print the resulting sum.

## Flowchart Description

- **Start**: Begin the process.
- **For Loop**: Execute statements for each variable in given sequence/range.
- **Decision**: Check if there is an item from sequence/range.
  - If yes, execute statements for the item.
  - If no more items, end the loop.
- **Loop Update**: Automatically update to next item in sequence/range if available.
- **End**: Conclude the process.

![For Loop Flowchart](#)
```

---

```markdown
## For - Example

### Problem Statement
Write a Python program to calculate and print the sum of the first 5 natural numbers.

1. **Design the algorithm.**
2. **Code the program implementing your algorithm using a for statement.**

### Python Code Example

```python
suma = 0
for i in range(1, 6):
    suma = suma + i
print(f"The sum of the first 5 natural numbers is {suma}")
```

### Explanation
- **Initialize**: Start by setting `suma` to 0.
- **Loop through numbers 1 to 5** using `range(1, 6)`, since the range function is exclusive of the upper bound.
- **Accumulate the sum**: For each number `i`, add it to `suma`.
- **Output Result**: Print the final sum after the loop.

### For Loop Flowchart

The flowchart on the right provides a visual representation of the algorithm:

1. **Start**: Begin the process.
2. **Condition Check**: For variable `in seq/range`.
   - Isolate an item from the sequence or range.
3. **Execute Statement(s)**:
   - If there are more items, execute statements involving the current item.
   - Update to the next item.
4. **End**: Once all items have been processed, the loop ends.

The flowchart illustrates:
- **Control Flow**: How the loop iterates over each item.
- **Execution Path**: Decision points and loops.
- **Completion**: Ends when there are no more items to process.
```

---

```markdown
## for - example

### Task
Write a Python program to calculate and print the sum of the first 5 natural numbers.

### Steps
1. **Design the algorithm**
2. **Code the program** implementing your algorithm using a `for` statement
3. **Identify the** start, stop, step **values and the body of the loop**

### Code Example
```python
suma = 0
for i in range(1,6):
    suma = suma + i
print(f"The sum of the first 5 natural numbers is {suma}")
```

- **Start**: 1
- **Stop**: 6
- **Body of the for**: `suma = suma + i`

### For Loop Flowchart

- **Start**: Begin the program
- **For variable in seq/range**: Create a loop over a sequence or range
- **Item from seq/range**: Access each item in the sequence
- **Execute statements(s)**: Perform operations within the loop
- **Update next item in seq/range**: Move to the next item
- **If no more item in seq/range**: End the loop when sequence is exhausted

A typical sequence of actions:
1. **Initialize**: Start the loop with the first item
2. **Process**: Execute the body of the loop
3. **Iterate**: Loop through all items in the range
4. **Terminate**: End after processing all items
```

---

```markdown
## for - example

**Objective:**  
Write a Python program to calculate and print the sum of the first 5 natural numbers.

### Steps:

1. **Design the Algorithm:**
   - Use a loop to iterate through the first 5 natural numbers.
   - Accumulate the sum of these numbers.

2. **Code the Program Using a `for` Statement:**

   ```python
   suma = 0
   for i in range(1, 6):
       suma = suma + i
   print(f"The sum of the first 5 natural numbers is {suma}")
   ```

   - **Start Value:** `1`
   - **Stop Value:** `6` (non-inclusive, so it goes up to `5`)
   - **Step Value:** Default is `1`
   - **Body of Loop:** `suma = suma + i`

3. **Flowchart Explanation:**
   - **Start:** Begins the process.
   - **For Loop Setup:** Specifies start, stop, and optional step.
   - **Item From Sequence/Range:** Iterates over each number.
   - **Execute Statements:** Code executed on each iteration.
   - **Update Next Item:** Moves to the next item in the sequence.
   - **End:** Loop ends after the final item.

### Question:

- **Can this algorithm be coded using a `while` statement?**

   - Yes, it can be adapted to use a `while` loop with a counter variable to achieve the same result.

### Key Concepts:

- **for Loop:** An iteration construct that processes each item in a sequence/range.
- **Range Function:** Defines start, stop (exclusive), and step values for iterations.
- **Loop Body:** Code block executed repeatedly during each loop iteration until the condition is met.

### Example:

This example program uses a `for` loop to calculate the sum of natural numbers. It demonstrates the start and stop points in sequence with the loop’s body performing the accumulation of sums.
```

---

```markdown
# For Loop - Example

## Problem Statement

Write a Python program to calculate and print the sum of the first 5 natural numbers.

## Steps to Solve

1. **Design the Algorithm**
2. **Code the Program Implementing Your Algorithm Using a `for` Statement**
3. **Identify the `start`, `stop`, `step` Values and the Body of the Loop**

## Code Examples

### For Loop Implementation

```python
suma = 0
for i in range(1, 6):
    suma = suma + i
print(f"The sum of the first 5 natural numbers is {suma}")
```

- **Key Points:**
  - **Range**: `range(1, 6)`: Starts at 1, stops before 6.
  - **Loop Body**: `suma = suma + i` adds each number to `suma`.

### While Loop Implementation

```python
suma = 0
n = 1
while n < 6:
    suma = suma + n
    n = n + 1
print(f"The sum of the first 5 natural numbers is {suma}")
```

- **Key Points:**
  - **Condition**: `while n < 6`: Continues while `n` is less than 6.
  - **Loop Body**: 
    - Adds `n` to `suma`.
    - Increments `n` by 1 with `n = n + 1`.

## Summary

Both implementations demonstrate how to calculate the sum of the first 5 natural numbers, illustrating the use of both `for` and `while` loops in Python.

- **For Loop**: Uses a range to iterate through numbers directly.
- **While Loop**: Uses a condition and manual increment to achieve the same goal.
```

---

```markdown
# While vs For

| **for**                                          | **while**                                              |
|--------------------------------------------------|--------------------------------------------------------|
| The number of iterations is known                | The number of iterations doesn't have to be known      |
| It uses a counter (iteration variable)           | It can use a counter, but it must be manually initialized before the loop and manually incremented inside the loop |
| It may end prematurely using the break statement | It may end prematurely using the break statement       |
| Not always can be rewritten as a while loop      | It can be rewritten as a for loop                      |

## Key Concepts

- **For Loop**:
  - Best used when the number of iterations is predetermined.
  - Uses a counter that is typically managed automatically within the loop statement.
  - Can exit early if necessary using a `break` statement.

- **While Loop**:
  - Useful when the number of iterations is not known in advance.
  - Requires manual management of iteration variables (initialize beforehand and increment within the loop).
  - Can also terminate before the condition becomes false using a `break` statement.

## Conversion

- While loops are more flexible and can always be rewritten as a for loop if desired.
- Not all for loops can be easily converted into while loops, especially when the iteration logic is complex or when its termination is not strictly numeric.

```

---

```markdown
# Nesting Statements

Iterative and conditional statements can nest other statements, both conditional and iterative. **A loop can be nested inside another.**

- **Nested Loops:**
  - `for … for …`
  - `for … while …`
  - `while … for …`
  - `while … while …`

A loop can be nested inside a conditional, and a conditional inside a loop.

- **Nested Conditionals with Loops:**
  - `if … for …`
  - `if … while …`
  - `while … if …`
  - `for … if …`

This technique allows for more complex and flexible control flow in a program.
```

---

```markdown
# Nesting statements - exercise

Write a python program that inputs a sequence of natural numbers, terminated by -1, and calculates and prints the sum of the digits for each natural number read.

1. **Design the algorithm.**
2. **Code the program implementing your algorithm using `while` statements.**
3. **Identify the nesting statements.**

## Key Concepts

- **Algorithm Design**: Develop a step-by-step strategy to solve the problem.
- **While Loops**: Use `while` loops to repeatedly execute a block of code as long as a condition is true.
- **Nesting Statements**: Using control structures like loops and conditionals inside one another.

## Steps to Solve the Exercise

1. **Design the Algorithm**:
   - Prompt the user to input a natural number.
   - Check if the input is `-1`. If yes, terminate the program.
   - Otherwise, calculate the sum of the digits of the number.
   - Print the sum.
   - Repeat until `-1` is entered.

2. **Python Code Implementation**:
   ```python
   while True:
       number = int(input("Enter a natural number (-1 to terminate): "))
       if number == -1:
           break
       
       digit_sum = 0
       for digit in str(number):
           digit_sum += int(digit)
       
       print(f"Sum of the digits: {digit_sum}")
   ```

3. **Identify the Nesting Statements**:
   - The `for` loop is nested within the `while` loop.
   - This structure allows repeated sum calculation for each input natural number.

## Explanation

- **Natural Numbers**: Positive integers (1, 2, 3, ...).
- **Sum of Digits**: Calculate by converting the number to a string, iterating over each character, converting it back to an integer, and summing.
- **Termination Condition**: Use `-1` as a signal to stop taking any more input and exit the loop.
```

---

```markdown
# Nesting Statements - Exercise

Write a Python program that inputs a sequence of natural numbers, terminated by `-1`, and calculates and prints the sum of the digits for each natural number read.

## 1. Design the Algorithm

Repeat the following steps until the input number is `-1`:

- **Input:** Request the user to input an integer number, let's call it `num`.

  - **Step 1:** Initialize a result variable to `0`.
  - **Step 2:** Repeat the following steps until `num` equals `0`:
    - Get the last digit of `num` and add it to the result variable.
    - Remove the last digit of `num`.

- **Output:** Print the resulting sum stored in the result variable.
```

---

```markdown
# Nesting Statements - Exercise

**Objective:**  
Write a Python program that inputs a sequence of natural numbers, terminated by -1, and calculates and prints the sum of the digits for each natural number read.

1. **Design the Algorithm:**
   - Continuously prompt the user to enter a natural number.
   - Calculate the sum of the digits for each number.
   - Terminate the program when -1 is entered.

2. **Code the Program Implementing Your Algorithm Using `while` Statements:**

   ```python
   num = int(input("Enter an integer (-1 to exit): "))
   while num != -1:
       suma = 0
       while num != 0:
           suma = suma + num % 10
           num = num // 10
       print(f"The sum of the digits is {suma}")
       num = int(input("Enter an integer (-1 to exit): "))
   ```

**Program Explanation:**
- The outer `while` loop continues to execute as long as the input number is not -1.
- The variable `suma` is initialized to 0 for each new number to store the sum of its digits.
- The inner `while` loop calculates the sum of the digits:
  - `num % 10` gives the last digit of the number.
  - `suma` accumulates these digits.
  - `num // 10` removes the last digit from `num`.
- Once the sum is calculated, it prints the result.
- The process repeats with a new number input until -1 is entered, terminating the program.
```

---

```markdown
## Nesting statements - exercise

**Task:** Write a python program that inputs a sequence of natural numbers, terminated by -1, and calculates and prints the sum of the digits for each natural number read.

**Steps:**

1. **Design the algorithm.**
2. **Code the program implementing your algorithm using while statements.**
3. **Identify the nesting statements.**

### Python Code Example

```python
num = int(input("Enter an integer (-1 to exit): "))
while num != -1:            # outer loop
    suma = 0
    while num != 0:         # inner/nested loop
        suma = suma + num % 10
        num = num // 10
    print(f"The sum of the digits is {suma}")
    num = int(input("Enter an integer (-1 to exit): "))
```

### Explanation
- **Outer Loop:** This loop continues to read numbers until -1 is entered, which serves as the termination condition.
  
- **Inner/Nested Loop:** This loop calculates the sum of the digits of the number. It:
  - Initializes the sum with 0.
  - Continuously adds the last digit of the number to `suma` (using `num % 10` to extract the last digit).
  - Reduces the number by removing the last digit (using integer division `num // 10`).

- **Output:** For each number, the program prints the sum of its digits.

### Key Points
- **Nesting Statements:** Refers to the use of one loop inside another. Here, the inner loop is nested within the outer loop.
- **Termination:** The program gracefully exits the loop when the sentinel value `-1` is entered.
- **Modulus and Division Operations:** Essential for breaking down numbers digit by digit.
```

---

```markdown
# Error Handling

**Core Concepts and Explanations:**

- **Error Handling**: A crucial aspect of software development, aiming to manage and respond to runtime and syntax errors effectively to ensure smooth program execution.

**Definitions:**

- **Error**: An abnormal condition encountered during program execution, often disrupting the normal flow and potentially crashing the program.
- **Exception**: A specific type of error that can be managed programmatically within a block of code.

**Key Techniques:**

1. **Try-Catch Blocks**: 
   - **Try block**: Contains code that might throw an exception.
   - **Catch block**: Contains code to handle exceptions thrown in the try block.

   ```python
   try:
       # Code that may cause an exception
   except SomeException:
       # Code to handle the exception
   ```

2. **Finally Block**:
   - Executes regardless of whether an exception occurs, often used for cleanup tasks.

   ```python
   try:
       # Code that may cause an exception
   except SomeException:
       # Handling code
   finally:
       # Cleanup code
   ```

3. **Raising Exceptions**: 
   - Use the `raise` keyword to generate an exception if a condition is met.

   ```python
   if some_condition:
       raise SomeException("Error message")
   ```

**Key Arguments or Reasoning:**

- **Graceful Degradation**: Implementing error handling to allow parts of an application to continue operating instead of failing entirely.

- **Logging**: Keeping track of errors and exceptions to facilitate debugging and maintain system integrity.

- **User Experience**: Providing user-friendly error messages and fallbacks to maintain usability during failures.

**Examples:**

- **Handling Division by Zero**:

   ```python
   try:
       result = x / y
   except ZeroDivisionError:
       print("Cannot divide by zero!")
   ```

- **Resource Cleanup**:

   ```python
   try:
       file = open('file.txt', 'r')
       # Perform file operations
   except IOError:
       print("An error occurred reading the file")
   finally:
       file.close()
   ```

**Detailed Descriptions:**

- **Error Propagation**: An uncaught error in a block of code moves up the call stack until it is caught or causes the program to terminate.

- **Custom Exceptions**: Define user-specific exceptions by extending the base Exception class to handle the specific needs of an application.

   ```python
   class MyCustomException(Exception):
       pass

   try:
       # Some operation
   except MyCustomException:
       # Handle custom exception
   ```
```

---

```markdown
# Errors in Programs

Three kinds of errors can occur in a program.

## Syntax Errors:
- **Definition**: Indicate violations of the language's grammatical rules.
- **Effect**: Prevent the interpreter from parsing the code correctly.
- **Detection**: Detectable during interpretation.
- **Resolution**: Involves correcting the code to adhere to Python's syntax rules for proper execution.
- **Examples**: 
  - Incorrect indentation
  - Misplaced punctuation
  - Typos

## Runtime Errors:
- **Definition**: Do not appear until we run the program.
- **Effect**: Interrupt the execution of the program due to unexpected conditions.
- **Other Name**: Also called exceptions because they usually indicate something exceptional (and bad) has happened.
- **Examples**: 
  - Dividing by zero
  - Accessing an index that doesn't exist in a list
  - Trying to use a variable that hasn't been defined

## Semantic Errors:
- **Definition**: The code will run without generating error messages, but the output or behavior may not align with the programmer's intent.
- **Effect**: The meaning of the program (its semantics) is wrong.
```

---

```markdown
## Correcting errors

Programming errors are called **bugs** and the process of tracking them down and correcting them is called **debugging**.

**Debugging** is the process of **identifying**, **analyzing**, and **resolving** errors or bugs within a computer program to ensure its correct and intended functionality. It involves:

- Examining the interpreter output message.
- Examining the code.
- Tracing the program's execution.
- Inspecting variable values.
- Using debugging tools.

**Debugging** is one of the most intellectually rich, challenging, and interesting parts of programming.
```

---

```markdown
# Handling Syntax Errors

When encountering syntax errors in Python, **for each error**, repeat the process:

### ➝ Examine the output console
- Read the line and column where the error is reported
- Read the error message

### ➝ Try to understand the error
- Consider the syntax rules of Python and compare them to the code in question.

### ➝ Make the necessary corrections
- Ensure the code aligns with Python's syntax rules.

### Tips:
- Address errors **one at a time**.
- An error message pointing to a specific line that seems correct may reveal an error from the lines leading up to the indicated one.
```

---

```markdown
### Syntax Error - Example

In this example, we're examining a syntax error in a Python script. Here's a breakdown of the key components illustrated:

#### Key Concepts

- **Syntax Error**: This occurs when the Python code violates the syntax rules of the language. Syntax errors prevent the code from being compiled or executed.

- **Indentation Error**: Python relies on indentation to define blocks of code. An `IndentationError` indicates an issue with the placement of indents in the code.

#### Detailed Explanation

- **Code Example**:
  ```python
  num = int(input("Enter an integer (-1 to exit): "))
  while num != -1:
      suma = 0
      while num != 0:
          suma = suma + num%10
      num = num // 10
      print(f"The sum of the digits is {suma}")
      num = int(input("Enter an integer (-1 to exit): "))
  ```

- **Syntax Highlight**: The code editor visually highlights areas where syntax issues are detected, helping users identify lines that need correction.

- **Error Message**: 
  - **Error Type**: `IndentationError: unexpected indent`
  - This error message informs the programmer that there is an unexpected indent character that disrupts the flow of the program.

- **Error Location**: The error occurs at a specific file and line, which is indicated in the code editor's terminal output:
  - File: `/home/macia/Escriptori/CF25/S11/add_digits.py`
  - Line: 6

#### Resolution

To resolve this error, ensure that the indentation is consistent across related blocks of code. Each nested block should be indented the same amount, usually by four spaces or a tab.

#### Example of Correct Indentation

Ensure the indented blocks align correctly:

```python
num = int(input("Enter an integer (-1 to exit): "))
while num != -1:
    suma = 0
    while num != 0:
        suma = suma + num % 10
        num = num // 10
    print(f"The sum of the digits is {suma}")
    num = int(input("Enter an integer (-1 to exit): "))
```

By maintaining correct indentation, the code will avoid syntax errors related to misalignment.
```

---

```markdown
# Handling Runtime Errors

To handle runtime errors, follow a similar approach to handling syntax errors, but with the additional step of **testing**. 

- After making corrections, test the code to ensure that the runtime error has been resolved. 
- This may involve running the program with different inputs to cover various scenarios.
```

---

```markdown
# Runtime Error - Example

### Code Snippet
```python
num = int(input("Enter an integer (-1 to exit): "))
while num != -1:
    suma = 0
    while num != 0:
        suma = suma + num%0
        num = num // 10
    print(f"The sum of the digits is {suma}")
    num = int(input("Enter an integer (-1 to exit): "))
```

### Error Details
- **Error Type**: `ZeroDivisionError`
- **Error Message**: integer modulo by zero
- **Error Location**: 
  - File: `/home/macia/Escriptori/CF25/S11/add_digits.py`
  - Line: 5 in the code

### Explanation
- **ZeroDivisionError**: Occurs when there is an attempt to divide by zero in the code.
- **Cause in Example**: The modular operation `num%0` in line 5 is dividing `num` by zero, leading to this error.

### Correction Strategy
To fix the error, ensure that the divisor is not zero. Modify the program logic to avoid dividing by zero during modular operations.

### Key Concepts
- **Modular Operation**: `num % divisor` returns the remainder of division of `num` by `divisor`.
- **Runtime Errors**: Errors that occur during program execution. Addressed through debugging to correct logic or computation flaws.
```

---

```markdown
# Handling Semantic Errors

Handling semantic errors in Python involves the use of **debugging tools** to:

- Trace the program's execution.
- Inspect variable values.

A **debugger** allows stopping the program at any point during execution and executing its instructions step by step. This enables the inspection of the values of all the program's variables at each execution line.
```

---

```markdown
# Comments: Enhancing Code Clarity

Comments are essential elements in any programming language that serve to **explain and document** code.

Python provides two primary ways to include comments:

- **Single-Line Comments:** These comments are created using the hash symbol `#` at the beginning of the comment line.

- **Multi-Line Comments:** For more extensive explanations that span multiple lines, Python offers multi-line comments enclosed in triple double-quotes (`"""`) at the beginning and end of the comment block.

## Examples

```python
# This is a single-line comment
a = 2  # single-line comment too

"""
This is a multi-line 
comment
"""
```
```

---

```markdown
# Assignment Preparation

## Core Concepts

- **Readiness for Assignment**: The slide indicates that you are prepared to proceed with the given task. It's important to understand the core requirements and expectations for successful completion.

- **Self-Assessment**: Evaluate your own understanding and ensure that you have all the necessary resources and knowledge before starting.

## Study Tips

- **Understanding Requirements**: Break down the assignment into manageable sections. Identify the main objectives and criteria for successful completion.

- **Research and Resources**: Gather all necessary materials, such as textbooks, articles, and any previous notes that may be relevant.

- **Time Management**: Plan your schedule to ensure you have enough time to complete the assignment without last-minute rushes.

## Additional Strategies

- **Seek Clarification**: If any part of the assignment is unclear, don't hesitate to reach out to peers or instructors for advice.

- **Drafting and Feedback**: Create a draft version of your assignment and, if possible, get feedback from others to refine and improve your work.

- **Reflective Practice**: After completing the assignment, reflect on what you have learned and how you can apply this knowledge in future tasks.

## Conclusion

- Ensure that you maintain a positive mindset: "Do Good. Do Better." This motto encourages continuous improvement and striving for excellence in your work.
```

---

```markdown
# Questions?

- **Core Concepts and Explanations**
  - Focus on clarifying doubts and encouraging critical thinking.

- **Key Arguments or Reasoning**
  - Importance of asking questions to deepen understanding and promote learning.

- **Motto**
  - "Do Good. Do Better." - Encourages continuous improvement and ethical action.
```
