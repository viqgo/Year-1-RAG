# S10_PythonBasics

```markdown
# Python Basics

## Computing Foundations 2025-2026

---

### Core Concepts and Definitions

**Python Programming Language:**
- Python is a high-level, interpreted programming language known for its readability and simplicity.

### Core Elements of Python

- **Variables and Data Types:**
  - Variables store information to be referenced and manipulated in a program.
  - Common data types include integers, floats, strings, and booleans.

- **Basic Syntax and Structure:**
  - Python uses indentation to define blocks of code.
  - Statements end typically without a semicolon.

- **Control Flow:**
  - **Conditional Statements:** Use `if`, `elif`, and `else` to execute code based on conditions.
  - **Loops:** Use `for` and `while` loops to repeat actions.

### Functions

- **Definition and Use:**
  - Functions are blocks of reusable code that perform a specific task.
  - Defined using the `def` keyword.

- **Example:**
  ```python
  def greet(name):
      return f"Hello, {name}!"
  ```

### Examples and Code Snippets

- **Basic Arithmetic:**
  ```python
  x = 10
  y = 5
  sum = x + y  # Result is 15
  ```

- **Example Control Flow:**
  ```python
  if x > y:
      print("x is greater than y")
  else:
      print("x is less than or equal to y")
  ```

- **Loop Example:**
  ```python
  for i in range(5):
      print(i)
  ```

--- 

### Key Arguments or Reasoning

- **Why Python?**
  - Easy to learn for beginners due to its clear syntax and readability.
  - Widely used in various domains like web development, data science, and automation.

- **Importance of Mastering Basics:**
  - Fundamental understanding of these concepts is critical before moving to advanced topics like libraries or frameworks.
```

---

```markdown
# Variables

Variables are **containers** that hold **data values**.

- They act as **labels** for **memory locations** where **information** can be stored.
- Variables can represent:
  - Numbers
  - Text
  - Logical values
  - More advanced data structures like lists, arrays, images, etc.

Variables allow programmers to **store** and **manipulate** data in a program.

- They act as **named references** to values stored in specific **memory locations**, making the code more readable and easier to develop/understand.

## Example

```python
>>> my_num = 17
>>> my_list = [1, 2]
```

## Diagram Explanation

The diagram illustrates how variables relate to memory storage:

- `my_num` is stored at memory location `0x0C` and has the value `00010001` (binary for 17).
- `my_list` is stored starting at memory location `0x0E`.

Each memory address points to a specific location in the data storage area, clearly demonstrating how variables function as pointers or references to data stored in memory.
```

---

```markdown
### Declaring and Defining a Variable

By its **declaration**, a new variable is **created**, and by its **definition** a value is **assigned** to it.

In Python, we can **declare and define** a variable by using the **assignment operator =**.  
- The variable name is placed to the left of the equal sign `=`. 
- The value to be assigned is placed to the right of the equal sign.

#### Name

- Choose a meaningful name for your variable.

```python
>>> my_num = 17
>>> my_list = [1, 2]
```

#### Value

- The value has an implicit type.

```python
>>> type(my_num)
int
>>> type(my_list)
list
```

#### Diagram Explanation

- **Data Representation**: 
  - The diagram illustrates how variables are stored in memory.
  - The `my_num` variable pointing to the value `17` (represented as `0x0C` in hexadecimal).
  - The `my_list` variable pointing to a list of `[1, 2]` (starting from `0x0E`).

- **Memory Addresses**:
  - The memory locations are depicted in hexadecimal format (e.g., `0x0C`, `0x0E`, `0x0F`).
  - Each variable's corresponding memory address is shown in the diagram.
```

---

```markdown
# Variable Naming

## Semantics
- Variables must be meaningful with respect to their use in a program.

## Syntax
- Variables can contain letters and numbers.
- Variables cannot contain spaces.
- Variables must start with a letter.
- Variables can contain the character "_".
- Variables cannot match a keyword.

## Examples
```python
my_num = 17
my_list = [1, 2]
```
```

---

```markdown
# Keywords

Keywords in Python are reserved words that have special meanings and predefined roles in the language.

```python
import keyword

print(keyword.kwlist)
```

## List of Python Keywords:

- `False`
- `None`
- `True`
- `and`
- `as`
- `assert`
- `async`
- `await`
- `break`
- `class`
- `continue`
- `def`
- `del`
- `elif`
- `else`
- `except`
- `finally`
- `for`
- `from`
- `global`
- `if`
- `import`
- `in`
- `is`
- `lambda`
- `nonlocal`
- `not`
- `or`
- `pass`
- `raise`
- `return`
- `try`
- `while`
- `with`
- `yield`

Keywords are essential in Python as they dictate the framework of the language, providing instructions and syntax that the Python interpreter can understand and execute.
```

---

```markdown
# Variables Access and Reassignment

Once declared and defined, we can perform two main operations on a variable:

1. **Access its value**
   ```python
   >>> my_num
   17
   ```

## Diagram Explanation

- **Data Representation:**

  The diagram on the right illustrates variable storage and access in memory.

  - **`my_num` Variable:**
    - Stored at memory address `0x0C`.
    - The binary representation of the value `17` is `00010001`.

  - **`my_list` Variable:**
    - Stored at memory addresses `0x0E` and `0x0F`.

- **Memory Structure:**
  - The memory is depicted as a vertical stack with each cell representing an addressable unit.
  - Each variable points to its corresponding location in memory.

## Key Concepts

- **Variable Declaration and Definition:**
  - A variable must be declared and defined before it can be accessed or manipulated.

- **Accessing Variables:**
  - Once a variable is defined, its value can be accessed by referencing its name.

- **Binary and Memory Addresses:**
  - Variables are stored as binary data in memory, and each has a specific address.
  - Understanding how data is represented in memory can aid in debugging and optimizing code.
```

---

```markdown
# Variables Access and Reassignment

Once declared and defined, we can perform two main operations on a variable:

1. **Access its value**

   ```python
   >>> my_num
   17
   ```

2. **Assign it a new value: reassignment**

   ```python
   >>> my_num = 18
   ```

   - The new value overwrites the previous one.

   ```python
   >>> my_num
   18
   ```

## Diagram Explanation

- **Data Representation**

  - The diagram on the right shows a memory layout where variables are stored.
  - The variable `my_num` is stored at a specific memory address (0x0C).

### Memory Layout Description

- **Address 0x0C:**  
  - Represents the memory location for the variable `my_num`.
  - Initially stores value `17` (not shown), reassigned to `18` with binary representation `00010010`.

- **Other Variables:**
  - `my_list` is stored at a different memory location (not shown in binary).

### Key Concepts

- **Access**:
  - Retrieving the current value of a variable to use in computations or display.
  
- **Reassignment**:
  - Changing the value of an existing variable, replacing its current stored value.

This concept illustrates variables' mutable nature in programming, typically in languages like Python.
```

---

```markdown
# Variables Access and Reassignment

Once declared and defined, we can perform two main operations on a variable:

1. **Access its value**
   ```python
   >>> my_num
   17
   ```

2. **Assign it a new value: reassignment**
   ```python
   >>> my_num = 18
   ```
   The new value overwrites the previous one.
   ```python
   >>> my_num
   18
   ```

→ **Variables in Python are mutable**: We can change the value they refer to after being defined, even when the new value is of a different type.

---

### Diagram Explanation:

- **Data Structure Visualization**:
  - The diagram shows a memory representation where:
    - `my_num` has a binary value of `00010010` stored at address `0x0C`
    - `my_list` is stored at addresses `0x0E` and `0x0F`

- Variables can point to different types and values over their lifecycle.
```

---

```markdown
# Basic Data Types

## Numeric Types

### Integers

- **Type `int`**: Represents an integer, which is a whole number, either positive or negative.
- **Characteristics**:
  - No decimals.
  - Unlimited length.

#### Example:
```python
year = 2024
type(year)
```
- The output will be `int`, indicating that `year` is an integer type.
```

---

```markdown
# Basic Data Types

## Numeric Types

### Integers
- **Type `int`**: Represents integer numbers.
  - Whole numbers, can be positive or negative.
  - No decimals, of unlimited length.

### Real Numbers
- **Type `float`**: Represents floating-point numbers.
  - Can be positive or negative, with one or more decimal places.
  - Can also represent scientific notation using "E" to indicate the power of 10.
  
  **Examples**:
  ```python
  height = 17.12
  type(height)
  # Output: float
  
  earth_mass = 5.972E24
  type(earth_mass)
  # Output: float
  ```
```

---

```markdown
## Basic Data Types

### Numeric Types

- **Integers**
  - Type `int`, or integer, is a whole number, positive or negative, without decimals, of *unlimited* length.

- **Real Numbers**
  - Type `float`, or "floating point number," is a number, positive or negative, containing one or more decimals.
  - Floats can also be scientific numbers with an "E" to indicate the power of 10.

- **Complex**
  - Type `complex` is a complex number written with a "j" as the imaginary part.
  - While most programming languages lack this feature, in Python they can be defined using the "j" notation or through the function `complex(real, imag)`.

  ```python
  >>> my_complex = 3+2j
  >>> type(my_complex)
  complex
  ```

```

---

```markdown
## Basic Data Types

### Numeric Types

#### ➔ Integers
- **Type `int`**: A whole number, positive or negative, without decimals, of unlimited length.

#### ➔ Real Numbers
- **Type `float`**: A "floating point number" that is a number, positive or negative, containing one or more decimals.
- Floats can also be scientific numbers with an "E" to indicate the power of 10.

#### ➔ Complex
- **Type `complex`**: A complex number written with a "j" as the imaginary part.
- While most programming languages lack this feature, in Python they can be defined using the "j" notation or through the function `complex(real, imag)`.

**Example:**

```python
>>> my_complex2 = complex(4, -1)
>>> type(my_complex2)
complex
```
```

---

```markdown
## Basic Data Types

### Numeric Types

#### Integers
- **Type:** `int`
- **Description:** An integer is a whole number, positive or negative, without decimals, of *unlimited* length.

#### Real Numbers
- **Type:** `float`
- **Description:** A "floating point number" is a number, positive or negative, containing one or more decimals. Floats can also be written in scientific notation using "E" to indicate the power of 10.

#### Complex
- **Type:** `complex`
- **Description:** A complex number includes a real and an imaginary part. In Python, complex numbers are written with a "j" as the imaginary part. They can be defined using the "j" notation or using the function `complex(real, imag)`.

### Exercise 1
Create a new Python script named `S10_Ex1.py` in an appropriate folder using VS Code (or your preferred IDE). In this script:

1. Declare and initialize a variable for each of Python's numeric data types: `int`, `float`, and `complex`.
2. Use clear and meaningful variable names for each type.
3. Run the program, then use the Jupyter Variables tab to view and verify the type and value of each variable.
```

---

```markdown
## Basic Data Types

### Exercise 1 - Possible Solution

Create a new Python script named `S10_Ex1.py` in an appropriate folder using VS Code (or your preferred IDE). In this script, declare and initialize a variable for each of Python's numeric data types: `int`, `float`, and `complex`. Use clear and meaningful variable names for each type. Run the program, then use the IDE’s Variable Explorer to view and verify the type and value of each variable.

```python
# S10_Ex1.py

"""
Data types
"""

year = 2025          # Integer
height = 17.12       # Float
earth_mass = 8.972E24 # Float with scientific notation
my_complex = 3+2j    # Complex number
```

### Jupyter Variables

- **earth_mass**
  - Type: `float`
  - Value: `8.972e+24`

- **height**
  - Type: `float`
  - Value: `17.12`

- **my_complex**
  - Type: `complex`
  - Value: `(3+2j)`

- **year**
  - Type: `int`
  - Value: `2025`

### Explanation

- **Integer (`int`)**: Represents whole numbers without a fractional component.
- **Float (`float`)**: Represents real numbers and is expressed with a decimal point.
- **Complex (`complex`)**: Represents complex numbers which have a real and an imaginary part.

By using the Variable Explorer in your IDE, you can easily verify the type and value of each variable after running the script.
```

---

```markdown
## Basic data types

### Numeric types

- **Integers** - `int`  
- **Real numbers** - `float`  
- **Complex** - `complex`  

### Logic type

- **Boolean**  
  - Type `bool`, or boolean, is a way of representing logic data. A boolean variable can take only two possible values: `True` and `False`.

```python
>>> is_raining = False
>>> type(is_raining)
bool
```
```

---

```markdown
# Basic Data Types

## Numeric Types

- **Integers** - `int`
- **Real numbers** - `float`
- **Complex** - `complex`

## Logic Type

- **Boolean**
  - Type `bool`, or boolean, is a way of representing logic data. 
  - A boolean variable can take only two possible values: `True` and `False`.

## Text-Based Type

- **String**
  - Type `str`, or string, is a sequence of characters, enclosed in single or double quotes.
  - Example:
    ```python
    >>> my_name = "Alice"
    >>> type(my_name)
    str
    ```
```

---

```markdown
# Basic Data Types

## Exercise 1 - Continuation

Use the Python script `S10_Ex1.py` to declare and define two new variables, one being a boolean, and the other one a string. Use meaningful variable names for each. Run the program and check and display the variables' information using the *Jupyter Variables* tab of the IDE.

### Python Script (`S10_Ex1.py`)

```python
"""
Data types
"""

year = 2025
height = 17.12
earth_mass = 8.97E24
my_complex = 3+2j
my_name = "Alice"
is_correct = True
```

### Jupyter Variables

| Name        | Type   | Size | Value      |
|-------------|--------|------|------------|
| earth_mass  | float  |      | 8.97e+24   |
| height      | float  |      | 17.12      |
| is_correct  | bool   |      | True       |
| my_complex  | complex|      | (3+2j)     |
| my_name     | str    | 5    | 'Alice'    |
| year        | int    |      | 2025       |

### Key Concepts

- **Data Types**: Different types of data that variables can hold in Python.
  - **int**: Integer numbers, e.g., `2025`.
  - **float**: Floating-point numbers, e.g., `17.12`.
  - **bool**: Boolean value, `True` or `False`.
  - **complex**: Complex numbers, e.g., `3+2j`.
  - **str**: String, a sequence of characters, e.g., `"Alice"`.

- **Scientific Notation**: Representing large numbers using `E` notation, e.g., `8.97E24`.

- **Jupyter Variables Tab**: A feature in the Jupyter IDE to view and manage variables, showing their names, types, sizes, and current values.
```

---

```markdown
# Type Casting

Type casting, also known as **type conversion** or *type coercion*, refers to the process of **changing the data type** of a variable or value from one type to another.

To perform type conversion in Python, we use the syntax: `new_type(variable or value)`

- `int()` converts to integer
- `float()` converts to floating point number
- `complex()` converts to complex
- `bool()` converts to boolean
- `str()` converts to string

### Example:

```python
>>> my_num = 17
>>> type(my_num)
int
>>> my_num = str(my_num)
>>> type(my_num)
str
```
```

---

```markdown
# Type Casting

Type casting, also known as **type conversion** or **type coercion**, refers to the process of **changing the data type** of a variable or value from one type to another.

To perform type conversion in Python, we use the syntax: `new_type(variable or value)`

- `int()` converts to integer
- `float()` converts to floating point number
- `complex()` converts to complex
- `bool()` converts to boolean
- `str()` converts to string

## Exercise 1 - Continuation
Use the Python script `S10_Ex1.py` and reassign your variables by **type casting** them to new data types (without manually modifying the original values). Run the program, check the variable information using the IDE's **Jupyter Variables tab**, and answer the following questions:

- Are all type casts between non-complex numeric types (e.g., `int` → `float`, `float` → `int`) permitted?
- What happens when converting a `float` to an `int` — does Python round or truncate?
- Can all basic data types (`int`, `float`, `bool`, `complex`) be cast to `str`?
- What is the integer value of `True` and `False` when cast to `int`?
- Can a complex number be cast to an `int` or `float`? What happens if you try?
```

---

```markdown
# Type Casting

## Exercise 1 - Continuation

Use the Python script `S10_Ex1.py` and reassign your variables by **type casting** them to new data types (without manually modifying the original values). Run the program, check the variable information using the IDE's *Jupyter Variables* tab, and answer the following questions:

- **Are all type casts between non-complex numeric types (e.g., int ➔ float, float ➔ int) permitted?**  
  **Answer:** Yes

- **What happens when converting a float to an int — does Python round or truncate?**  
  **Answer:** Truncation

- **Can all basic data types (int, float, bool, complex) be cast to str?**  
  **Answer:** Yes

- **What is the integer value of True and False when cast to int?**  
  **Answer:** True ➔ 1, False ➔ 0

- **Can a complex number be cast to an int or float? What happens if you try?**  
  **Answer:** No. TypeError.

## Example Code from `S10_Ex1.py`:

```python
year = float(2025)
height = int(17.12)
earth_mass = int(8.972E24)
my_complex = str(3+2j)
my_name = "Alice"
is_correct = int(True)
```

## Jupyter Variables Output:

| Name        | Type  | Size | Value                       |
|-------------|-------|------|-----------------------------|
| `earth_mass`| int   |      | 8971999999999999739953152   |
| `height`    | int   |      | 17                          |
| `is_correct`| int   |      | 1                           |
| `my_complex`| str   |      | '(3+2j)'                    |
| `my_name`   | str   |      | 'Alice'                     |
| `year`      | float |      | 2025.0                      |

### Key Concepts

- **Type Casting:** Converting a variable from one data type to another.
- **Truncation:** When casting a `float` to an `int`, the decimal part is removed (not rounded).
- **Boolean to Integer:** In Python, `True` is equivalent to `1` and `False` is equivalent to `0`.
- **Complex Number Casting:** Complex numbers cannot be directly cast to `int` or `float`.
```

---

```markdown
# Constants

In practice, Python constants are **variables with values that are not intended to change**. A common **convention** is to use **uppercase variable names** to represent constants.

- To indicate that their values should not be modified
- To prevent them from being reassigned to a different value

```python
>>> PI = 3.141593
>>> SPEED_OF_LIGHT = 299792458
```
```

---

```markdown
# Expressions

In Python, an expression is a **combination of values, variables, and operators** that can be evaluated to produce a **result** with its own specific type.

Expressions are defined using the syntax: `<value/variable> <operator> <value/variable>` and the result can be **assigned** to a variable:

```
result = <value/variable> <operator> <value/variable>
```

Various types of expressions include:

- **Arithmetic expressions** involving **arithmetic operators** and **numeric data types**
- **Relational expressions** involving **relational/comparison operators**
- **Logical expressions** involving **logic operators** and **logic/boolean data types**
```

---

```markdown
# Arithmetic Operators

| **Syntax Symbol** | **Operation**                        |
|-------------------|--------------------------------------|
| `+`               | Addition                             |
| `-`               | Subtraction                          |
| `*`               | Multiplication                       |
| `/`               | Division                             |
| `//`              | Integer/Floor division               |
|                   | Quotient of the division             |
| `%`               | Modulo                               |
|                   | Remainder of the division            |
| `**`              | Exponentiation                       |

## Core Concepts and Explanations

### Addition (`+`)
- Combines two numbers to form their sum.
- **Example:** `3 + 2` results in `5`.

### Subtraction (`-`)
- Subtracts one number from another.
- **Example:** `5 - 2` results in `3`.

### Multiplication (`*`)
- Multiplies two numbers together.
- **Example:** `3 * 2` results in `6`.

### Division (`/`)
- Divides one number by another, resulting in a floating-point number.
- **Example:** `5 / 2` results in `2.5`.

### Integer/Floor Division (`//`)
- Divides one number by another and floors the result to an integer.
- **Example:** `5 // 2` results in `2`.

### Modulo (`%`)
- Finds the remainder after division of one number by another.
- **Example:** `5 % 2` results in `1`.

### Exponentiation (`**`)
- Raises a number to the power of another.
- **Example:** `3 ** 2` results in `9`.
```

---

# Relational/Comparison Operators

| Syntax Symbol | Operation           |
|---------------|---------------------|
| `<`           | Less than           |
| `<=`          | Less than or equal to|
| `>`           | Greater than        |
| `>=`          | Greater than or equal to |
| `==`          | Equal to            |
| `!=`          | Not equal to        |

## Core Concepts

- **Relational/Comparison Operators**: These are used to compare two values or expressions. The result of a relational operation is a Boolean value, either `True` or `False`.

### Definitions

1. **Less than (`<`)**: Evaluates to `True` if the left operand is less than the right operand.
   
2. **Less than or equal to (`<=`)**: Evaluates to `True` if the left operand is less than or equal to the right operand.

3. **Greater than (`>`)**: Evaluates to `True` if the left operand is greater than the right operand.

4. **Greater than or equal to (`>=`)**: Evaluates to `True` if the left operand is greater than or equal to the right operand.

5. **Equal to (`==`)**: Evaluates to `True` if both operands are equal.

6. **Not equal to (`!=`)**: Evaluates to `True` if the operands are not equal.

### Examples

- **Example 1**: If `a = 5` and `b = 10`,
  - `a < b` evaluates to `True`
  - `a > b` evaluates to `False`

- **Example 2**: If `x = 20` and `y = 20`,
  - `x <= y` evaluates to `True`
  - `x == y` evaluates to `True`

These operators are fundamental in control structures such as loops and conditional statements, enabling decision-making in programming.

---

```markdown
# Logic Operators

| Syntax Symbol | Operation                                                                 |
|---------------|---------------------------------------------------------------------------|
| `and`         | Logical AND (returns True if both operands are True)                      |
| `or`          | Logical OR (returns True if at least one operand is True)                 |
| `not`         | Logical NOT (returns the opposite of the operand's boolean value, i.e., True becomes False and vice versa) |

### Explanation

- **Logical AND (`and`)**:
  - This operation requires both conditions to be True for the entire expression to return True.
  - Example:  
    - `True and True` ⇒ `True`
    - `True and False` ⇒ `False`

- **Logical OR (`or`)**:
  - This operation requires at least one condition to be True for the entire expression to return True.
  - Example:  
    - `True or False` ⇒ `True`
    - `False or False` ⇒ `False`

- **Logical NOT (`not`)**:
  - This operation inverts the boolean value of the operand.
  - Example:  
    - `not True` ⇒ `False`
    - `not False` ⇒ `True`
```

---

```markdown
# Operator Precedence

Understanding operator precedence is crucial for writing clear and predictable code. Operators are evaluated in a specific order, known as precedence, and have an associativity that determines the direction of evaluation when two operators of the same precedence appear in an expression.

| Level | Symbol            | Associativity   |
|-------|-------------------|-----------------|
| 1     | ()                | Left to right   |
| 2     | **                | Right to left   |
| 3     | negation (-x)     | -               |
| 4     | * / // %          | Left to right   |
| 5     | + -               | Left to right   |
| 6     | < <= > >= == !=   | Left to right   |
| 7     | not and or        | Left to right   |

## Key Concepts

1. **Parentheses `()`** have the highest precedence and are evaluated first. They can be used to control the order of evaluation explicitly.

2. **Exponential `**`** is next, with right-to-left associativity. This means expressions like `a ** b ** c` are evaluated as `a ** (b ** c)`.

3. **Negation `-x`** does not have left or right associativity. It applies directly to the operand it precedes.

4. **Multiplication, Division, Floor Division, Modulus `* / // %`** are evaluated with left-to-right associativity. For example, `a * b / c` is evaluated as `(a * b) / c`.

5. **Addition and Subtraction `+ -`** also follow left-to-right associativity.

6. **Comparison Operators `< <= > >= == !=`** evaluate left to right, but they also support chaining. For instance, `x < y <= z` evaluates as `(x < y) and (y <= z)`.

7. **Logical Operators `not`, `and`, `or`** follow left-to-right associativity, with `not` having higher precedence over `and` and `or`. So in `not a and b`, `not` applies only to `a`.

Understanding and applying these rules helps prevent bugs and ensures code behaves as expected. Using parentheses can override default precedence to enforce a specific order of evaluation.
```

---

```markdown
# Operator Exercise

## Exercise:
Evaluate the following expressions, considering operator precedence and associativity.

- **5 + 3 * 2**  
  - Result: → 11  
  - Explanation: Multiplication (*) has higher precedence than addition (+). Calculate 3 * 2 = 6, then 5 + 6 = 11.

- **10 - 4 + 2**  
  - Result: → 8  
  - Explanation: Both operations are addition/subtraction with the same precedence, evaluated left to right. Calculate 10 - 4 = 6, then 6 + 2 = 8.

- **8 / 2 + 3**  
  - Result: → 7.0  
  - Explanation: Division (/) is performed before addition. Calculate 8 / 2 = 4, then 4 + 3 = 7.

- **20 * 2 % 4 + 1**  
  - Result: → 1  
  - Explanation: Multiplication (*) and modulus (%) have the same precedence but modulus is executed first. Calculate 20 * 2 = 40, then 40 % 4 = 0, and finally 0 + 1 = 1.

- **6 == 6 and 2 < 5**  
  - Result: → True  
  - Explanation: Both comparisons return True, and the `and` operator checks if both conditions are True, which they are.

- **7 != 3 or 2 > 5**  
  - Result: → True  
  - Explanation: The first condition 7 != 3 is True, so the `or` operator short-circuits and returns True without evaluating the second condition.

## Operator Precedence and Associativity Table

| Level | Symbol    | Associativity  |
|-------|-----------|----------------|
| 1     | `()`      | Left to right  |
| 2     | `**`      | Right to left  |
| 3     | negation (-x) | -            |
| 4     | `* / // %`| Left to right  |
| 5     | `+ -`     | Left to right  |
| 6     | `< <= > >= == !=` | Left to right |
| 7     | `not and or` | Left to right |

> **Note:** Verify your answer by coding each expression in Python. You can use the REPL for testing.
```

---

```markdown
## Interacting with Users

**Input/output functions** serve as the bridge between Python programs and users. They enable to receive **information from users (input)** and provide **feedback or display results (output)**.

- **Input function: `input()`**  
  - Allows users to enter data through the console, which can then be processed by your program.

- **Output function: `print()`**  
  - Used to communicate information, results, or messages to the user by printing the specified message to the screen, or other standard output device.

This interactive communication between programs and users is a fundamental aspect of building user-friendly and functional applications.
```

---

```markdown
## Input/Output: `print`

`print()` is a built-in Python function that allows the program to display information to the console (standard output device).

```python
>>> print("Hello world!")
Hello world!
```

- We can use `print()` to output string literals and/or variables or expressions.
- We can use semicolons to separate the different arguments to be printed.
- Moreover, `print()` accepts anything regardless of its type.

Example:

```python
>>> num = 17
>>> print("My num value is", num)
My num value is 17
```

- By default, `print()` adds a newline at the end of the output.
- You can change this behavior using the `end` parameter to specify what should be printed at the end instead.
- This is useful for printing multiple items on the same line or customizing line endings.

Example:

```python
>>> print("Hello", end=" ")
>>> print("world!")
Hello world!
```
```

---

```markdown
## Input/Output: print with f-strings

F-Strings (formatted strings) are a feature in Python introduced in version 3.6 that simplifies the process of embedding variables and expressions within strings. They are known for their convenience and readability in Python programming.

- **Recognition**: They are recognized by starting with the letter `f` before the opening quotation marks.
- **Embedding Variables**: Variables and expressions enclosed in curly braces `{}` are directly replaced with their values.
- **No Extra Spaces**: This notation does not add extra spaces when including variables.

### Example:

```python
>>> name = "Alice"
>>> age = 20
>>> print(f"My name is {name} and I’m {age} years old.")
My name is Alice and I’m 20 years old.
```
```

---

```markdown
## Input/Output: *format* and *round*

When displaying a number on the screen, it's often desirable to show a specific number of integer/decimal digits.

### → format function:
- **Purpose**: Display a float/int on the screen with a chosen number of decimal or integer digits.

**Example 1**:
```python
x = 4.7588
print(format(x, '.2f'))
```
- **Output**: `4.76`

**Example 2**:
```python
month_num = 4
print(format(month_num, '02d'))
```
- **Output**: `04`

### → round function:
- **Purpose**: Display a float with a chosen number of decimal places.

**Example**:
```python
x = 4.7588
print(round(x, 2))
```
- **Output**: `4.76`
```

---

```markdown
# Input/Output: `input`

`input()` is a built-in Python function that allows the program to receive input from the user. It displays a prompt to the user, waits for them to enter something, and then returns the entered value as a **string**.

### Basic Usage

```python
>>> input()
```

### Using `input()` with a Prompt

We can use `input()`, providing a clear and informative prompt to guide the user on what input is expected:

```python
>>> input("Enter your name: ")
Enter your name:
```

### Equivalent Implementation

This is equivalent to:

```python
>>> print("Enter your name: ")
Enter your name:
>>> input()
```
```

---

```markdown
# Input and type cast functions

The `input()` function in Python reads user input as a **string**, regardless of what the user enters. If we want to use the input as a different data type, we need to **type cast** the string input to that specific data type using type casting functions. This casting ensures that the input is interpreted and used in the desired format for calculations and operations.

## Example Code

### String Input

```python
year_str = input("Enter the current year: ")
```

- **Output**: `2025`  
- **Type**: `<class 'str'>`

### Integer Input

```python
year_int = int(input("Enter the current year: "))
```

- **Output**: `2025`
- **Type**: `<class 'int'>`

## Key Concepts

- **Input Function (`input()`)**: Always reads input as a string.  
- **Type Casting**: Converting the input to another data type for calculations.
  - Use `int()` to convert a string to an integer.
```

---

```markdown
## Input/Output Exercise

### Exercise 2:

Create a new Python script in VS Code (or your chosen IDE) called `S10_Ex2.py` and practice using Python’s input/output functions.

- **Output the string literal:** `"Hello world"`.
  
- **Output a string variable** in which you’ve previously assigned your name.
  
- **Output an integer variable** in which you’ve previously assigned your age.
  
- **Input a string** corresponding to the name of the user executing the program, assign it to a variable and output it, indicating the information being displayed.
  
- **Input an integer** corresponding to the age of the user executing the program, assign it to a variable and output it, indicating the information being displayed.
  
- **Output the previously assigned name and age variables.**
  
- **Input a floating-point number** corresponding to the height of the user executing the program, assign it to a variable and output it, indicating the information being displayed and using a single decimal position.
  
- **Output the previously assigned name, age and height variables.**
```

---

```markdown
# Python Basics Exercise

## Exercises:
Create new Python scripts in VS Code (or your chosen IDE) to implement the algorithms designed in the previous session for the following 2 problems:

- **Obtaining the area of a circle.**
- **Calculating the number of hours, minutes, and seconds from an initial total of seconds.**

### 1. Area of a Circle

#### Formula
- The area of a circle is calculated using the formula: 

  \[
  \text{Area} = \pi \times \text{radius}^2
  \]

#### Steps
- Obtain the circle radius from the user.
- Use the formula to compute the area.
- Output the result.

### 2. Time Conversion from Seconds

#### Explanation
- Convert a total number of seconds into hours, minutes, and seconds.

#### Steps
- Obtain the total amount of seconds from the user.
- Calculate hours, minutes, and seconds:
  - **Hours:** 
    \[
    \text{hours} = \text{total seconds} // 3600
    \]
  - **Minutes:**
    \[
    \text{minutes} = (\text{total seconds} \% 3600) // 60
    \]
  - **Seconds:**
    \[
    \text{seconds} = \text{total seconds} \% 60
    \]
- Output the result in the format of hours, minutes, and seconds.

### Important Considerations
- **Data Types:** Ensure proper data type handling (e.g., convert input strings to integers or floats as needed).
- **Variable Names:** Use meaningful and descriptive variable names to enhance code readability.
- **User Interaction:** Obtain inputs through the console and provide clear output for the results.

```

---

```markdown
# String

Type `str`, or string, is a **sequence of characters**, enclosed in single or double quotes. They are **immutable** and can be **indexed**.

- **Immutability**: Once created, strings cannot be modified in-place.
- **Indexability**: Each character within a string is accessible via its position, starting from 0.

### Example

```python
my_string = "This is a text"
print(my_string[0])
```
Output:
```
T
```

```python
my_string[0] = "t"  # ERROR!
```

### Diagram

|   | T | h | i | s |   | i | s |   | a |   | t | e | x | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**index** →| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10| 11| 12| 13|

- The diagram demonstrates how each character in the string "This is a text" is associated with an index, starting from 0.
```

---

```markdown
# String - Operations

**String Comparison:** Python compares strings lexicographically.

| Syntax Symbol | Operation             |
|---------------|-----------------------|
| `<`           | Less than             |
| `<=`          | Less than or equal to |
| `>`           | Greater than          |
| `>=`          | Greater than or equal to |
| `==`          | Equal to              |
| `!=`          | Not equal to          |
```

---

```markdown
# String - Operations

| Syntax Symbol | Operation Description                                                                 |
|---------------|---------------------------------------------------------------------------------------|
| +             | **Concatenation**: Appends values on both sides of the operator                        |
| *             | **Repetition**: Creates new strings by concatenating multiple copies of the same string|
| [ ]           | Returns the character at a given index                                                 |
| [ : ]         | Returns the characters within the specified range                                      |
| in            | Returns true if a character exists in the given string                                 |
| not           | Returns true if a character does not exist in the given string                         |
```

---

```markdown
# String - Operations

### Concatenation

```python
greeting = "Hello"
name = " Alice"
my_String = greeting + name + "!!!"
print(my_String)
```

Output:
```
Hello Alice!!!
```

- **Concatenation**: Joining two or more strings together using the `+` operator.

### Repetition

```python
my_String = greeting + 3*"!"
print(my_String)
```

Output:
```
Hello!!!
```

- **Repetition**: Repeating a string a specified number of times using the `*` operator.

### Access to a Character

```python
my_Char = my_String[2]
print(my_Char)
```

Output:
```
l
```

- **Access to a Character**: Retrieve a character from a string using its index in square brackets `[]`.

### Access to Characters

```python
my_Chars = my_String[4:6]
print(my_Chars)
```

Output:
```
o 
```

- **Access to Characters**: Slice a substring from a string using the `start:end` index range.

### Belonging

```python
"e" in my_String
```

Output:
```
True
```

- **Belonging**: Check if a substring exists within a string using the `in` operator.
```

---

```markdown
# String - Methods

Python provides a wide range of [string methods](https://docs.python.org/3/library/stdtypes.html#string-methods) for working with strings. Some of the main string methods in Python include:

| Method name  | Method description                                             | Example of use               |
|--------------|----------------------------------------------------------------|------------------------------|
| `len`        | Returns the length of the string                               | `len(my_string)`             |
| `capitalize` | Returns a copy of the string with the first letter in uppercase| `text = text.capitalize()`   |
| `lower`      | Returns a copy of the string in lowercase                      | `text = text.lower()`        |
| `upper`      | Returns a copy of the string in uppercase                      | `text = text.upper()`        |

### Method Descriptions

- **`len`**: This method is used to calculate and return the number of characters in a string. 
  - **Example**: For `my_string = "Hello"`, `len(my_string)` will return `5`.

- **`capitalize`**: Converts the first character of the string to uppercase and the rest to lowercase, returning the modified string.
  - **Example**: For `text = "hello world"`, `text.capitalize()` will yield `"Hello world"`.

- **`lower`**: Converts all characters in the string to lowercase, returning the modified string.
  - **Example**: For `text = "HELLO"`, `text.lower()` will give `"hello"`.

- **`upper`**: Converts all characters in the string to uppercase, returning the modified string.
  - **Example**: For `text = "hello"`, `text.upper()` will result in `"HELLO"`. 
```

---

```markdown
# String - Methods

Python provides a wide range of [string methods](https://docs.python.org/3/library/stdtypes.html#string-methods) for working with strings. Some of the main string methods in Python include:

| Method Name | Method Description | Example of Use |
|-------------|--------------------|----------------|
| **split**   | Splits the string into a list of substrings based on the specified separator. | `words = text.split()` |
| **find**    | Returns the index of the first occurrence of a specified substring within a given string. | `index = text.find("substring" [, init_position, end_position])`<br> *optional argument* |
| **count**   | Counts the number of occurrences of a specified substring within a given string. | `text.count("substring" [, init_position, end_position])`<br> *optional argument* |
| **replace** | Returns a copy of the string where all occurrences of a specified substring are replaced with another substring. | `text.replace("old_substring", "new_substring")` |
```

---

```markdown
## String - Exercises

### Exercise 4:

Create new Python scripts in VS Code (or your chosen IDE) to implement the following string operations. Create a program that:

1. **Concatenation**:
   - Takes two strings as input, concatenates them, and prints the result.
     ```python
     string1 = input("Enter first string: ")
     string2 = input("Enter second string: ")
     result = string1 + string2
     print("Concatenated string:", result)
     ```

2. **Repetition**:
   - Takes a string and an integer as input, repeats the string that many times, and prints the result.
     ```python
     string = input("Enter a string: ")
     times = int(input("Enter an integer: "))
     result = string * times
     print("Repeated string:", result)
     ```

3. **String Analysis**:
   - Takes a string as input and:
     - Prints its length.
     - Prints the first and last characters of the string.
     - Prints a new string with the first letter capitalized.
     - Prints the string in lowercase.
     - Prints the string in uppercase.
     ```python
     string = input("Enter a string: ")
     print("Length:", len(string))
     print("First and last character:", string[0], string[-1])
     print("Capitalized:", string.capitalize())
     print("Lowercase:", string.lower())
     print("Uppercase:", string.upper())
     ```

4. **Substring Search**:
   - Takes a string and a substring as input and:
     - Checks if the substring exists in the string.
     - Finds the first occurrence of the substring in the string and prints its index.
     ```python
     string = input("Enter a string: ")
     substring = input("Enter a substring: ")
     if substring in string:
         print("Substring exists in the string")
         print("Index:", string.find(substring))
     else:
         print("Substring not found")
     ```

5. **Character Count**:
   - Takes a string and a character as input, counts the number of occurrences of the character in the string and prints the count.
     ```python
     string = input("Enter a string: ")
     char = input("Enter a character: ")
     count = string.count(char)
     print(f"Occurrences of {char}:", count)
     ```

6. **String Replacement**:
   - Takes a string, a target substring, and a replacement substring as input. Replace all occurrences of the target substring with the replacement substring and prints the updated string.
     ```python
     string = input("Enter a string: ")
     target = input("Enter the target substring: ")
     replacement = input("Enter the replacement substring: ")
     updated_string = string.replace(target, replacement)
     print("Updated string:", updated_string)
     ```
```

---

```markdown
## Assignment 5

### Core Concepts and Explanations

- **Preparation and Readiness**: Understand the necessary steps and preconditions to be ready for tackling Assignment 5.

### Key Arguments or Reasoning

- **Do Good. Do Better.**: Emphasizes the importance of continually striving for improvement and excellence.

### Definitions and Formulas

- **Assignment Context**: The focus should be on understanding what is required for the assignment and preparing accordingly.

### Examples

- Consider how previous assignments have been structured or what feedback might have been provided to guide improvements.

### Detailed Descriptions

- Reflect on feedback and lessons learned from previous assignments to enhance your approach.

### Tips for Success

- Stay organized and manage your time efficiently.
- Review notes and relevant materials ahead of the due date to ensure comprehensive understanding and readiness.

---
```

---

```markdown
# Study Notes

## Key Concepts

### Core Concepts and Explanations

- **Question Prompt:** 
  - The slide indicates an opportunity for questions, suggesting this is a part of a broader presentation or lecture.
  - Important because it encourages engagement and clarification of discussed topics.

## Examples, Formulas, and Detailed Descriptions

- **Not Specific to This Slide:**
  - As the slide is primarily a prompt for questions, specific examples, formulas, or detailed descriptions are not provided.
  - However, in context, consider reviewing notes for examples, case studies, or illustrative content discussed earlier that might need clarification.

## Key Arguments or Reasoning

- **Encouraging Inquiry:**
  - The placement of a question slide suggests a logical pause for understanding and ensures all attendees can clear doubts before proceeding.
  - It echoes the theme of doing "good" and "better," implying improvement through interaction and understanding.

---

> **Note:** This slide serves as an organizational tool to promote engagement and understanding. Use this opportunity to clarify any complex concepts or revisit earlier discussed topics that require further explanation.
```
