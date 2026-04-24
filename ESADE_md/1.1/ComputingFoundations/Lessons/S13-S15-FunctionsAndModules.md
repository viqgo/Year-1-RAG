# S13-S15-FunctionsAndModules

```markdown
# Functions and Modules

## Core Concepts and Definitions

### Functions
- **Definition**: A block of organized, reusable code that is used to perform a single, related task.
- **Purpose**: Functions help in breaking our program into smaller and modular chunks. As our program grows larger and larger functions make it more organized and manageable.
- **Syntax**:
  ```python
  def function_name(parameters):
      # block of code
      return result
  ```
- **Example**:
  ```python
  def add(a, b):
      return a + b
  ```

### Modules
- **Definition**: A file containing Python definitions and statements. A module can define functions, classes, and variables. A module can also include runnable code.
- **Purpose**: Modules help in organizing related code into a single file. They provide a way to reuse code in other Python programs.
- **Importing Modules**: You can use the `import` statement to include the module in your program.
  ```python
  import module_name
  ```
- **Example**:
  ```python
  import math
  print(math.sqrt(16))  # Output: 4.0
  ```

## Detailed Explanation

### Using Functions
- **Benefits**:
  - Reusability: Write once, use multiple times.
  - Abstraction: Hide the complex logic and expose a simple interface.
  - Better Organization: Makes the code more organized and readable.

### Creating Modules
- **Steps**:
  1. Write your code in a `.py` file.
  2. Use import statement to bring the file into your program:
     ```python
     import my_module
     ```
  3. Access the functions or variables using the dot `.` notation:
     ```python
     my_module.my_function()
     ```

## Key Arguments and Reasoning

- Functions and modules are fundamental in programming because they help manage complexity by breaking down the program into simpler, reusable parts.
- They facilitate maintenance and debugging by allowing modifications to be made in one place without affecting the entire program.
- Modular code is easier to understand and test, as each module or function can be understood and tested in isolation.

## Examples and Use Cases

- **Mathematical computations**: Using built-in modules like `math` for mathematical operations rather than implementing them manually.
- **Code Reusability**: Defining helper functions for common tasks (e.g., data processing steps) and reusing them throughout the project.
- **Organization**: Splitting a large project into several modules — each handling a distinct part of the application — to improve maintainability and readability.

## Conclusion

Understanding and effectively using functions and modules are essential skills that improve programming productivity and software design quality. By organizing code into modular structures, developers can create more robust, scalable, and maintainable applications.
```

---

```markdown
# Functions

A **function** is a block of **organized, reusable** code that performs a specific task or set of tasks. Functions are a fundamental concept in programming, enabling code **modularity**, **reuse**, and **abstraction**.

- **Modularity**: Functions **break down complex programs into smaller** parts, simplifying code comprehension, maintenance, and debugging.

- **Reuse of code**: Once defined, as a **self-contained unit of code**, a function can be **used multiple times** in a program without repeating the code. This encourages code reusability and ensures consistency in the code.

- **Abstraction**: Functions provide a level of abstraction. They can be seen as abstract boxes **encapsulating the implementation details that can be hidden**, and users only need to know what the function does, not how it achieves the result.
```

---

```markdown
# Function definition

In Python, a function is a **sequence of instructions** that perform a **specific operation**.

## Syntax:
```python
def FUNCTION_NAME(LIST_OF_PARAMETERS):
    """
    docstring
    """
    BODY STATEMENTS
    return RETURN_VALUE
```

1. **The keyword `def`** in Python is used to define a function.

2. **The function name** is the identifier for the function. It follows the same naming rules as variables. It can serve as a form of documentation, making it clear what the function does. Choose meaningful names!

3. **Functions can accept parameters (0 or more).** They are optional and represent values that the function accepts as input. Parameters are enclosed in parentheses. If a function does not require parameters, we still use parentheses with nothing inside them.

4. **The docstring of a function** is an optional multi-line comment serving as a description of its purpose and usage (inputs/output).

5. **The body** is the indented block of code beneath the function definition. It contains the statements that make up the function.

6. **The return statement** is optional and is used to return the outputs from the function to the calling code. If a function doesn't have a return statement, it implicitly returns `None`.
```

---

```markdown
# Function Definition

In Python, a function is a **sequence of instructions** that perform a **specific operation**.

## Syntax

```python
def FUNCTION_NAME(LIST_OF_PARAMETERS):
    """
    docstring
    """
    BODY STATEMENTS
    return RETURN_VALUE
```

### Example

Define a function that determines if the integer it receives as a parameter is even. If the number is even, the function returns `True`; otherwise, it returns `False`.

#### Code Example

```python
def is_even(number):
    """
    Check if a number is even.
    """
    return number % 2 == 0
```

### Explanation

- **Function Declaration**:
  - `def FUNCTION_NAME(LIST_OF_PARAMETERS):`: Starts the function definition. `FUNCTION_NAME` is a placeholder for the name of your function, and `LIST_OF_PARAMETERS` represents any input parameters.

- **Docstring**:
  - `""" docstring """`: A multiline string at the beginning of the function to describe its purpose.

- **Body Statements**:
  - Code that defines the operations performed by the function.

- **Return Statement**:
  - `return RETURN_VALUE`: Exits the function and returns a result to the caller.
```

---

```markdown
# Function Examples

- **Function that prints a greeting to the name passed as a parameter.**

```python
def print_greeting(name):
    print(f"Hello {name}!")
```

- **Function that determines if a number is even, returns True if it is, False otherwise.**

```python
def is_even(num):
    return num % 2 == 0
```

- **Function that determines the square of a number.**

```python
def square(num):
    return num ** 2
```

- **Parameters**:
  - These functions take a single parameter:
    - `print_greeting(name)`: `name` is expected to be a string.
    - `is_even(num)`: `num` is an integer.
    - `square(num)`: `num` is an integer.

- **Return Value**:
  - `print_greeting`: Does not return a value; it prints a greeting.
  - `is_even`: Returns a boolean value (`True` or `False`).
  - `square`: Returns the square of the integer provided.
```

---

```markdown
## Function Calls

A **function call** refers to the act of invoking or executing a function that has been previously defined. The call includes the **function name** followed by parentheses containing the **parameters**. If the function has a return, we can **assign the return to a variable**.

**Syntax:**  
```plaintext
res = FUNCTION_NAME(LIST_OF_PARAMETERS)
```

From the point of view of the code calling the function, the function can be seen as an abstract box that given some inputs, it returns some output.

```
       inputs           +-----------+
       ------>          | Function  |          ------> output
                        +-----------+
```

To understand the purpose of the function, we can use the console/interpreter with the name of the function, followed by a question mark. This will return us the **docstring** of the function.

**Example:**  
```python
>>> print?
Docstring:
print(value, ..., sep=' ', end='\n', file=sys.stdout, flush=False)
```
```

---

```markdown
# Function Calls Examples

## Code Examples

### 1. Greeting Function
```python
def print_greeting(name):
    """
    Prints a personalized greeting.
    Input: name (str) to be printed
    """
    print(f"Hello {name}!")

name_in = input("Enter your name: ")
print_greeting(name_in)
```

- **Function Code (Lines 1-6):** Defines a function `print_greeting` that takes a string input `name` and prints a greeting message.
- **Main Program Code (Lines 8-9):** Prompts user for their name and calls `print_greeting` with the input.

### 2. Even Number Check
```python
def is_even(num):
    """
    Determines if a number is even.
    Input: num (int) the number to check
    Return: True if the number is even, False otherwise
    """
    return num % 2 == 0
```

- **Function Description:**
  - Purpose: Check if a number is even.
  - Takes an integer `num` as input.
  - Returns `True` if `num` is even, `False` otherwise.
  
- **Program Task:**
  - Create a program that asks the user to enter an integer and prints if the number is even or odd.

### 3. Square Calculation
```python
def square(num):
    """
    Computes the square of an input number
    Input: num (int/float) the number to operate with
    Return: (int/float) the square of the input number
    """
    return num ** 2
```

- **Function Description:**
  - Purpose: Calculate the square of a number.
  - Accepts an integer or float as input.
  - Returns the square of the number.

- **Program Task:**
  - Create a program that asks the user to enter first an integer, then a real number, and prints their square values.
```

---

```markdown
## Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.
```

---

```markdown
### Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function. 

This helps in avoiding unintended modifications to variables in other parts of the program.

#### Example Code:

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

**Explanation:**

- **Function Code**:
  - `def foo(a):` defines a function `foo` that takes parameter `a`.
  - `a = 0` sets local variable `a` to 0 within the function.
  - `b = 10` sets another local variable `b`. This `b` is local to the function.
  - `return a` returns the value of the local `a`, which is 0.

- **Main Program Code**:
  - `a = input("Enter a number: ")` prompts the user for input and assigns it to `a`.
  - `b = 2` assigns 2 to `b`.
  - `c = foo(b)` calls the function `foo` with `b` as argument. This doesn't affect the outer `b`.
  - `print(f"a = {a}")` prints the value entered by the user.
  - `print(f"b = {b}")` prints `2`, the value assigned to `b` in the main program.
  - `print(f"c = {c}")` prints `0`, the value returned by `foo`.

**Output of Code if User Enters 5:**

- `a = 5`
- `b = 2`
- `c = 0`
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Function Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

- **Function Scope**: The variables `a` and `b` inside `foo(a)` are local to the function. Changes to these variables do not affect variables outside the function.

- **Main Program Code**: The variables `a` and `b` outside the function `foo` are separate from the variables inside the function.

## Program Memory

A diagram labeled "program memory" is included, illustrating where variables might be stored in memory as the program runs. This highlights how variables within a function are separate from those outside of it.

### Key Points

- Variables inside a function are local and cannot be accessed directly outside the function.
- This concept is crucial for preventing unintended modifications to variables and ensures better modularity and readability of code.
```

---

```markdown
### Variables Scope

- **Functions and Scope**:
  - Functions define their **own scope**.
  - Variables created within a function are **local** to that function—meaning they can only be used within the function.

- **Purpose**:
  - This mechanism helps in avoiding unintended modifications to variables in other parts of the program.

#### Code Example:

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

- **Explanation**:
  - The function `foo(a)` demonstrates local variable handling. Variables `a` and `b` inside this function are local to it.
  - `a` is redefined and has a different value inside the function than it might have outside in the main program.

- **Program Structure**:
  - The main program prompts input for `a`, assigns the output of `foo(b)` to `c`, and then prints the values.

#### Memory View:

- **Program Memory**: Illustrated as a list of memory slots to indicate how variables might be stored in memory.
  - **Labels**: Used to signify the storage locations, showcasing that variables within functions are stored separately from the main program variables.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Example Code

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Key Concepts

- **Local Variables**: Variables defined inside a function are not accessible outside the function, thus maintaining their scope.

- **Function Scope**: Only the function has access to its variables, not the entire program.

## Diagram Explanation

The diagram shows a representation of how variables are stored:

- **Labels**: Labels refer to the variable names.
- **Program Memory**: Illustrates the actual value associated with each label, such as `5` being stored for `a`.

This visualization helps understand how variables are contained within their respective scopes and do not overlap unexpectedly.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Explanation

- **Function Scope**: Variables `a` and `b` within `foo()` are local to that function.
- **Local Variables**: Even if `a` is changed in `foo()`, it does not affect `a` outside the function.

## Program Memory (Diagram)

- **Labels & Values**:
  - `a` = 5
  - `b` = 2

- **Note**: Local variables within a function do not affect variables of the same name outside the function.

This concept prevents unintended side effects by restricting variable access.

```
program memory
┌──────┐
│  5   │ ← a
├──────┤
│  2   │ ← b
├──────┤
│      │
...
```
```

---

```markdown
# Variables Scope

Functions define their **own scope**. Variables created within a function are **local** to that function, meaning they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Example Code

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Explanation

- **Function `foo`:** Inside this function, `a` is set to 0 and `b` to 10. However, these changes are local to `foo` and do not affect variables outside the function.
- **Variable `a`:** Outside of `foo`, `a` is taken as an input from the user.
- **Variable `b`:** Set to 2 before being passed to `foo`.
- **Variable `c`:** Stores the return value of `foo(b)`.

## Memory Diagram

- **Program Memory State**
  - `Labels:` a, b, c
  - Values after execution:
    - `a = 5` (input value assumed)
    - `b = 2`
    - `c = ?` (depends on return value, `0` if executed)

**Note:** The variables `a` and `b` defined inside `foo` do not interfere with the global variables of the same name due to scope limitations.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Explanation

- **Function `foo(a)`**:
  - Local variable `a` is set to 0 within the function.
  - Local variable `b` is set to 10 within the function.
  - The function returns the value of `a`, which is 0.

- **Program Flow**:
  - `a` receives input from the user.
  - `b` is defined as 2 in the main program.
  - `c` is assigned the return value of `foo(b)`.

- **Output**:
  - `a` is the user input.
  - `b` remains 2 (no effect from `foo` because `b` inside `foo` is local).
  - `c` is 0, which results from the return value of the function `foo`.

## Memory Diagram Explanation

- **Program Memory**:
  - Variables `a`, `b`, `c` and their values or states are maintained here.
  - Example values: `a: 5`, `b: 2`.

- **Function Memory (`foo` Memory)**:
  - Individual scope for variables within `foo`.
  - Example local variable value: `a: 2` (independent from program `a`).

## Key Takeaways

- Variables defined inside a function do not affect those outside.
- Helps maintain code integrity and predictability.
- Understanding variable scope is crucial for debugging and developing efficient code.
```

---

```markdown
## Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

```python
def foo(a): 
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

### Program Memory vs. Function Memory

#### Program Memory

| Labels | Values |
|--------|--------|
| a      | 5      |
| b      | 2      |
| c      | ?      |
| ...    | ...    |

#### Function (`foo`) Memory

| Labels | Values |
|--------|--------|
| a      | 0      |
| ...    | ...    |
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Core Concepts

- **Local Scope**: Variables defined inside a function are local to that function and cannot be accessed outside of it.
- **Global Scope**: Variables defined outside any function are in the global scope and can be accessed from anywhere in the code.

## Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Explanation

- **Function `foo`**: 
  - Local variable `a` is set to 0.
  - Local variable `b` is set to 10.
  - Returns the value of `a`.
  
- **Outside `foo`**:
  - Variable `a` captures user input.
  - Variable `b` is set to 2.
  - `c` captures the return value of `foo(b)`, which results in `c` being 0.

## Memory Diagram

- **Program Memory**:
  - `a`: Stores the user input.
  - `b`: Stores the number 2.
  - `c`: Stores the return value of `foo(b)`.

- **Foo Memory**:
  - Local `a`: Initialized to 0.
  - Local `b`: Initialized to 10.

This structure prevents local variables from interfering with global variables, ensuring the stability and predictability of the code.
```

---

```markdown
## Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

### Explanation

- **Local Variables**: Variables defined inside a function are accessible only within that function.
- **Scope**: The scope of a variable is the region of a program where it is accessible.
  
### Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

- **Behavior**:
  - `a` and `b` inside `foo()` are different from `a` and `b` in the main program.
  - `c` captures the return value of `foo()`.

### Memory Diagram

- **Program Memory**:
  - `a`, `b`, and `c` are variables stored in the main program's memory space.
- **foo Memory**:
  - Local variables `a` and `b` inside `foo()` are stored in a separate memory space.

### Key Concepts

- **Local Scope**: Reduces risk of errors due to modifications of variables in unexpected places in the program.
- **Isolation**: Ensures that changes in a function do not affect other parts of the program directly.

```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Code Example

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

- **foo(a):** A function that initializes variables `a` and `b` within its local scope.
  - Inside `foo`, `a = 0` and `b = 10`.
  - The function returns the local `a`.

- **Main Program:**
  - `a` is assigned a value from user input.
  - `b` is set to 2.
  - `c` is assigned the return value of `foo(b)`.

## Memory Diagram

- **Program Memory:**
  - Contains the variables: `a`, `b`, `c` with their respective values after execution.

- **Function (foo) Memory:**
  - Represents the local variables `a` and `b` within the function.
  - These are marked to indicate they are not accessible outside `foo`.

## Key Concepts

- **Variable Scope:**
  - Variables inside a function are local and do not affect variables outside.
  - This isolation prevents unintended changes to global variables.

- **Local vs Global Variables:**
  - Local variables are confined to the function in which they are declared.
  - Global variables exist outside functions and can be accessed throughout the program.

Understanding and correctly applying variable scopes is crucial in managing data flow and reducing bugs related to variable management in programming.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function. This means they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Example Code
```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

## Explanation

- **Function `foo(a)`**:
  - Initializes local variables `a` and `b`.
  - Returns the value of `a`.

- **Variable Assignments Outside Function**:
  - `a` is assigned based on user input.
  - `b` is set to 2.
  - `c` receives the return value from `foo(b)`.

## Diagram

### Program Memory

| Memory Value | Label |
|--------------|-------|
| 5            | a     |
| 2            | b     |
| 0            | c     |

- The memory representation shows the values assigned to each label, illustrating how variable scope affects program execution.

### Key Point

- **Local Scope**: Variables like `a` and `b` inside `foo(a)` are not accessible outside the function. This emphasizes encapsulation and prevents accidental interference with variables in other parts of the program.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function. This means they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

## Example Code

```python
def foo(a):
    a = 0
    b = 10
    return a

a = input("Enter a number: ")
b = 2
c = foo(b)

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
```

### Code Breakdown

- **Function Definition (`foo`)**: 
  - Takes a parameter `a`.
  - Sets `a` to `0` and `b` to `10`.
  - Returns `a`.

- **Outside the Function**:
  - `a` is set by user input.
  - `b` is initialized to `2`.
  - `c` is assigned the result of `foo(b)`.

### Program Memory

- **Labels and Values**:
  - `a = 5`
  - `b = 2`
  - `c = 0`

### Key Points

- Variables `a` and `b` inside the function `foo` are **local** and their values do not affect the variables outside the function.
- After calling `foo(b)`, `c` receives the returned value from `foo`, which is `0` as per the function definition.
- **Purpose**: Illustrates how local scope prevents unintended external changes.
```

---

```markdown
# Variables Scope

Functions define their **own scope**, and variables created within a function are **local** to that function: they can only be used within the function.

This helps in avoiding unintended modifications to variables in other parts of the program.

The variables within a function have **local scope**, making them **visible only within the function**. Conversely, **variables from the main program lack visibility inside the function**, and the **main program cannot access variables defined within the functions**.

Unless a variable is defined as **global**.
```

---

```markdown
# Local vs Global Variables

In Python, variables can have either local or global scope, determining where they can be accessed and modified within a program. By default, variables are local.

To declare a global variable, use the keyword `global`:

**Syntax:**
```
global <variable>
<variable> = <value>
```

**Global Variables**
- Defined **outside any function**.
- Accessible throughout the entire program.
- Offer broader accessibility but introduce the risk of unintended modifications, as any part of the code can potentially alter their values.

**Local Variables**
- Defined **within a function** (or at the main program).
- Only accessible and applicable within that function.
- Created when the function is called and cease to exist when the function completes its execution.
- This encapsulation helps prevent unintended interactions with variables in other parts of the program.
```

---

```markdown
# Built-in Functions

Built-in functions in Python are functions that are **predefined** and **readily available** as part of the **Python programming language**.

- **Common Built-in Functions:**
  - `print()`, `input()`
  - `type()`
  - `int()`, `str()`, `float()`
  - ... and many more!

## Checking Descriptions

To understand how to use these functions, you can request their docstring through the Python terminal/REPL:

```python
>>> print?
```

### Example: `print` Function

- **Signature:** `print(*args, sep=' ', end='\n', file=None, flush=False)`
- **Docstring:** 
  - Prints values to a stream, or to `sys.stdout` by default.
  
  - **Parameters:**
    - `sep`: The string inserted between values, defaults to a space.
    - `end`: The string appended after the last value, defaults to a newline.
    - `file`: A file-like object (stream); defaults to the current `sys.stdout`.
    - `flush`: Whether to forcibly flush the stream.

- **Type:** `builtin_function_or_method`
```

---

```markdown
# Built-in Functions

Built-in functions in Python are functions that are **predefined** and **readily available** as part of the **Python programming language**.

- **Examples**:
  - `print()`, `input()`
  - `type()`
  - `int()`, `str()`, `float()`
  - ... and many more!

To check a function's description, you can request their docstring through the Python terminal/REPL with:

```
>>> print?
```

### Example Code

```python
for i in range(5):
    print(i, end="")
```

### Output of the Program

The program will print the numbers from 0 to 4 on the same line without spaces: `01234`

### Additional Information

- **Function: `print()`**
  - **Signature**: `print(*args, sep=' ', end='\n', file=None, flush=False)`
  - **Docstring**: Prints the values to a stream, or to `sys.stdout` by default.
  - **Parameters**:
    - `sep`: String inserted between values, default is a space.
    - `end`: String appended after the last value, default is a newline.
    - `file`: A file-like object (stream); defaults to the current `sys.stdout`.
    - `flush`: Whether to forcibly flush the stream.
```

---

```markdown
# Built-in Functions

Built-in functions in Python are functions that are **predefined** and **readily available** as part of the **Python programming language**.

- **Examples of Built-in Functions:**
  - `print()`
  - `input()`
  - `type()`
  - `int()`, `str()`, `float()`
  - ... and many more!

To check a function's description, you can request their docstring through the Python terminal/REPL using:

```python
>>> print?
```

## Detailed Description

**`print` Function:**

- **Signature:** `print(*args, sep=' ', end='\n', file=None, flush=False)`
- **Docstring:** Prints values to a stream or to `sys.stdout` by default.
  - **`sep`**: String inserted between values, default is a space.
  - **`end`**: String appended after the last value, default is a newline.
  - **`file`**: A file-like object (stream); defaults to the current `sys.stdout`.
  - **`flush`**: Whether to forcibly flush the stream.
- **Type:** Builtin function or method.

## Example

```python
hour = 10
minutes = 30
print(hour, minutes, sep=":")
```

### Output of the Program

When the example code is run, it will output:

```
10:30
```

This code snippet demonstrates how the `sep` parameter in `print()` works by inserting a ":" between `hour` and `minutes`.
```

---

```markdown
# Modules

## Core Concepts and Explanations

Modules in programming are a way to split a large program into separate, manageable, and organized parts. This concept helps in achieving modularity and reusability in code.

### Definitions

- **Module:** A self-contained unit of code that can include variables, functions, classes, and objects.
- **Modularity:** A design technique that separates the functionality of a program into independent, interchangeable components.

## Key Arguments or Reasoning

1. **Reusability:** Modules can be reused across different programs. This encourages code reuse and decreases redundancy.
   
2. **Maintainability:** Easier to manage for developers. Changes in a single module do not necessarily affect others.

3. **Namespaces:** Modules create separate namespaces, helping avoid name collisions. This is crucial when multiple libraries are used together.

4. **Encapsulation:** Functionality can be encapsulated within a module, hiding details and exposing only necessary parts.

## Examples

Here’s a simple example in Python:

```python
# math_module.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

In another file, use the module:

```python
# main.py
import math_module

result = math_module.add(5, 3)
print(result)  # Outputs: 8
```

### Formulas and Their Meaning

While modules themselves aren't mathematical, understanding them might involve function input and output mappings as touched upon in the examples (e.g., `add(a, b) = a + b`).

---
```

---

```markdown
## Module Definition

In Python, a module is a **file containing Python definitions and statements**. These files can be composed of functions, classes, and variables, among other elements, and serve as a way to **organize code into separate and reusable components**.

Modules are a fundamental concept in programming, enabling code **organization, encapsulation, and reuse**.

### Key Points

- **Prior Approach:**
  - One program (.py file) to solve each problem.
  - Each file contains a single program.
  - This approach works only for simple problems, for programs with few lines of code.

- **New Approach:**
  - Focus on abstraction and decomposition: **use and creation of functions and modules**.

### Future Application

- You will need to create modules for the course project.
```

---

```markdown
# Built-in Modules

Python **includes a rich set of built-in modules** that provide additional functionalities beyond the core features of the language.

These modules cover diverse areas such as mathematics, file I/O, networking, operating system interactions, and more.

## Some commonly used built-in modules include:

- **math**: Provides mathematical functions like square root, logarithms, trigonometric operations, etc.
- **random**: Offers functions for generating random numbers and performing random selections.
- **datetime**: Provides classes for working with dates and times.

Check for more:  
[Python Standard Library](https://docs.python.org/3/library/)
```

---

```markdown
# Using Modules

To use the contents of a module in another Python script, the `import` keyword is used. This makes the functions, classes, and variables defined in the module accessible in the importing script.

## Import the Whole Module

```python
import math

num = int(input("Enter an integer: "))
res = math.sqrt(num)
print(f"The square root of {num} is {res}")
```
- **Explanation**: 
  - The entire `math` module is imported.
  - Access its functions using the module name prefix (`math.sqrt`).

## Import a Function from the Module

```python
from math import sqrt

num = int(input("Enter an integer: "))
res = sqrt(num)
print(f"The square root of {num} is {res}")
```
- **Explanation**: 
  - Only the `sqrt` function is imported from `math`.
  - Can be used directly without the module name prefix.

## Import All Functions from the Module

```python
from math import *

num = int(input("Enter an integer: "))
res = sqrt(num)
print(f"The square root of {num} is {res}")
```
- **Explanation**: 
  - All functions from the `math` module are imported.
  - No need for prefix; use functions directly.
```

---

```markdown
## More Python modules

- **wxPython**: A GUI toolkit for Python.
- **NumPy**: Provides some advanced math functionalities to Python.
- **SciPy**: Library of algorithms and mathematical tools for Python.
- **matplotlib**: A numerical plotting library.
- **Pygame**: Library for developing 2D games.
- **Pyglet**: A 3D animation and game creation engine.
- **pyQT**: A GUI toolkit for Python.
```

---

```markdown
# Defining our own modules

**Custom modules** are separate Python files containing reusable code that can be imported and used in other Python scripts.

### To create a module:
1. **Create a Python file (.py)**
2. **Save the file**
3. **Import the module using its file name** (be careful with the path!) from another Python script.

### Example
- Create and use a module containing a function that prints "Hello world" through the terminal.

### Folder Generation
- Is there any new folder in the location of the module?

### Explanation
The `__pycache__` folder is a directory automatically generated by Python to store compiled bytecode files (.pyc) when a Python module is imported. This folder is created to improve the startup time of Python programs by avoiding the need to recompile the source code every time a module is imported.
```

---

```markdown
# Assignment 7 Readiness

**Core Concepts**

- **Preparation for Assignment 7**
  - Understanding the prerequisites needed to tackle the assignment.
  - Emphasis on being ready and equipped with necessary knowledge.

---

- **Philosophy**
  - **Do Good. Do Better.**
    - A guiding principle focusing on continuous improvement.
    - Encourages applying skills and ethics to produce quality work.

---

**Definitions and Explanations**

- **Readiness**:
  - The state of being fully prepared to take on a task with confidence.

---

**Key Arguments and Reasoning**

- The importance of being prepared before starting assignments.
- Harnessing previous learnings and experiences to excel in subsequent tasks.

---

**No Formulas, Charts, or Diagrams Provided**

This section does not contain any specific visual aids or numeric formulas, focusing instead on conceptual understanding and mindset.

---

Remember, this guide focuses on interpreting and understanding Assignment 7 in the context of preparation and ethical progression. Ensure you are familiar with all previously covered material to maximize performance and learning outcomes.
```

---

```
# Study Notes

## Questions?

---

### Core Concepts
- Understanding the subject matter clearly.
- Evaluating any points that require further clarification.
- Critical thinking in applying concepts to real-world scenarios.

### Definitions
- **Questioning**: The act of asking questions to gather information, clarify doubts, and deepen understanding.

### Key Arguments or Reasoning
- Asking questions can lead to a better comprehension of topics.
- It encourages engagement and active participation.
- Questions help identify areas where further study or explanation is needed.

### Examples
- Applying concepts covered to case studies or hypothetical situations.
- Analyzing scenarios where specific principles apply.

### Conclusion
- Use this framework to critically assess and engage with the material.
- Identify areas to explore more deeply through additional questioning or research.

---

“Do Good. Do Better.”

```
