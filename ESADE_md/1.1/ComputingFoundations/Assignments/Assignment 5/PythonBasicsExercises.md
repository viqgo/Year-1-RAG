# PythonBasicsExercises

```markdown
# Python Basics Exercises

## Computing Foundations

---

### Core Concepts

1. **Variables and Data Types**
   - Variables are containers for storing data values.
   - Basic data types include:
     - **Integers**: Whole numbers, e.g., `5`, `-23`.
     - **Floats**: Decimal numbers, e.g., `3.14`, `-0.001`.
     - **Strings**: Text, enclosed in quotes, e.g., `"Hello, World!"`.
     - **Booleans**: True or False values.

2. **Operators**
   - Used to perform operations on variables and values.
   - **Arithmetic Operators**: `+`, `-`, `*`, `/`, `%`.
     - Example: `a + b` adds `a` and `b`.
   - **Comparison Operators**: `==`, `!=`, `>`, `<`, `>=`, `<=`.
     - Example: `a > b` checks if `a` is greater than `b`.
   - **Logical Operators**: `and`, `or`, `not`.
     - Example: `a > b and b < c` is True if both conditions are true.

3. **Control Structures**
   - Direct the flow of the program.
   - **Conditional Statements**: `if`, `elif`, `else`.
     - Example:
       ```python
       if a > b:
           print("a is greater")
       elif a == b:
           print("a is equal to b")
       else:
           print("a is smaller")
       ```

4. **Loops**
   - Repeat a block of code.
   - **For Loop**: Iterates over a sequence.
     - Example:
       ```python
       for i in range(5):
           print(i)
       ```
   - **While Loop**: Repeats as long as a condition is true.
     - Example:
       ```python
       while a < 10:
           a += 1
           print(a)
       ```

5. **Functions**
   - Reusable blocks of code that perform a specific task.
   - Defined using `def` keyword.
   - Example:
     ```python
     def greet(name):
         return "Hello, " + name
     print(greet("Alice"))  # Output: Hello, Alice
     ```

6. **Data Structures**
   - Organize data for efficient access and modification.
   - **Lists**: Ordered collection of elements, e.g., `[1, 2, 3]`.
   - **Tuples**: Immutable lists, e.g., `(1, 2, 3)`.
   - **Dictionaries**: Key-value pairs, e.g., `{"name": "Alice", "age": 25}`.

### Examples and Applications

- **Example of String Manipulation**:
  - Concatenation: 
    ```python
    str1 = "Hello"
    str2 = "World"
    result = str1 + " " + str2  # Output: Hello World
    ```

- **List Operations**:
  - Append and Access:
    ```python
    my_list = [1, 2, 3]
    my_list.append(4)  # List becomes [1, 2, 3, 4]
    print(my_list[0])  # Output: 1
    ```

### Key Arguments and Reasoning

- Modularization through functions enhances code reuse and readability.
- Understanding data types is fundamental for avoiding type errors.
- Control structures and loops are crucial for dynamic program flow.
```

---

```markdown
# Python Basics

## Exercise 1:
Evaluate the following expressions, considering operator precedence and associativity.

a. `7/2 + 23%8`  
b. `336/2 - 81/2`  
c. `522/6/(4 - 8)`  
d. `16 == 16 or 7 != 4 and 4 < 1`  
e. `(4*5 < 33 or 30 > 50 - 20) and 3 + 8 < 33`  

Verify your answer by coding each of the expressions into a python program.

## Exercise 2:
Create a Python program that displays the message "Hello, World!" on the screen.

## Exercise 3:
Create a program that asks the user for their name and displays "Hello" followed by the user's input name.

**Note:** You can use f-strings to include variables in your output messages.  
Example: `print(f"Hello {name}")`  
This tip applies to all future exercises where you display variables.

## Exercise 4:
Create a Python program that asks the user to input their name and year of birth via the keyboard. Then, the program should welcome the user and display the age the user will be on December 31, 2031.

### Example of execution (user-entered data in bold):

```
Enter your name: **Ana**
Enter your year of birth: **2004**
Hello Ana, on December 31, 2031, you will be 27 years old.
```
```

---

```markdown
# Study Notes

## Exercise 5
**Concept**: Swap two integers.

- **Objective**: Write a program that inputs two integers, swaps them, and displays the swapped values.

**Example Execution**:
```plaintext
Enter the value of x: 5
Enter the value of y: 22
x=22
y=5
```

## Exercise 6
**Concept**: Arithmetic mean calculation.

- **Objective**: Calculate the arithmetic mean of two numbers by asking the user for input.

## Exercise 7
**Concept**: Circle area and perimeter.

- **Objective**: Input the radius of a circle, then calculate and display the circle's area and perimeter.
- **PI**: Define PI in the program as 3.14.
- **Notes**: Use `round` or `format` functions for decimal places.

**Example Execution**:
```plaintext
Enter the radius of the circle: 2.3
The area of the circle is 16.62, and the perimeter is 14.45
```

## Exercise 8
**Concept**: Percentage calculation.

- **Objective**: Input two positive integers and display the percentage the second represents of the first.
- **Example**: If the inputs are 5 and 2, display "2 is 40% of 5."

## Exercise 9
**Concept**: Temperature conversion.

- **Objective**: Convert temperature from Celsius to Fahrenheit.
- **Formula**: \( F = C \times \frac{9}{5} + 32 \)

```plaintext
Example:
Enter temperature in Celsius: 25
Temperature in Fahrenheit: 77
```
```

---

```markdown
# Exercise 10

Create a program that converts seconds to hours, minutes, and seconds. The program will ask the user to input the number of seconds, convert it to hours, minutes, and seconds, and display the result on the screen.

### Example of Execution (user-entered data in bold):

```plaintext
Enter the number of seconds: **3668**
1h 1m 8s
```

```plaintext
Enter the number of seconds: **66**
0h 1m 6s
```

## Explanation

### Core Concepts:

- **Time Conversion**: Understanding how to convert a total number of seconds into hours, minutes, and seconds.
- The conversion is based on the following relationships:
  - 1 hour = 3600 seconds
  - 1 minute = 60 seconds

### Formulas and Their Meaning:

1. **Calculate Hours**:
   - \( \text{hours} = \left\lfloor \frac{\text{seconds}}{3600} \right\rfloor \)
   - This determines how many complete hours are contained in the given seconds.

2. **Calculate Remaining Minutes**:
   - \( \text{minutes} = \left\lfloor \frac{\text{seconds} \mod 3600}{60} \right\rfloor \)
   - This determines how many full minutes remain after subtracting the hours.

3. **Calculate Remaining Seconds**:
   - \( \text{seconds} = \text{seconds} \mod 60 \)
   - This gives the remaining seconds after full hours and minutes are accounted for.

### Detailed Steps for Implementation:

1. **Input** the number of seconds from the user.
2. **Process**:
   - Use division and modulus operations to break down the seconds into hours, minutes, and seconds.
3. **Output**:
   - Display the formatted result showing hours, minutes, and seconds.

### Key Arguments or Reasoning:

- The logic relies heavily on using mathematical operations (division and modulus) to extract meaningful time segments from a total.
- Ensures that time representation is clear and understandable to the user.
- Enhances skills in basic arithmetic operations and logical thinking in programming.

### Examples Explained:

- **Example 1**: 3668 seconds
  - Hours: \( \left\lfloor \frac{3668}{3600} \right\rfloor = 1 \)
  - Remaining minutes: \( \left\lfloor \frac{3668 \mod 3600}{60} \right\rfloor = 1 \)
  - Remaining seconds: \( 3668 \mod 60 = 8 \)
  - Result: `1h 1m 8s`

- **Example 2**: 66 seconds
  - Hours: \( \left\lfloor \frac{66}{3600} \right\rfloor = 0 \)
  - Remaining minutes: \( \left\lfloor \frac{66 \mod 3600}{60} \right\rfloor = 1 \)
  - Remaining seconds: \( 66 \mod 60 = 6 \)
  - Result: `0h 1m 6s`
```

---

```markdown
# Strings Exercises

## Exercise 11:
Create a program that determines the number of characters in a phrase without counting spaces. The program will:
- Prompt the user to input a phrase via the keyboard.
- Remove the spaces from the input.
- Count the number of characters.
- Display the result on the screen.

## Exercise 12:
Create a program that rewrites the text "MY FIRST PYTHON SENTENCE" in sentence format:
- The first letter will be capitalized.
- The rest of the text will be in lowercase.
- Result should be: "My first python sentence"

## Exercise 13:
Create a program that:
- Prompts the user to enter a sentence through the keyboard.
- Removes all spaces from the entered sentence.
- Stores the result in a new string and displays it.

Example of execution (user-entered data in bold):
```
Enter a text: **Removing spaces    in the text**
Text without spaces: Removingspacesinthetext
```

## Exercise 14:
Create a program that determines the number of occurrences of a word in a sentence:
- Prompt the user to enter the sentence and the word to search for.
- Count the number of appearances of the word.
- Display the result on the screen.
- If the word does not appear at all, show the corresponding message.
```
```
