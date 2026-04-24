# FunctionsAndModulesExercises

```markdown
# Functions and Modules

## Exercises

### Computing Foundations

## Core Concepts

**Functions**:
- Functions are a foundational concept in programming. They allow you to encapsulate code into reusable blocks.
- A function typically consists of:
  - **Function Name**: A unique identifier.
  - **Parameters**: Input values for the function.
  - **Return Value**: The output of the function.
- Functions help in organizing code, reducing redundancy, and enhancing readability.

**Modules**:
- Modules are files containing Python codes: variables, functions, and classes.
- They help in organizing complex programs by splitting the code into separate files based on functionality.

## Definitions

**Function Definition**:
- Syntax:
  ```python
  def function_name(parameters):
      # code block
      return value
  ```

**Module Definition**:
- A module can be created by saving code into a `.py` file.
- You can import the module using `import module_name`.

## Examples

**Function Example**:
```python
def greet(name):
    return f"Hello, {name}"

print(greet("Alice"))
```

**Module Example**:
- If you have a file named `math_operations.py`:
  ```python
  def add(a, b):
      return a + b
  ```

- You can use it in another file:
  ```python
  import math_operations

  result = math_operations.add(2, 3)
  ```

## Key Arguments

- **Reusability**: Functions and modules enable code reuse. Once a function or module is written, it can be used anywhere without rewriting the entire code.
- **Organization**: They promote better code organization by decomposing functionality into smaller, manageable sections.
- **Abstraction**: Functions allow programmers to hide complex logic and promote focus on higher-level operations.

## Detailed Descriptions

- Functions can have **default parameters**, which are used if no argument is given.
- Modules can include functions, classes, and variables. Using `from module_name import function_name` lets you import specific functions.

```markdown
### Formulas

- **Function Call**:
  Invoking a function executes the code block within it.
  
- **Return Statement**:
  Use the `return` statement to send back a result from a function.

### Diagrams

- Diagrams not included in text conversions. Refer to materials or diagrams in your textbook for visual explanations of function calls and module imports.
```
```

---

```markdown
# Functions and Modules Exercises

## Functions Exercises

### Exercise 1:

**Task**: Create a program that prompts the user to enter a sequence of natural numbers ending with -1, identifies the prime numbers, and displays the sum of all prime numbers in the sequence.

- **Function to Implement**: `is_prime`
  - **Purpose**: Takes a number as a parameter and returns `True` if it is prime and `False` if it is not.

- **Example of Execution**:
  - Input sequence: `7, 8, 11, 4, 6, -1`
  - Output: The sum of the prime numbers is 18

### Exercise 2:

**Task**: Create a program that calculates the arithmetic mean of two numbers.

- **Function to Implement**: `mean`
  - **Purpose**: Takes two numbers as parameters and returns their arithmetic mean.
```

---

```markdown
## Exercise 3:
Create a program that adds up the digits that are even of an integer entered by the user via the keyboard. Implement the function `is_even`, which will determine if the digit it receives as a parameter is even or not. This function will return the boolean `True` if the digit is even and `False` otherwise.

### Example of execution (user-entered data in bold):

```
Enter a number: 543  
The sum of the even digits of 543 is 4  

Enter a number: 2087  
The sum of the even digits of 2087 is 10  
```

## Exercise 4:
Create a program that determines the number of vowels in a word. To achieve this, implement the function `is_vowel`, which determines whether the character passed as a parameter is a vowel or not. This function takes a character as a parameter and returns a boolean.

### Example of execution (user-entered data in bold):

```
Enter a word: bachelor  
The word bachelor contains 3 vowels.
```

## Exercise 5:
Create a program that converts a temperature measure from Celsius to Fahrenheit. Implement the function `converter_degrees`, which will take the temperature in Celsius as a parameter and return the equivalent temperature in Fahrenheit.

### Formula:

\[ °F = (°C \times \frac{9}{5}) + 32 \]

### Example of execution (user-entered data in bold):

```
Enter a temperature (in Celsius degrees): 25  
The equivalent temperature in Fahrenheit is 77.0  
```
```

---

```markdown
## Exercise 6

Create a program that calculates the number of palindrome words in a sentence. To achieve this, implement the function `is_palindrome`, which will take a word as a parameter, determine if it is a palindrome, and return the corresponding boolean value.

- **Note**: Single-letter words are considered palindromes.

**Example of execution (user-entered data in bold):**

```
Enter a sentence: **Driving his civic he noticed a radar ahead**
There are 3 palindromes in the sentence
```

## Exercise 7

Create a program that converts an integer to a string, inserting thousands separators. To achieve this, implement the function `conv_thousands`, which will take a number as a parameter and return the corresponding string.

**Example of execution (user-entered data in bold):**

```
Enter a number: **12234555841**
Number with thousands separators: 12.234.555.841
```

## Exercise 8

Create a program that calculates and returns the greatest common divisor of two numbers. To achieve this, implement the function `gcd`, which will take two numbers as parameters and return their greatest common divisor.
```

---

```markdown
# Exercise 9: Character Encryption Program

## Objective
Create a program that encrypts a phrase entered by the user via the keyboard and displays the encrypted phrase on the screen. 

## Task
Implement the function `encrypt_character`, which takes a character as a parameter. This function will add 2 to the ASCII code of the character and return the resulting character.

## Note
Python provides two functions for working with ASCII codes:

- **ord()**: Returns the ASCII code of a given character.
  - Example: `ord('a')` returns `97`.
  
- **chr()**: Converts an ASCII code to a character.
  - Example: `chr(97)` returns `'a'`.

## Example of Execution
The user enters a sentence that will be encrypted by shifting each character's ASCII code by 2.

1. **Input**: Enter a sentence: `Hello`
   - **Output**: Encrypted sentence: `Jgnnq`

2. **Input**: Enter a sentence: `Today is Monday`
   - **Output**: Encrypted sentence: `Vqfc{"ku"Oqpfc{`

## Explanation
- The program reads a sentence from the user.
- Each character of the sentence is taken and its ASCII code is increased by 2.
- The modified ASCII code is converted back to a character.
- The result is the encrypted sentence with shifted characters.
```

---

```markdown
## Exercise 10

Create a program that implements a calculator for basic mathematical operations: addition, subtraction, multiplication, and division. To achieve this:

1. **Implement the function `menu`:**
   - The function will not take parameters.
   - It will display the different operations that the calculator performs on the screen.
   - The user will be prompted to select an option.
   - The selected option will be printed and an integer will be returned, representing the user's selection.
   - The function includes error control: if an invalid option is entered, the message "Incorrect option" will be displayed. The user will be asked to make a new selection.

### Example of Execution

**User-entered data in bold:**

```
Calculator:
***********

Menu
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Enter an option from 1 to 5: **0**
Incorrect option

Menu
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Enter an option from 1 to 5: **a**
Incorrect option

Menu
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Enter an option from 1 to 5: **2**
Subtraction selected
```
```

---

```markdown
## Calculator Program

### Core Concepts

1. **Define Functions:**
   - Implement functions `add`, `subtract`, `mult`, and `div`.
   - Each function takes two numbers as parameters.
   - Each function returns the result of the operation.

2. **Program Execution:**
   - The program prompts users to select an operation from a menu.
   - Users input the operands for computation.
   - The program displays the result.

### Menu Options

1. **Addition**
2. **Subtraction**
3. **Multiplication**
4. **Division**
5. **Exit**

### Example of Execution

#### User-Entered Data in Bold

- **Calculator**:
  
  ```
  ************
  Menu
  1. Addition
  2. Subtraction
  3. Multiplication
  4. Division
  5. Exit
  
  Enter an option from 1 to 5: **1**
  Addition selected
  
  Enter the first operand: **13.4**
  
  Enter the second operand: **14.7**
  
  13.4 + 14.7 = 28.1
  
  Menu
  1. Addition
  2. Subtraction
  3. Multiplication
  4. Division
  5. Exit
  
  Enter an option (from 1 to 5): **5**
  Goodbye!
  ```
```

---

```markdown
# Modules Exercises

## Exercise 11:

Create a program that helps you guess, in fewer than 6 attempts, whether the number the computer has chosen matches the one you are entering via the keyboard for each attempt. You will need to think of a number between 1 and 20. The program will inform you if your estimate is too low or too high, giving you an idea of which number to enter in the next attempt. If you guess it, the program will tell you that you have succeeded and indicate the number of attempts made. In the event that you haven't guessed it, the program will notify you that you have lost and reveal the number.

To achieve this, the program will first generate a random integer between 1 and 20. To do so, import the random module and use the randint function as shown below:

```python
import random
my_random_num = random.randint(1, 20)
```

The `randint` function `random.randint(a, b)` returns a random integer in range [a, b], including both endpoints.

### Example of execution (user-entered data in bold):

```
Hello! What's your name? **Sandra**
Well, Sandra, I'm thinking of a number between 1 and 20.
You have up to 6 attempts to guess it.
Guess, enter a number: **2**
Your estimate is too low.
Guess, enter a number: **10**
Your estimate is too low.
Guess, enter a number: **13**
Your estimate is too low.
Guess, enter a number: **15**
Good job, Sandra! You've guessed my number in 4 attempts!
```
```

---

```markdown
### Number Guessing Game

**Gameplay:**

- You have up to 6 attempts to guess a number between 1 and 20.
- After each guess, the program tells you if your guess is too high or too low.
- Example playthrough:
  - User guesses: 2, 10, 13, 15, 18, 17
  - Responses indicate if the guess is too low or high.
  - If all attempts are used without guessing correctly, the correct number is revealed.

**Example Session:**

```
Hello! What’s your name? Sandra
Well, Sandra, I'm thinking of a number between 1 and 20.
You have up to 6 attempts to guess it.
Guess, enter a number: 2
Your estimate is too low.
Guess, enter a number: 10
Your estimate is too low.
Guess, enter a number: 13
Your estimate is too low.
Guess, enter a number: 15
Your estimate is too low.
Guess, enter a number: 18
Your estimate is too high.
Guess, enter a number: 17
Well, you lose. The number I was thinking of was 16.
```

### Exercise 12: Plotting Sine and Cosine Functions

**Objective:**

Create a program to graphically display sine and cosine functions using Python.

**Tools Used:**

- **Matplotlib**: Particularly the *pyplot* library for creating figures.
- **NumPy**: Used for scientific computing, like generating lists of integers and evaluating functions.

**Code Example: Plotting the Sine Function**

```python
# Import necessary modules
import numpy
from matplotlib import pyplot

# Create an array x from zero to ten with one hundred points
x = numpy.linspace(0, 10, 100)

# Calculate the sine of x (for the different values in the array)
y = numpy.sin(x)

# Create a figure
pyplot.figure()

# Plot the function
pyplot.plot(x, y)

# Display on screen
pyplot.show()
```

- **Explanation**:
  - `numpy.linspace(0, 10, 100)`: Generates 100 evenly spaced values from 0 to 10.
  - `numpy.sin(x)`: Computes the sine of each value in the array `x`.
  - `pyplot.plot(x, y)`: Creates the plot of the sine function.
  - `pyplot.show()`: Displays the plot on the screen.
```

---

```markdown
## Cosine Function Plot

**Objective:**
Modify the previous code to plot the cosine function for \(x\) between 0 and 20. Investigate how to set the title of the graph and the axis labels.

### Example of Execution:

![Cosine Plot](image-link-placeholder)

- **Graph Title:** Cosinus function in the range [0, 20]
- **X-axis Label:** \(x\)
- **Y-axis Label:** \(\cos(x)\)

### Steps:

1. **Plotting Cosine Function:**
   - Use libraries like Matplotlib to plot the graph.
   - Modify axis labels and title for clarity.

2. **Code Overview:**
   - Calculate \(\cos(x)\) for a range of values from 0 to 20.
   - Use appropriate functions to set graph title and axis labels.

---

## Exercise 13

**Task:**
Create two programs:

1. **First Program:**
   - Contains functions defined in Exercise 10.

2. **Second Program:**
   - Imports the first program to use it as a custom module.
   - Reproduce logic of Exercise 10 using the imported module's functions.

**Objective:**
Utilize the functions of the custom module for new tasks.

---

## References

1. **Matplotlib:** [https://matplotlib.org/](https://matplotlib.org/)
2. **Numpy:** [https://www.numpy.org/](https://www.numpy.org/)
```
