# BasicAlgorithmicsExercises

```markdown
# Basic Algorithmics Exercises

## Computing Foundations

### Core Concepts

- **Algorithm Definition**: An algorithm is a step-by-step procedure or formula for solving a problem.

- **Basic Characteristics**:
  - **Finiteness**: Must terminate after a finite number of steps.
  - **Definiteness**: Must be clear and unambiguous.
  - **Input**: Zero or more quantities are externally supplied.
  - **Output**: At least one quantity is produced.
  - **Effectiveness**: All operations must be basic and feasible.

### Examples

1. **Sorting Algorithm Example**:
   - **Bubble Sort**: Repeatedly swap adjacent elements that are out of order.
   - **Efficiency**: 
     - Time Complexity: O(n²) for average and worst-case scenarios.
     - Space Complexity: O(1) as it sorts in place.

2. **Searching Algorithm Example**:
   - **Binary Search**: Efficiently finds the position of a target value within a sorted array.
   - **Efficiency**:
     - Time Complexity: O(log n).

### Key Formulas

- **Time Complexity**:
  - Describes the computational complexity that describes the amount of time it takes to run an algorithm as a function of the length of the input.
  - Common Complexities: O(1), O(n), O(log n), O(n log n), O(n²).

- **Space Complexity**:
  - Refers to the amount of memory space required by an algorithm to run as a function of the length of the input.

### Key Arguments

- **Importance of Complexity Analysis**:
  - Critical for understanding the efficiency and scalability of algorithms.
  - Helps in choosing the right algorithm for a given context based on resource constraints.

### Detailed Descriptions

- **Algorithm Efficiency**:
  - **Why Care?**: Determines how an algorithm performs as the input size grows.
  - Real-world importance in applications requiring quick responses or operations on large datasets.

#### Graphs and Diagrams

- Common visual representations might include:
  - **Flowcharts**: To visualize the step-by-step execution of an algorithm.
  - **Complexity Graphs**: Compare different algorithms' performance over varied input sizes.

### Conclusion

- Understanding these fundamentals is essential for efficiently solving computational problems and designing scalable systems.
```

---

```markdown
# Basic Algorithmics

## Conditional Statements Exercises

### Exercise 1:
Create a program that asks the user to enter a year and determines if it is a leap year. A year is a leap year if it is divisible by 4, unless it is divisible by 100. However, if a year is divisible by 100 and also divisible by 400, it is still a leap year. This excludes the centennial years (the last year of each century, ending in 00) whose century is not a multiple of 4. For example, the years 2012 and 1600 are leap years, and the years 2015 and 1800 are not.

**Instructions**: Implement the program using a single if-else statement.

**Example of execution (user-entered data in bold)**:

```
Enter a year: **1800**
The year is not a leap year

Enter a year: **1600**
The year is a leap year

Enter a year: **2024**
The year is a leap year
```

### Exercise 2:
Create a program that asks the user to enter three integer values through the keyboard and displays the maximum value on the screen. Use conditional statements.
```

---

```markdown
### Exercise 3

Create a program that asks the user to enter two integer numbers through the keyboard and determines if the larger of the two is a multiple of the smaller one. If the larger number is a multiple, the program should display:

- The result of their division.
- Their product.

**Example of execution (user-entered data in bold):**

```
Enter the first number: **3**
Enter the second number: **12**
12 is a multiple of 3
12/3=4
12*3=36
```

```
Enter the first number: **7**
Enter the second number: **5**
7 is not a multiple of 5
```

### Exercise 4

Create a program that performs operations of addition, subtraction, multiplication, and division. The program should display the following menu:

#### Calculator Program

- **a.** Perform addition
- **b.** Perform subtraction
- **c.** Perform multiplication
- **d.** Perform division

**Enter your choice:**

Once an option (a, b, c, or d) is chosen, the program will:

1. Ask the user to input two integers through the keyboard.
2. Display the corresponding result for the selected operation.

If the chosen option is not valid, the program should display a message indicating this on the screen.
```

---

```markdown
## Example of Execution

### Calculator Program
- **Options:**
  - a. Perform addition
  - b. Perform subtraction
  - c. Perform multiplication
  - d. Perform division

**Execution:**

1. **User Input:**
   - Enter your choice: **a**
   - Enter the first operand (integer): **9**
   - Enter the second operand (integer): **2**

2. **Output:**
   - The result is 11

### Incorrect Choice
- **User Input:**
  - Enter your choice: **2**

- **Output:**
  - The choice is incorrect

---

## Exercise 5

### Task
Create a program that asks the user to enter an hour (hour and minute) and displays the previous hour on the screen. Use the 24-hour format for the input time.

### Note
- Use `:02d` formatting to ensure numbers are displayed with two digits.
- **Example:** 
  - If the hour is 9, using `print(f"{hour:02d}")`, it will display as 09.

### Example of Execution

1. **User Input:**
   - Enter an hour: **14**
   - Enter a minute: **0**

2. **Output:**
   - The previous hour to 14:00 is 13:00

3. **User Input:**
   - Enter an hour: **0**
   - Enter a minute: **30**

4. **Output:**
   - The previous hour to 00:30 is 23:30
```

---

```markdown
# Iterative Statements Exercises

## Exercise 6:
Create a Python program that first asks the user to enter a natural number N (N>=0) through the keyboard. Subsequently, display on the screen the sequence of natural numbers ranging from 0 to N, inclusive.

### Example of Execution:

- **User Input**: 8  
  **Output**: Sequence of numbers: 0, 1, 2, 3, 4, 5, 6, 7, 8

- **User Input**: 0  
  **Output**: Sequence of numbers: 0

- **User Input**: 11  
  **Output**: Sequence of numbers: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

## Exercise 7:
Create a Python program that, given an integer, writes its divisors. The program will prompt the user to enter an integer and will display on the screen all its divisors.

### Example of Execution:

- **User Input**: 20  
  **Output**: The divisors of 20 are: 1 2 4 5 10 20

- **User Input**: 13  
  **Output**: The divisors of 13 are: 1 13
```

---

```markdown
### Exercise 8:
Create a Python program that asks the user to enter an integer, calculates the sum of its divisors, and displays it on the screen.

- **Concept**: Divisors of a number are integers that evenly divide the number.
- **Example**:  
  ```
  Enter an integer number: 30
  The sum of the divisors of 30 is 72
  ```

### Exercise 9:
Create a Python program that finds the first perfect number greater than 28 and displays it on the screen.

- **Definition**: A perfect number is a number that equals the sum of its divisors (excluding itself).
- **Example**: 28 is perfect since \(28 = 1 + 2 + 4 + 7 + 14\).

### Exercise 10:
Create a Python program that prompts the user to enter an integer, calculates its factorial, and displays it on the screen.

- **Formula**:  
  \[
  m! = m \times (m-1) \times (m-2) \times \ldots \times 2 \times 1
  \]
  - Conditions: \(0! = 1\), \(1! = 1\)

- **Example**:  
  ```
  Enter the value of m: 4
  4! = 24
  ```

  ```
  Enter the value of m: 14
  14! = 87178291200
  ```

### Exercise 11:
Create a Python program that displays on the screen the value of \(\sum_{i=1}^{10} i^3\).

- **Formula**:  
  \( \sum_{i=1}^{n} i^3 \) represents the sum of cubes of integers from 1 to \(n\).

### Exercise 12:
Create a Python program that displays on the screen the value of \(\sum_{i=1}^{10} \frac{1}{i}\).

- **Formula**:  
  \( \sum_{i=1}^{n} \frac{1}{i} \) is known as the Harmonic Sum, representing the sum of the reciprocals of the first \(n\) integers.
```

---

```markdown
# Exercise 13: Calculation of Euler's Number (e)

Create a Python program that displays the value of e on the screen. The required precision for the calculation (value of n) is requested from the keyboard.

## Formula
\[ e = \sum_{i=0}^{n}\frac{1}{i!} \]

- **e** is Euler's number.
- **n** is the number of terms for the calculation of e.
- **i!** denotes factorial of i.

## Example of Execution
(User-entered data in bold):

```
Enter the value of n: **5**
e=2.7166666666666663
```

```
Enter the value of n: **10**
e=2.7182818011463845
```

---

# Exercise 14: Sum of Integers

Create a Python program that determines, displaying a message on the screen, the sum of 10 integers read from the keyboard.

## Example of Execution
(User-entered data in bold):

```
Enter the 10 integer numbers:
Num1: **3**
Num2: **4**
Num3: **5**
Num4: **6**
Num5: **3**
Num6: **8**
Num7: **7**
Num8: **6**
Num9: **5**
Num10: **7**
Sum: 54
```
```

---

```markdown
# Exercise 15

**Task:**  
Create a Python program that reads a natural number from the keyboard and calculates the sum of its digits.

**Example of execution (user-entered data in bold):**
```
Enter an integer number: **23**  
Sum of its digits: 5  
```

- **Concept:**  
  - Read an integer from the user.
  - Calculate the sum of its digits by iterating through each digit and summing them.

---

# Exercise 16

**Task:**  
Create a Python program that reads a sequence of natural numbers from the keyboard, terminated by -1, and calculates the sum of the digits for each natural number read.

**Example of execution (user-entered data in bold):**
```
Enter an integer number (enter -1 to exit): **2**  
Sum of its digits: 2

Enter an integer number (enter -1 to exit): **23**  
Sum of its digits: 5

Enter an integer number (enter -1 to exit): **1732**  
Sum of its digits: 13

Enter an integer number (enter -1 to exit): **54443**  
Sum of its digits: 20

Enter an integer number (enter -1 to exit): **-1**  
```

- **Concepts:**  
  - Loop to continuously accept user input until -1 is entered.
  - Calculate and display the sum of digits for each entered number.

---

# Exercise 17

**Task:**  
Create a Python program that calculates the sum of the first 20 integers that are multiples of both 5 and 7, then display the result on the screen.

- **Key Concepts:**  
  - Find numbers that are multiples of both 5 and 7 (i.e. multiples of 35).
  - Keep a count to identify the first 20 such numbers.
  - Sum these numbers and display the result.
```

---

```markdown
## Exercise 18:

Create a Python that prompts the user to enter an integer through the keyboard, determines whether it is a prime number or not, and displays the result on the screen.

### Prime Number Definition:
- A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.

### Example of execution (user-entered data in bold):
```
Enter a number (integer): **19**  
19 is prime

Enter a number (integer): **24**  
24 is not prime
```

### Key Steps in Determining Primality:
1. Check if the number is less than or equal to 1; if so, it is not prime.
2. Check divisibility by numbers greater than 1 and less than or equal to the square root of the number.
3. If divisible by any such number, it is not prime; otherwise, it is prime.

---

## Exercise 19:

Create a Python program that reads an integer n from the keyboard. The program should then read n integers and display the largest and smallest values among them on the screen.

### Example of execution (user-entered data in bold):
```
Enter the number of integers to read: **5**  
Enter a number: **3**  
Enter a number: **8**  
Enter a number: **5**  
Enter a number: **2**  
Enter a number: **4**  

Maximum = 8  
Minimum = 2
```

### Key Steps:
1. Read the integer `n` which indicates how many numbers to read.
2. Initialize variables to store the maximum and minimum values.
3. Iterate through the input numbers to find and update the maximum and minimum values.
4. Print the maximum and minimum values.

### Concepts Used:
- Looping through numbers to find extreme values.
- Using conditional statements to update maximum and minimum.
```

---

```markdown
# Exercise 20

## a. Python Program for Counting Words

Create a Python program that prompts the user to enter a sentence via the keyboard and counts the number of words in the sentence. Remember that the `strip` method removes leading and trailing whitespaces from the sentence. Consider that the words in the sentence will be separated only by spaces.

### Example of Execution (user-entered data in bold):

```
Enter a sentence: **Counting words**  
The sentence has 2 words.
```

```
Enter a sentence: **Counting      words**  
The sentence has 2 words.
```

```
Enter a sentence: **   Counting    words  **  
The sentence has 2 words.
```

## b. Extend the Program

Extend the program to prompt the user to enter a word and determine if that word is in the sentence.

### Example of Execution (user-entered data in bold):

```
Enter a sentence: **The house is green**  
Enter a word: **house**  
The sentence has 4 words and contains the word house.
```

```
Enter a sentence: **The house is    green**  
Enter a word: **blue**  
The sentence has 4 words and does not contain the word house.
```

```
Enter a sentence: **The    house is green**  
Enter a word: **use**  
The sentence has 4 words and contains the word use.
```
```

---

```markdown
# Exercises on Python Programming

## Exercise 21: Acronym Generator
Create a Python program that prompts the user to enter a text composed of different words, excluding articles. The program should display the acronym (a word formed by the initials in uppercase) on the screen. Assumptions are made that there are no articles, punctuation marks, etc., and the initial of each word can be taken directly.

### Example of Execution:
- User Input: `bachelor artificial intelligence business`
  - Output: Acronym: `BAIB`
  
- User Input: `real club deportiu espanyol`
  - Output: Acronym: `RCDE`

## Exercise 22: Palindrome Checker
Create a Python program that determines whether a word or phrase entered by the user is a palindrome. A palindrome reads the same backward as forward.

### Example of Execution:
- User Input: `radar`
  - Output: `Is a palindrome`
  
- User Input: `hello`
  - Output: `Is not a palindrome`
```

---

```markdown
# Exercise 23

Create a Python program that reads from the keyboard the value of a natural number and displays on the screen its digits reversed.

### Example of execution (user-entered data in bold):
```
Enter a natural number: **2374**
The number with the digits inverted is: 4732

Enter a natural number: **2300**
The number with the digits inverted is: 0032
```

# Exercise 24

Create a Python program that reverses a text string and displays it on the screen. The result of the reversed string can be stored in a different string variable than the one where the user-inputted string is saved.

### Example of execution (user-entered data in bold):
```
Enter a sequence of characters: **The green house**
The inverted sequence is: esuoh neerg ehT
```
```
