# DataStructuresExercises

```markdown
# Data Structures: Exercises

## Computing Foundations

### Course Overview

This section provides exercises to help reinforce understanding of data structures, a fundamental concept in computer science. Data structures organize and store data efficiently, making it a critical topic for developing efficient algorithms and software design.

### Core Concepts

#### 1. Definitions and Basic Concepts

- **Data Structure**: A method of organizing and storing data in a computer so that it can be accessed and modified efficiently.

- **Abstract Data Type (ADT)**: A model for a certain data structure that specifies the type of data stored, the operations supported on them, and the types of parameters these operations can have.

#### 2. Types of Data Structures

- **Arrays**: A collection of elements, identified by index or key, stored in contiguous memory locations.

  - **Example**: `int[] arr = {1, 2, 3, 4, 5};` 
  
  Arrays allow constant-time access, but inserting or deleting an element (except from the end) requires shifting elements.

- **Linked Lists**: A sequential collection of elements, where each element points to the next, allowing dynamic memory usage. 

  - **Example**: A singly linked list where each node contains a data field and a pointer to the next node.

- **Stacks**: A collection of elements that follows the Last In First Out (LIFO) principle. Operations include `push` (add item), `pop` (remove item), and `peek` (retrieve top item).

- **Queues**: A collection of elements that follows the First In First Out (FIFO) principle. Operations include `enqueue` (add item), `dequeue` (remove item), and `front` (retrieve first item).

- **Trees**: A hierarchical data structure with a root element and sub-elements, represented as a set of linked nodes.

  - **Binary Tree**: A tree where each node has at most two children, `left` and `right`.
  - **Binary Search Tree (BST)**: A binary tree in which all nodes in the left subtree of a node have lesser values, and in the right subtree have greater values.

- **Graphs**: A collection of nodes and edges that connect pairs of nodes, used to represent networks.

  - **Directed Graph**: Edges have a direction, indicating what can be traversed.
  - **Undirected Graph**: Edges do not have a direction.

### Key Operations and Complexity

- **Searching**: Finding a specific element in a data structure (e.g., Linear Search, Binary Search).
- **Sorting**: Arranging elements in a particular order (e.g., Quick Sort, Merge Sort).
- **Insertion**: Adding an element at a particular position.
- **Deletion**: Removing an element.

### Performance Considerations

- **Time Complexity**: Measures how the running time or space requirements grow as the input size grows.
- **Space Complexity**: Measures the total amount of memory required by the program.

### Example Problems

- Implement basic operations on a linked list.
- Design a stack using arrays/linked lists and implement push and pop operations.
- Create a binary search tree and implement insertion, deletion, and search operations.

### Conclusion

Understanding different data structures, their use cases, and performance implications are crucial for efficient algorithm design and problem-solving in software development.
```

---

```markdown
# Data Structures

## Exercise 1:
Create a Python program that first asks the user to enter a natural number N (N>=0) through the keyboard. Subsequently, display on the screen the sequence of integer numbers ranging from 0 to N inclusive. To achieve this, create an empty list and add the desired elements, one by one. Print the list at the end of the program.

**Example of execution (user-entered data in bold):**

```
Enter a natural number: **8**
Sequence of numbers: [0, 1, 2, 3, 4, 5, 6, 7, 8]
```

```
Enter an integer number: **0**
Sequence of numbers: [0]
```

```
Enter a natural number: **11**
Sequence of numbers: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
```

## Exercise 2:
Print the previous list using semicolons `;` as element separators.

**Example of execution (user-entered data in bold):**

```
Enter a natural number: **8**
Sequence of numbers: 0;1;2;3;4;5;6;7;8
```
```

---

```markdown
# Exercise 3
Create a Python program that reverses a text string and displays it on the screen. To achieve this, use the method **reverse** from the **list** data structures.

**Example of execution (user-entered data in bold):**

```
Enter a sequence of characters: **The green house**
The inverted sequence is: esuoh neerg ehT
```

# Exercise 4
Create a Python program that asks the user to input 3 European capitals, ensures the first letter of each capital is in uppercase, and then orders the list in alphabetical order, using the method **sort** from the **list** data structures.

**Example of execution (user-entered data in bold):**

```
Enter an European capital: **budapest**
Enter an European capital: **madrid**
Enter an European capital: **berlin**
Ordered list: ['Berlin', 'Budapest', 'Madrid']
```

# Exercise 5
Create a Python program that prompts the user to input the number of rows and columns for a square matrix. Initialize the matrix with values set to 0, except for the elements on the diagonal, which should be set to 1. Print the matrix as shown in the example of execution.

**Example of execution (user-entered data in bold):**

```
Enter the number of rows/columns of the square matrix: **5**
Output matrix:
1 0 0 0 0
0 1 0 0 0
0 0 1 0 0
0 0 0 1 0
0 0 0 0 1
```
```

---

```markdown
## Exercise 6:

### Task:
Create a Python program that implements a temperature converter from degrees Celsius to Fahrenheit and Kelvin.

### Function:
- **degrees_converter**: Receives the temperature in degrees Celsius and returns it in degrees Fahrenheit and Kelvin.

### Formula:
- Fahrenheit: \( °F = (°C \times \frac{9}{5}) + 32 \)
- Kelvin: \( °K = °C + 273.15 \)

### Example of Execution:
```
Enter the Celsius degrees: 25
Equivalent to 77.0 Fahrenheit degrees and 298.15 Kelvin degrees.
```

## Exercise 7:

### Task:
Create a Python program that prompts the user to enter a list of integers separated by spaces. 

### Function:
- **get_unique_elements**: Takes a list as an argument and returns a new list containing only the unique elements.

### Example of Execution:
```
Enter a list of integers separated by spaces: 1 2 3 4 5 3 5
Input List: [1, 2, 3, 4, 5, 3, 5]
Unique Elements: [1, 2, 3, 4, 5]
```

## Exercise 8:

### Task:
Create a Python program that asks the user to input two lists of integers.

### Function:
- **find_common_elements**: Takes two lists as arguments and returns a new list containing the common elements.

### Example of Execution:
```
Enter the first list of integers separated by spaces: 12 13 14
Enter the second list of integers separated by spaces: 12 16 17
First List: [12, 13, 14]
Second List: [12, 16, 17]
Common Elements: [12]
```
```

---

```markdown
### Exercise 9:

**Objective:**  
Create a Python program that generates a list of unique numbers representing the lottery balls of a random lottery event. The set should include numbers from 1 to 100. The program will randomly select 3 different numbers from the list as the winning numbers of the lottery. Ensure that the selected numbers are unique. Display the 3 winning numbers.

**Steps:**  
- The program will generate 3 random integers between 1 and 100.
- Use the `random` module and the `randint` function.

**Example:**

```python
import random
my_random_num = random.randint(1, 100)
```

**Output Example:**

```
The winning numbers are {29, 90, 85}
```

---

### Exercise 10:

**Objective:**  
Create a Python program that performs operations on matrices. Define the following functions:

1. **Matrix Addition**:  
   - **Function Name:** `matrix_addition`
   - **Description:** Takes two matrices as input and returns their sum. Ensure that the input matrices have the same dimensions.

2. **Matrix Subtraction**:  
   - **Function Name:** `matrix_subtraction`
   - **Description:** Takes two matrices as input and returns their subtraction. Ensure that the input matrices have the same dimensions.

**Example Matrices for Testing:**

- Matrix A:
  ```
  [[ 4,  5,  6],
   [12,  1,  8],
   [23,  1,  2]]
  ```

- Matrix B:
  ```
  [[ 1,  2,  3],
   [10, 11, 12],
   [20, 21, 22]]
  ```

**Note:** Ensure that operations are performed correctly with respect to matrix dimensions.
```

---

```markdown
# Matrix Operations Study Notes

## Matrix Addition and Subtraction

When working with matrices, two fundamental operations are addition and subtraction. These operations are performed element-wise on matrices of the same dimensions.

### Matrix Addition

**Formula**:  
For two matrices \( A \) and \( B \) of the same dimensions:

\[
(A + B)_{ij} = A_{ij} + B_{ij}
\]

### Example

Given matrices:

- **Matrix A**:
  \[
  \begin{bmatrix}
  4 & 5 & 6 & 7 \\
  12 & 1 & 8 & 7 \\
  23 & 1 & 2 & 7 \\
  \end{bmatrix}
  \]

- **Matrix B**:
  \[
  \begin{bmatrix}
  1 & 2 & 3 \\
  10 & 11 & 12 \\
  20 & 21 & 22 \\
  \end{bmatrix}
  \]

**Adding A and B results in**:

\[
\begin{bmatrix}
5 & 7 & 9 \\
22 & 12 & 20 \\
43 & 22 & 24 \\
\end{bmatrix}
\]

### Matrix Subtraction

**Formula**:  
For two matrices \( A \) and \( B \) of the same dimensions:

\[
(A - B)_{ij} = A_{ij} - B_{ij}
\]

### Example

Using the same matrices A and B:

**Subtracting B from A results in**:

\[
\begin{bmatrix}
3 & 3 & 3 \\
2 & -10 & -4 \\
3 & -20 & -20 \\
\end{bmatrix}
\]

## Error Handling in Matrix Operations

When dealing with matrix operations, it is important to handle errors effectively, particularly around matrix dimensions. Operations such as addition and subtraction require matrices of the same size to ensure element-wise operations can be performed correctly.

---
*These notes summarize key concepts and examples for understanding basic matrix operations.*
```

---

```markdown
# Exercise 11: Encrypt a Phrase

## Objective
Create a program to encrypt a phrase by shifting each letter forward by 2 positions in the alphabet.

## Functionality
- Implement the function `encrypt_character`.
- The function takes a character as a parameter.
- Check if the character is a letter (A-Z or a-z).
- Shift the character by 2 letters forward in the alphabet.
- Use wrapping for letters (e.g., from 'z' to 'a').

## Notes
- Only letters (A-Z or a-z) should be shifted; other characters remain unchanged.
- Use the `%` operator to handle wrapping.
- Utilize Python's `ord` and `chr` functions:
  - `ord('a')` returns 97 (ASCII code).
  - `chr(97)` returns 'a' (character from ASCII code).

## Example of Execution

### User-entered data is in bold.

```plaintext
Enter a sentence: **z**
Encrypted sentence: b

Enter a sentence: **Z**
Encrypted sentence: B

Enter a sentence: **Today is Monday**
Encrypted sentence: Vqfca ku Oqpfcq
```

---

# Exercise 12: Fruit Shop Inventory

## Objective
Create an application to manage a fruit shop inventory.

## Features
- Allow addition, checking, and updating of fruit stock.
- Implement the inventory using a dictionary:
  - Key: name of the fruit.
  - Value: quantity in stock.
```

---

```markdown
# Dictionary Operations: Fruit Inventory and Phone Book Application

## Fruit Inventory

The dictionary is initialized as follows:

```python
fruit_inventory = {
    "apple": 10,
    "banana": 15,
    "cherry": 7,
    "date": 5,
    "kiwi": 8
}
```

### Tasks

1. **Function: `update_inventory(fruit_dict, fruit, quantity)`**

   - **a. Add quantity to existing fruit:**
     - If the fruit exists in the dictionary, add the specified quantity.
     - **Time Complexity:** O(1)
   
   - **b. Add new fruit entry:**
     - If the fruit is not in the dictionary, add a new entry for it.
     - **Time Complexity:** O(1)

2. **Function: `check_stock(fruit_dict, fruit)`**

   - **a. Return quantity for a given fruit:**
     - Retrieves the quantity in stock.
     - **Time Complexity:** O(1)
   
   - **b. Return 'Not in stock':**
     - If the fruit is not available in stock.
   
3. **Space Complexity**
   - The space complexity of the `fruit_inventory` dictionary is O(n), where n is the number of fruit entries.

## Exercise 13: Phone Book Application

Create an application for managing an interactive phone book, allowing the creation, elimination, and modification of contacts and their associated phone numbers.

The phone book dictionary is initialized as follows:

```python
my_phone_book = {
    "James Smith": 68784587,
    "Alice Miller": 68784584,
    "Taylor Johnson": 627313444
}
```

### Task

1. **Function: `menu`**

   - Implement a function that:
     - Displays possible actions for the application.
     - Prompts the user to select an option.
     - Prints the option selected and returns an integer corresponding to the user's choice.
     - Handles invalid input by displaying an 'Incorrect option' message and requesting a new selection.
```

---

```markdown
# Example of Execution

**Phone Book:**

**Menu:**

1. Show the list of contacts  
2. Get the phone from a contact  
3. Modify the phone from a contact  
4. Eliminate a contact  
5. Add a contact  
6. Exit  

**User Input:**

Enter an option from 1 to 6: **-1**  
- Incorrect option  

---

**Phone Book:**

**Menu:**

1. Show the list of contacts  
2. Get the phone from a contact  
3. Modify the phone from a contact  
4. Eliminate a contact  
5. Add a contact  
6. Exit  

**User Input:**

Enter an option from 1 to 6: **a**  
- Incorrect option  

---

**Phone Book:**

**Menu:**

1. Show the list of contacts  
2. Get the phone from a contact  
3. Modify the phone from a contact  
4. Eliminate a contact  
5. Add a contact  
6. Exit  

**User Input:**

Enter an option from 1 to 6: **2**  
```

---

```markdown
## Phone Book Program 

### Goal:
Develop a program that:

1. Prompts the user to enter necessary inputs for each selected action.
2. Executes the chosen menu option as shown in the example execution.
3. After completion of a selected option, prompts the user to select a new option.
4. Continues until the user chooses to exit.

### Note:
To **eliminate** a key-value pair from a dictionary in Python, use the dictionary method `pop()`. It receives the key of the element to be removed, modifying the dictionary in place.

### Menu Options:
1. Show the list of contacts.
2. Get the phone number of a contact.
3. Modify the phone number of a contact.
4. Eliminate a contact.
5. Add a new contact.
6. Exit the program.

### Example of Execution (User Input Bolded):

```
**********
Phone Book:
**********

Menu
1. Show the list of contacts
2. Get the phone from a contact
3. Modify the phone from a contact
4. Eliminate a contact
5. Add a contact
6. Exit

Enter an option from 1 to 6: **1**

Contacts list:
James Smith: 68784587
Alice Miller: 68784584
Taylor Johnson: 627313444

**********
Phone Book:
**********

Menu
1. Show the list of contacts
2. Get the phone from a contact
3. Modify the phone from a contact
4. Eliminate a contact
5. Add a contact
6. Exit

Enter an option from 1 to 6: **2**

Enter the name of the contact: **Alice Smith**
The contact is not in the phone book.
```
```

---

```markdown
# Phone Book System

## Menu Options
1. **Show the list of contacts**: Display all contacts in the phone book.
2. **Get the phone from a contact**: Retrieve a specific contact's phone number.
3. **Modify the phone from a contact**: Change the phone number of an existing contact.
4. **Eliminate a contact**: Remove a contact from the phone book.
5. **Add a contact**: Insert a new contact into the phone book.
6. **Exit**: Close the application.

### Process Flow Example

1. **Get the Phone from a Contact**:
   - **Action**: Choose option 2.
   - **Input**: Enter the name of the contact, e.g., "Alice Miller".
   - **Output**: Displays the phone number, e.g., "Alice Miller: 68784584".

2. **Modify the Phone from a Contact**:
   - **Action**: Choose option 3.
   - **Input**: Enter the name of the contact, e.g., "Alice Smith".
   - **Output**: If the contact does not exist, a message will be displayed: "The contact is not in the phone book."

### Key Concepts

- **Contact Management**:
  - Involves adding, modifying, eliminating, and viewing contact details.
  - Each contact is associated with a unique name and a phone number.

- **User Interaction**:
  - The system uses a menu-driven interface for user actions.
  - Options are selected by entering a number corresponding to the desired action.

### Error Handling

- Attempting to modify or retrieve details for a nonexistent contact will result in an error message indicating the contact is not in the phone book.

```

---

```markdown
# Phone Book Management Program

This study note covers the key functionality of a command-line phone book management program. The program allows you to manage contacts through various options. Here's a breakdown of the menu functions and their operations:

## Menu Options

1. **Show the List of Contacts**
   - Displays all contacts currently stored in the phone book.

2. **Get the Phone from a Contact**
   - Retrieve the phone number associated with a particular contact.

3. **Modify the Phone from a Contact**
   - Update the phone number of an existing contact.
   - **Example:**
     - Contact Name: Alice Miller
     - New Phone Number: 682585202
     - Successful update confirmation: "Contact updated correctly!"

4. **Eliminate a Contact**
   - Remove a contact from the phone book.
   - **Example:**
     - Attempt to eliminate "Alice Smith": "The contact is not in the phone book."
     - Successful elimination of "James Smith": "Contact eliminated correctly!"

5. **Add a Contact**
   - Add a new contact to the phone book.

6. **Exit**
   - Close the program.

### Interaction Flow

- When modifying a contact, the user enters the contact's name and a new phone number. A confirmation is displayed upon successful update.
- When eliminating a contact, the program confirms whether the contact is successfully removed or if it doesn't exist in the phone book.

### Observations

- Users must correctly input the contact name when attempting to modify or eliminate to ensure the action is completed as expected.
- The program provides feedback on every action performed, ensuring transparency and ease of use.
```

---

```markdown
# Phone Book Application

## Menu Options:

1. **Show the list of contacts**
2. **Get the phone from a contact**
3. **Modify the phone from a contact**
4. **Eliminate a contact**
5. **Add a contact**
6. **Exit**

### Example Interaction:

- **Add a Contact**  
  - **Option Selected**: 5
  - **Enter the name of the contact to add**: Zoe Clark
  - **Enter its new phone number**: 678978978
  - **Output**: Contact correctly added!

---

### Display Contacts:

- **Option Selected**: 1
- **Contacts List**:
  - Alice Miller: 682585202
  - Taylor Johnson: 627313444
  - Zoe Clark: 678978978
```

---

```markdown
# Exercise 14: Word Occurrence Counter in Python

## Task:
Create a Python program that counts the number of occurrences of a specified word within a given text. The user inputs the word to search for via the keyboard.

### Provided Text:
```
You are not at all like my rose he said as yet you are nothing no one has tamed 
you and you have tamed no one you are like my fox when I first knew him he was 
only a fox like a hundred thousand other foxes but I have made him my friend 
and now he is unique in all the world
```

### Instructions:
1. **Setup a Dictionary:**
   - The text is composed of words separated by spaces, with no punctuation.
   - Create a dictionary where:
     - **Key:** Each word in the text.
     - **Value:** The number of occurrences of that word.

2. **User Interaction:**
   - Display the text.
   - Prompt user to input a word to search for its occurrence count in the text.

3. **Display Results:**
   - If the word is in the dictionary, show the count.
   - If not, display an error message.

### Example Execution:
Input:
```
Enter a word: fox
```
Output:
```
The word fox appears 2 time(s) in the text.
```

### Additional Task:
- Include code to find and display the word(s) with the highest occurrence count.
- Determine the time complexity for finding the occurrences.

### Key Concepts:
- **Dictionary Usage:** Efficiently count occurrences using a dictionary for mapping words to their counts.
- **User Input Handling:** Securely receiving and processing user input.
- **Error Handling:** Properly addressing cases where a word is not in the text.

### Analysis:
- **Time Complexity:** The time complexity of counting word occurrences and finding the most frequent word is `O(n)`, where `n` is the number of words. This is due to a single pass through the text to populate the dictionary.
```

---

```markdown
**Exercise 15:**

Create a program that implements a Spanish to English translator dictionary. This program will offer the user the following functionalities:

1. **Add or update dictionary terms**
2. **Translate a term from English to Spanish**
3. **Display all terms in the dictionary**
4. **Exit the translator**

The program implements a function called **"menu"** that will display the different options to the user, prompt them to enter the option they want to perform, and return that value. Include error control for the menu function.

Use a **dictionary** to manage all the translator dictionary terms. The keys will be the terms in English, and the values will be the terms in Spanish. At the beginning of the main program, declare a variable of type dictionary that you will initialize with the values "uno," "dos," "tres" along with their corresponding keys translated.

After executing the selected option, the program should prompt the user to select a new option, continuing to do so until the user chooses to exit the program.

---

**Example of execution (user-entered data in bold):**

```
Text: You are not at all like my rose he said as yet you are nothing
no one has tamed you and you have tamed no one you are like my fox
when I first knew him he was only a fox like a hundred thousand other
foxes but I have made him my friend and now he is unique in all the
world

Enter a word: **I**

The word I appears 2 time(s) in the text.
The word that appears the most appears 4 times.
```
```

---

```markdown
### Exercise 16: Manage Student Grades Using a Dictionary

Create a program that manages student grades using a dictionary. 

- **Dictionary Initialization**: 
  Initialize a dictionary named `student_grades` with student names as keys and their respective grades as values. Include at least 5 students.

**Example**: 
```python
student_grades = {
    "Alice": 9.2,
    "Bob": 8.5,
    "Charlie": 7.8,
    "Diana": 9.5,
    "Eva": 8.8
}
```

1. **Function: `display_grades`**  
   - Takes `student_grades` as an argument and prints the names and grades of each student.
   - **Time Complexity**: O(n), where n is the number of students.

2. **Function: `add_grade`**  
   - Takes a `student_grades` dictionary as an argument.
   - Prompts the user to enter a student name and a grade, then adds this information to the input dictionary.
   - Returns the updated dictionary.
   - Handles cases where the user enters a name that already exists.
   - **Time Complexity**: O(1), for adding or updating a grade.

3. **Function: `average_grade`**  
   - Takes a `student_grades` dictionary as an argument.
   - Calculates and returns the average grade of all students.
   - **Time Complexity**: O(n), where n is the number of students.

4. **User Menu**  
   Display a menu to the user with the following options:
   1. Display student grades
   2. Add a new grade
   3. Calculate average grade
   4. Exit

   The menu should continuously prompt the user for input until they choose to exit.

**Example of Execution**: 
```
*******************
Student Grades:
*******************

Menu
1. Display student grades
2. Add a new grade
3. Calculate average grade
4. Exit

Enter an option from 1 to 4: **-1**
Incorrect option
```
```

---

```markdown
# Student Grades System

## Menu Options

1. **Display Student Grades**  
   View the list of all students with their respective grades.

2. **Add a New Grade**  
   Input a new grade for a student. If a student is already graded, you can update their grade.

3. **Calculate Average Grade**  
   Compute the average grade for all students.

4. **Exit**  
   Close the application.

## Example Session

### Displaying Grades

- **Option Selected**: 1
  - **Output**:  
    Alice: 9.2  
    Bob: 8.5  
    Charlie: 7.8  
    Diana: 9.5  
    Eva: 8.8  

### Adding/Updating a Grade

- **Option Selected**: 2
  - **Student**: Charlie
  - **Action**: Update existing grade
  - **New Grade**: 8.7

### Displaying Updated Grades

- **Option Selected**: 1
  - **Output**:  
    Alice: 9.2  
    Bob: 8.5  
    Charlie: 8.7  
    Diana: 9.5  
    Eva: 8.8  

## Key Features

- **Grade Management**: Easily add or modify student grades. The system checks if a grade already exists and offers an option to update it.
- **Ease of Access**: Simple menu structure for quick navigation.

## Usage Tips

- Always double-check grades before updating to ensure accuracy.
- Use the Display option to view all student grades promptly.

---
```

---

```markdown
# Student Grades Program

## Menu

1. **Display student grades**
2. **Add a new grade**
3. **Calculate average grade**
4. **Exit**

### Usage

- **Enter an option from 1 to 4**: The user is prompted to select an option from the provided menu to perform an action.

### Example

- **Option 3**: Calculate average grade.  
  - The program executes and displays:  
    - **The average is 8.9400000000000001**

### Program Flow

1. **Select option**:
   - User selects option `3` to calculate the average.
   - User selects option `4` to exit with the message **"Bye!"**

---

This program provides a simple interface for managing student grades, calculating averages, and exiting the system.
```
