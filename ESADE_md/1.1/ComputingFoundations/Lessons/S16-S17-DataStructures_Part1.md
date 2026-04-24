# S16-S17-DataStructures_Part1

```markdown
# Data Structures - Part 1
**Course:** Computing Foundations 2025-2026

---

## Core Concepts

### Introduction to Data Structures
- **Definition**: A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently.
- **Importance**: Essential for effective data management and algorithm implementation.

### Types of Data Structures
- **Linear Structures**: 
  - **Arrays**: Fixed-size data structure, stored in contiguous blocks of memory.
  - **Linked Lists**: Consist of nodes where each node contains data and a reference to the next node.
  - **Stacks**: LIFO (Last In, First Out) structure, allows operations at one end.
  - **Queues**: FIFO (First In, First Out) structure, allows operations at both ends.
  
- **Non-Linear Structures**:
  - **Trees**: Hierarchical structure with a root node and children forming a tree-like structure.
  - **Graphs**: Consist of vertices (nodes) and edges connecting them.

### Basic Operations
- **Insertion**: Adding a new data element.
- **Deletion**: Removing an existing data element.
- **Traversal**: Accessing each element of the data structure.
- **Searching**: Finding a particular data element.

## Key Arguments and Reasoning

- **Efficiency**: Different data structures offer varying levels of efficiency in terms of time complexity for various operations. Choosing the right structure is crucial for optimizing performance.
- **Complexity Analysis**: Understanding time and space complexity helps in selecting the appropriate data structure for a problem.

## Detailed Descriptions

- **Arrays vs. Linked Lists**:
  - **Arrays**: Pros - Fast access time. Cons - Fixed size, costly insertion/deletion.
  - **Linked Lists**: Pros - Dynamic size, easier insertion/deletion. Cons - Slower access time.
  
- **Stacks and Queues Usage**:
  - **Stacks**: Useful in scenarios like function call management, backtracking algorithms.
  - **Queues**: Useful in scenarios like scheduling tasks, managing requests in a fair order.

## Examples

- **Real-World Application of Trees and Graphs**:
  - **Trees**: Used in databases and file systems for hierarchical data storage.
  - **Graphs**: Used in social networks, transportation networks for representing and analyzing connections.

---

“Do Good. Do Better.”
```

---

```markdown
# Data Structures

A **data structure** is a way of organizing and storing data to perform operations efficiently.

Python provides several **built-in data structures**, each with its own characteristics and use cases:

- **Strings**: Ordered collection of characters; **immutable**  
  *Example*: `my_string = "Hello world!"`

- **Lists**: Ordered collection of items; **mutable**  
  *Example*: `my_list = [1, 2, 3, 'four', 5.0]`

- **Tuples**: Ordered collection of items; **immutable**  
  *Example*: `my_tuple = (1, 2, 3, 'four', 5.0)`

- **Sets**: Unordered collection of **unique** items; **mutable**  
  *Example*: `my_set = {1, 2, 3, 'four', 5.0}`

- **Dictionaries**: Unordered collection of **key-value pairs**; **mutable**  
  *Example*: `my_dict = {'name': 'Pedro', 'age': 52, 'city': 'Barcelona'}`  
```

---

```markdown
# Lists

- **Ordered** sequence of items.

- Each value in the list is identified by an **index**.

- They can be formed by:
  - Elements of the same type → common case.
  - Elements of different types.

- The elements of a list can be modified → **Mutable**.
```

---

```markdown
# Lists - Operations

## Declaration

### Empty List
An empty list is initialized with square brackets with no elements inside.

```python
my_list = []
```

### Initialized List
A list can be initialized with elements upon creation.

```python
int_list = [1, 2, 3, 4]
```

- **Diagram for `int_list`:**

  - Elements: `1, 2, 3, 4`
  - Indexes: `0, 1, 2, 3`

  ```
  int_list
  ------------
  | 1 | 2 | 3 | 4 |
  ------------
  index → 0   1   2   3
  ```

### Mixed Data Type List
Lists can hold different data types, such as strings, integers, and other data types.

```python
data_list = ["CF", 8, "ECTS"]
```

- **Diagram for `data_list`:**

  - Elements: `"CF", 8, "ECTS"`
  - Indexes: `0, 1, 2`

  ```
  data_list
  ------------
  | CF | 8 | ECTS |
  ------------
  index → 0   1   2
  ```
```

---

```markdown
# Lists - Operations

**Access to elements** using square brackets `[ ]`

- **To retrieve the value from an element**

  **Example:**
  ```python
  int_list = [1, 2, 3, 4]
  int_list[0]
  ```
  Output:
  ```
  1
  ```

- **To reassign a value to an element**

  **Example:**
  ```python
  int_list[0] = 11
  int_list[0]
  ```
  Output:
  ```
  11
  ```

### Diagram of `int_list`

#### Initial State
- `int_list`: `[1, 2, 3, 4]`
- Indices:  
  ```
  0  1  2  3
  ```

#### After Reassignment
- `int_list`: `[11, 2, 3, 4]`
- Indices:  
  ```
  0  1  2  3
  ```
```

---

```markdown
# Lists - Operations

### Calculate Length Using Function `len`

- **Concept**: You can calculate the length of a list using the `len` function in Python.

#### Example:
```python
int_list = [1, 2, 3, 4]
len(int_list)
```
- **Output**: `4`

### Diagram Explanation:

- **int_list**: 
  - Contains elements `[1, 2, 3, 4]`
  
- **Indexing**:
  - Each element of the list is assigned an index starting from `0`.
  
  ```
  int_list: [1, 2, 3, 4]
  index   :  0  1  2  3
  ```

- **Operation Description**:
  - `len(int_list)` returns the total number of elements in `int_list`, which is `4` in this case.
```

---

```markdown
# Lists - Operations

**Traverse** the elements of a list directly through an **index**.

## Code Example

```python
int_list = [1, 2, 3, 4]
for i in range(len(int_list)):
    elem = int_list[i]
    print(elem)
```

### Diagram Explanation

- **`int_list`** is a list containing the elements: [1, 2, 3, 4].
- **Indexes** corresponding to the elements are: 0, 1, 2, 3.

### Code Execution

- The code iterates over the list `int_list` using indices obtained from `range(len(int_list))`.
- `elem = int_list[i]` assigns the current element in the list to the variable `elem`.
- `print(elem)` outputs the element at each iteration.

### Output of the Code

The printed output will be:
```
1
2
3
4
```

### Questions

- **What is the variable being used as index?** `i`
  
- **What is the data type of the variable being used as index?** `int`

### Key Concepts

- **List Traversal**: Accessing all elements of a list using a loop.
- **Indexing**: Using indices to directly access elements from a list.
- **Loops**: `for` loop is used for iterating over a sequence (in this case, an index range).

```

---

```markdown
# Lists - Operations

### Traversing Lists

- **Traverse** the elements of a list indirectly through its **elements**.

### Example Code
```python
int_list = [1, 2, 3, 4]
for elem in int_list:
    print(elem)
```

### Code Explanation

- This Python code initializes a list named `int_list` containing the elements `[1, 2, 3, 4]`.
- A `for` loop is used to iterate over each element in `int_list`.
- During each iteration, the current `elem` is printed.

### Output of the Code
- The output will be:
  ```
  1
  2
  3
  4
  ```

### Additional Information

- **Is the list indexed?**
  - No. During traversal using a `for-in` loop, indexing is not explicitly used.

- **Data Type of `elem`:**
  - At each iteration, `elem` has the data type of the corresponding element of the list.
- **Index Diagram:**
  - `int_list` visually represented with indices:

| index |  0 |  1 |  2 |  3 |
|-------|----|----|----|----|
| value |  1 |  2 |  3 |  4 |

```

---

```markdown
# Lists - Operations

Python provides a wide range of **list methods** for working with lists.

## Methods to Add Elements in Python

| Method Name | Method Description | Example of Use                     |
|-------------|--------------------|------------------------------------|
| `append`    | Add an element to the end of the list, **in place**. | `my_list.append(new_element)`         |
| `extend`    | Add multiple elements to the end of the list (merge two lists), **in place**. | `my_list.extend(other_list)`          |
| `+`         | Add multiple elements to the end of the list (merge two lists). | `my_list = my_list + other_list`      |
| `insert`    | Add an element at a specific position of the list, **in place**. | `my_list.insert(position, new_element)` |

- **`append`**: This method is used when you want to add a single element to the end of a list without creating a new list.

- **`extend`**: This method allows you to add multiple elements (from another list) to the end of the existing list.

- **`+` Operator**: This operation combines two lists and creates a new list that includes elements from both lists.

- **`insert`**: This method is used for adding an element at a specific position in the list. It shifts the element currently at that position (if any) and any subsequent elements to the right.

These operations modify lists in different ways to manage elements effectively.
```

---

```markdown
## Lists - Exercises

**Exercise**: Create a Python program that first asks the user to enter a natural number N (N>0) through the keyboard. Subsequently, display on the screen the sequence of positive integer numbers ranging from 0 to N, inclusive. To achieve this, create an empty list and add the desired elements, one by one. Print the list at the end of the program.

- **Task**: Traverse the list to print element by element. Separate them by semicolons.
- **Modification**: Add an extra element at the beginning of the list before printing it.

### Python Code Example

```python
num = int(input("Enter a natural number: "))
my_list = []

for i in range(num+1):
    my_list.append(i)

my_list.insert(0, "first element")
for elem in my_list:
    print(elem, end=";")
```

### Core Concepts

- **Input Handling**: The program begins by asking the user for a natural number.
- **List Creation**: An empty list, `my_list`, is initialized to store numbers from 0 to N.
- **Loop and Append**: A `for` loop is used to append each number from 0 to N into `my_list`.
- **Insert Element**: The string "first element" is inserted at the start of `my_list`.
- **List Traversal and Output**: The `my_list` is traversed, and each element is printed, separated by semicolons.

### Key Python Functions Used

- **`int(input())`**: Takes input from the user and converts it to an integer.
- **`range(start, stop)`**: Generates a sequence of numbers from start to stop-1.
- **`.append(value)`**: Adds an element to the end of the list.
- **`.insert(index, value)`**: Inserts an element at the specified index in the list.
- **`print` with `end`**: Prints elements in a single line, separated by specified characters (semicolons in this example).
```

---

```markdown
# Lists - Exercises

### Exercise 1:
Create a Python program that declares and initializes two separate lists, merges these lists into a third list, and prints the elements of the merged list, separated by spaces.

**Note:** Do not use `join` or `map` functions.

```python
first_list = ["apple", "orange", 3]
second_list = [3.14, 5.21]

combined_list = first_list + second_list

for element in combined_list:
    print(element, end=" ")
```

### Exercise 2:
Create a Python program that declares and initializes two separate lists. Add the elements of the second list to the end of the first list. Then, print each element of the updated first list, separated by spaces, by accessing elements through indexing.

**Note:** Do not use `join` or `map` functions.

```python
first_list = ["apple", "orange", 3]
second_list = [3.14, 5.21]

first_list.extend(second_list)

for i in range(len(first_list)):
    print(first_list[i], end=" ")
```
```

---

```markdown
# Lists - Operations

Python provides a wide range of [list methods](https://docs.python.org/3/tutorial/datastructures.html) for working with lists.

## Methods to Remove Elements in Python

### Method Overview

| Method Name | Method Description                             | Example of Use                       |
|-------------|-------------------------------------------------|--------------------------------------|
| `pop`       | Remove and returns the last element from the list | `elem_pop = my_list.pop()`          |
| `pop`       | Remove and returns an element by its index      | `elem_pop = my_list.pop(index)`     |
| `remove`    | Remove an element by its value                  | `my_list.remove(value)`             |

### Detailed Explanation

- **pop()** without an index:
  - Removes and returns the last element of the list.
  - Useful when you want to retrieve and eliminate the last item in a list.

- **pop(index)**:
  - Removes and returns an element at a specified index.
  - Ideal for extracting and deleting an element at a known position within the list.

- **remove(value)**:
  - Removes the first occurrence of a specified value in the list.
  - Useful for eliminating a specific element without knowing its position.

### Example Usage

1. Removing the last element:
   ```python
   elem_pop = my_list.pop()
   ```

2. Removing by index:
   ```python
   elem_pop = my_list.pop(index)
   ```

3. Removing by value:
   ```python
   my_list.remove(value)
   ```

By using these methods, you can efficiently manipulate list elements in Python.
```

---

```markdown
# Lists - Exercises

**Exercise**: Given the list of integers `numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]`

1. **Remove the number 3 from the list. Print the updated list.**
2. **Remove the last element from the list. Print the updated list and the element removed.**
3. **Remove the element at index 2. Print the updated list and the element removed.**

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 1
numbers.remove(3)
print(numbers)

# 2
last_elem = numbers.pop()
print(f"Element removed: {last_elem}.\nUpdated list: {numbers}")

# 3
elem_at_idx_2 = numbers.pop(2)
print(f"Element removed: {elem_at_idx_2}.\nUpdated list: {numbers}")
```
```

---

```markdown
# Lists - Operations

Python provides a wide range of list methods for working with lists.

### Methods to sort elements in Python include:

| Method name        | Method description                                     | Example of use              |
|--------------------|--------------------------------------------------------|-----------------------------|
| **sort**           | Sort a list in ascending order, in place               | `my_list.sort()`            |
| **sort(reverse=True)** | Sort a list in descending order, in place           | `my_list.sort(reverse=True)`|
| **reverse**        | Reverse the order of elements in a list, in place      | `my_list.reverse()`         |
```

---

```markdown
# Lists - Exercises

**Exercise**: Create a Python program that reverses a text that reads from the keyboard and displays it on the screen. To achieve this, use the method `reverse` from the `list` data structures.

```python
text_list = list(input("Enter a text: "))
text_list.reverse()

for elem in text_list:
    print(elem, end="")
```

## Core Concepts and Explanations

- **Lists in Python**: A list is a versatile data structure in Python that can hold multiple items. Lists are ordered and mutable, meaning the elements can be changed after the list is created.

- **Reversing a List**: The `reverse()` method reverses the elements of the list in place. This operation changes the order of elements in the original list.

## Key Elements of Code

1. **Input**: 
   ```python
   text_list = list(input("Enter a text: "))
   ```
   - The `input()` function captures user input.
   - `list(input(...))` converts the input string into a list of characters.

2. **Reverse Method**: 
   ```python
   text_list.reverse()
   ```
   - This method reverses the list `text_list` in place.
   
3. **Printing Reversed Text**:
   ```python
   for elem in text_list:
       print(elem, end="")
   ```
   - Iterates over each element in the reversed list.
   - `end=""` ensures printed elements are concatenated into a single line.
```

---

```markdown
# Lists - Exercises

**Exercise:** Create a Python program that asks the user to input 3 European capitals, ensures the first letter of each capital is in uppercase, and then orders the list in alphabetical order.

```python
capitals = []
for i in range(3):
    capitals.append(input("Enter a European capital: "))
    capitals[i] = capitals[i].capitalize()

capitals.sort()
print(f"Ordered list: {capitals}")
```

## Core Concepts and Explanations

- **Lists**: A collection data type in Python that is used to store multiple items in a single variable. Lists are created using square brackets.

- **For Loop**: Used to iterate over a sequence (like a list or a string). In this example, `for i in range(3)` is used to execute the loop three times.

- **Input Function**: `input()` is used to take input from the user. The argument of the input function is the prompt string displayed to the user.

- **Append Method**: Adds an item to the end of the list. Here, `capitals.append()` adds the user input to the `capitals` list.

- **Capitalize Method**: `capitalize()` makes the first character of a string uppercase and the rest lowercase.

- **Sort Method**: `sort()` arranges the elements of a list in a specific order (default is ascending order).

- **Formatted String**: `f"Ordered list: {capitals}"` is a formatted string, where curly braces `{}` are used to embed expressions like `capitals` inside the string.

## Example of Execution

1. **User Input:**
   - Input 1: "paris"
   - Input 2: "rome"
   - Input 3: "berlin"

2. **Processing:**
   - The program capitalizes each city: "Paris", "Rome", "Berlin".
   - Sorts the list: ["Berlin", "Paris", "Rome"].

3. **Output:**
   - The ordered list: `Ordered list: ['Berlin', 'Paris', 'Rome']`
```

---

```markdown
# Lists - Operations

Python provides a wide range of **list methods** for working with lists.

## Methods to Search Elements in Python Include:

| **Method Name** | **Method Description**                                         | **Example of Use**                     |
|-----------------|----------------------------------------------------------------|----------------------------------------|
| **count**       | Number of occurrences of an element in a list                  | `num = my_list.count(elem)`            |
| **index**       | Get the index of an element in a list                          | `ind = my_list.index(elem, index_init, index_end)`<br>– optional parameters |
| **in**          | Determine if a value is in a list                              | `elem in my_list`                      |
| **min**         | Returns the minimum value of the list                          | `min_elem = min(my_list)`              |
| **max**         | Returns the maximum value of the list                          | `max_elem = max(my_list)`              |
```

---

```markdown
# Lists - Exercises

**Exercise:** Given the list of number `numbers = [1, 2, 3, 4, 2, 5, 2, 6, 7]`

1. **Find the number of occurrences of the element with the value 2 in the list.**
2. **Find the index of the first occurrence of the element with the value 2 in the list.**
3. **Find the index of the second occurrence of the element with the value 2 in the list.**
4. **Check if the element with the value 8 is in the list.**
5. **Print the maximum and minimum values in the list.**

```python
numbers = [1, 2, 3, 4, 2, 5, 2, 6, 7]

# 1
num = numbers.count(2)
print(f"{num} occurrences of element with value 2")

# 2
first_idx = numbers.index(2)
print(f"First occurrence of element with value 2, at index {first_idx}")

# 3
second_idx = numbers.index(2, first_idx+1, len(numbers))
print(f"Second occurrence of element with value 2, at index {second_idx}")

# 4
is_8_in_list = 8 in numbers
print(f"Element with value 8 is in the list: {is_8_in_list}")

# 5
print(f"max element: {max(numbers)}, min element: {min(numbers)}")
```
```

- **count() method:** Returns the number of occurrences of a specific element in the list.
- **index() method:** Finds the first index of a specified element. Index search can also be limited to a specific range within the list using start and end parameters.
- **in keyword:** Checks for the existence of an element in the list, returning a boolean value.
- **max() and min() functions:** These functions return the maximum and minimum values from the list, respectively.
```

---

```markdown
# Lists - Operations

Python provides a wide range of [list methods](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) for working with lists.

### Methods to obtain a sublist of elements in Python

- In Python, a sublist refers to a portion or subset of a list. It is created by extracting a sequence of elements from the original list. The sublist retains the order of the elements in the original list.
  
- You can create a sublist using **slicing notation**.
  - Sublists allow you to work with specific segments of a list without modifying the original list.

### Slicing notation:

```python
sub_list = my_list[lower_bound_index:upper_bound_index:step]
```

- **Lower bound index included**, upper bound index excluded.
- **Default values**:
  - `lower_bound_index = 0`
  - `upper_bound_index = len(my_list)`
  - `step = 1`
```

---

```markdown
# Lists - Operations

Python provides a wide range of **list methods** for working with lists.

- **Methods to obtain a sublist of elements in Python**:
  - In Python, a sublist refers to a portion or subset of a list. It is created by **extracting a sequence of elements** from the original list. The sublist retains the order of the elements in the original list.

  - You can create a sublist using **slicing notation**.
  - Sublists allow you to work with specific segments of a list without modifying the original list.

## Slicing Notation

```python
sub_list = my_list[lower_bound_index:upper_bound_index:step]
```

- **Lower bound index included, upper bound index excluded**.
  
- **Default values**:
  - `lower_bound_index` = 0
  - `upper_bound_index` = `len(my_list)`
  - `step` = 1

## Examples

### What are the outputs of these codes?

```python
1. original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
2. sublist = original_list[2:7]
3. print(sublist)
```

```python
1. original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
2. sublist = original_list[2:7:2]
3. print(sublist)
```
```markdown

---

```markdown
# Lists - Exercises

**Exercise:** Create a list of 10 integers.

1. **Create a sublist of the first 5 elements.**
2. **Create a sublist of elements from index 3 to index 7 (inclusive).**
3. **Create a sublist of elements from index 3 to the end of the list.**
4. **Create a sublist of elements at even indices.**
5. **Print all the sublists.**

```python
numbers = [1, 2, 3, 4, 2, 5, 2, 6, 7, 10]
sublist1 = numbers[:5]
sublist2 = numbers[3:8]
sublist3 = numbers[3:]
sublist4 = numbers[::2]
print(sublist1, sublist2, sublist3, sublist4)
```

### Core Concepts

- **List Slicing:**
  - Retrieve portions (sublists) of a list using index ranges.
  - Syntax: `list[start:stop]` fetches items from index `start` to `stop-1`.
  - Omitting `start` or `stop` implies starting from the beginning or going to the end, respectively.

- **Examples in Python:**
  - `numbers[:5]` extracts the first 5 elements.
  - `numbers[3:8]` gets elements from the 4th to the 8th.
  - `numbers[3:]` retrieves elements from the 4th to the last.
  - `numbers[::2]` fetches elements at even indices.

- **Output:**
  - The `print` function is used to display each sublist.
```

---

```markdown
# Lists of Lists - Matrices

A list of lists, often referred to as a matrix, provides a way to organize and store data in a two-dimensional format.

- **Each element in the outer list corresponds to a row.**
- **Within each row, elements in the inner lists represent individual columns.**

- **Each value in the matrix is identified by two indices**: the index of the outer list and the index of the inner list (in this order!).

### Declaration

```python
my_matrix = [[list1], [list2], …, [listN]]
```

### Example: 2x3 Matrix

```python
my_matrix = [[1, 2, 3], [4, 5, 6]]
```

### Index Explanation
- **Index of the inner list (column index):** 0, 1, 2
- **Index of the outer list (row index):** 0, 1

### Matrix Representation

| my_matrix |     |        
|-----------|-----|
| 1  2  3   |  0  | ← row index\
| 4  5  6   |  1  |\
  ↑  ↑  ↑         ↓\
  0  1  2  ← column index 
```

---

```markdown
# Lists of Lists - Matrices

A list of lists, often referred to as a matrix, provides a way to organize and store data in a two-dimensional format.

- **Outer list**: Each element corresponds to a row.
- **Inner lists**: Within each row, elements represent individual columns.

- **Indices**: Each value in the matrix is identified by two indices:
  - The index of the outer list.
  - The index of the inner list (in this order!).

### Declaration

```python
my_matrix = [[list1], [list2], …, [listN]]
```

### Example: 2x3 Matrix

```python
my_matrix = [[1, 2, 3], [4, 5, 6]]
```

- **Index of the outer list**: 
  - 0, 1
- **Index of the inner list**: 
  - First row: 0, 1, 2
  - Second row: 0, 1, 2

### Matrix Visualization

- **Row index** (index of the outer list):
  - `0`
  - `1`

```
my_matrix:
  1  2  3   0
  4  5  6   1
  0  1  2  → index of the inner list (column index)
```
```

---

```markdown
# Lists of Lists - Matrices

- **Access to elements** using square brackets `[]` for each index
  - To retrieve the value from an element

## Example: 2x3 Matrix

```python
my_matrix = [[1, 2, 3], [4, 5, 6]]
```

### Index Explanation

- **Index of the Inner List:** (Column index)
  - `0 1 2`

- **Index of the Outer List:** (Row index)
  - `0 1`

### Diagram Representation

- **my_matrix** is represented as:

  ```
  my_matrix
  -----
  |1 2 3|  0
  |4 5 6|  1
  -----
   0 1 2
  ```

- **Explanation:**
  - Row indices are `0` for `[1, 2, 3]` and `1` for `[4, 5, 6]`.
  - Column indices within each list are `0, 1, 2`.

### Element Access

- **Accessing a specific element:**

```python
my_matrix[0][2]
```

- This accesses the element at the 0th row and 2nd column, which is `3`.
```

---

```markdown
# Lists of Lists - Matrices- Exercises

## Exercise:

**Create a 10x10 matrix with all its elements to 0.**

To achieve this:

1. **Declare an empty list.**
2. **Iterate over the number of desired rows.**
   - Append an empty list for each row.
   - Iterate over the number of desired columns for each row.
     - Append the value 0 at each row being traversed, for each column.

```python
n_row = 10
n_column = 10
matrix = []

for i in range(n_row):
    matrix.append([])
    for j in range(n_column):
        matrix[i].append(0)
```
```

---

```markdown
# Lists of Lists - Matrices

## Traverse a Matrix

- **Definition**: Iterating across the inner list elements for each outer list element.

### Example: 2x3 Matrix

```python
matrix = [[1, 2, 3], [4, 5, 6]]

# Traverse the outer list
for i in range(len(matrix)):
    # Traverse the inner lists
    for j in range(len(matrix[i])):
        # Access to each (i, j) element
        print(matrix[i][j])
```

### What is the output of this code?

1. `1`
2. `2`
3. `3`
4. `4`
5. `5`
6. `6`

- The code traverses a 2x3 matrix, iterating over each element in the inner lists and printing them in order.
```

---

```markdown
# Lists of Lists - Matrices

## Traverse a Matrix
- **Definition:** Iterate across the inner list elements for each outer list element.

### Example: 2x3 Matrix

```python
matrix = [[1, 2, 3], [4, 5, 6]]

# Traverse the outer list
for i in range(len(matrix)):
    # Traverse the inner lists
    for j in range(len(matrix[i])):
        # Access to each (i, j) element
        print(matrix[i][j])
```

### Print the Matrix in a Structured, Matrix-like Format:

```python
matrix = [[1, 2, 3], [4, 5, 6]]

# Traverse the outer list
for i in range(len(matrix)):
    # Traverse the inner lists
    for j in range(len(matrix[i])):
        # Access to each (i, j) element
        print(matrix[i][j], end=" ")
    print()
```

- **Output:**
  ```
  1 2 3
  4 5 6
  ```
```

---

```markdown
# Lists of List of List of …

List of lists of … is a data structure particularly powerful because of its **extensibility to more dimensions**.

Beyond a matrix (list of lists), you can create **lists of lists of lists**, forming a **three-dimensional structure**. This extension can continue to **higher dimensions**, providing a flexible framework for handling complex data arrangements.

**Indexing an element** is performed **from the outermost list to the innermost list**.
- To access a specific element, you traverse through each level of nesting, using the corresponding indices for each dimension of the structure.

### Example: 4x3x2

```plaintext
my_struct = [ [ [1, 2],    [3, 4],   [5, 6] ],
              [ [7, 8],    [9, 10],  [11, 12] ],
              [ [13, 14],  [15, 16], [17, 18] ],
              [ [19, 20],  [21, 22], [23, 24] ] ]
```

**Question:**
How to access the element in red? `my_struct[2][1][0]`
```

---

```markdown
# Assignment 8: Study Notes

## Key Concepts and Explanations

- **Core Concepts:** Understand the foundational ideas that will drive the study and completion of Assignment 8. Grasp the essential theories and methodologies relevant to the task.

- **Definitions:** Identify and define key terms and concepts that might appear in the assignment. Clarity on terminology is crucial to avoid misunderstandings.

## Important Formulas

- **Formula 1:** Description of the formula and its application.
  - **Meaning:** Explain what each variable represents and how the formula is used in solving problems related to the assignment.

- **Formula 2:** Another important equation or mathematical procedure.
  - **Meaning:** Break down the components and highlight the situations where this formula is applicable.

## Examples

- **Example 1:** Walkthrough of a practical example using one of the key concepts or formulas.
  - **Explanation:** Step-by-step resolution, emphasizing the application of theory and formula.

- **Example 2:** Additional scenario showcasing the application of another concept or methodology from the assignment.
  - **Analysis:** Detailed analysis and solution, reinforcing the learning objectives.

## Key Arguments or Reasoning

- **Argument 1:** Discuss a principal argument or theory underpinning the assignment’s theme.
  - **Reasoning:** Logical explanation of why this argument is relevant and how it supports the overarching subject matter.

- **Argument 2:** Explore a counterargument or alternative perspective.
  - **Critical Thinking:** Highlight the significance of different viewpoints and their impact on the understanding of the subject.

## Detailed Descriptions of Graphs, Charts, or Diagrams

- **Diagram 1:** Explanation of the diagram’s components and what it illustrates in the context of the assignment.
  - **Insight:** Interpretation of the data being presented and its relevance to key concepts.

- **Chart 1:** Description of the type of information the chart conveys and its importance.
  - **Analysis:** Provide insights into trends or patterns depicted and their implications for the assignment.

--- 

### Additional Notes

- **Practice:** Engage with practice exercises related to the assignment’s content to reinforce understanding.
- **Resources:** Utilize additional reading materials or resources to deepen comprehension of complex topics.

> Do Good. Do Better.
```

---

```markdown
# Questions?

## Core Concepts and Explanations

In this section, begin by focusing on questions you may have. This is often an opportunity to clarify core concepts or delve deeper into topics discussed. Reflect on the following areas:

- **Understanding Key Concepts:** Revisit the definitions and explanations provided throughout the course or session. Ensure clarity on the primary theories and methodologies introduced.

- **Exploring Examples:** Consider practical applications and real-world examples provided. Reflect on how these examples illustrate the theoretical concepts.

- **Analyzing Formulas and Calculations:**
  - Review any formulas introduced.
  - Understand the variables involved and what they represent.
  - Practice solving example problems using these formulas to reinforce understanding.

## Definitions

1. **[Insert Key Term]:** 
   - **Definition:** Provide a brief explanation.
   - **Significance:** Why is this term important in the context of your studies?

## Key Arguments or Reasoning

- **Argument 1:** Outline the primary argument or thesis presented. Support this with evidence or reasoning discussed.
- **Argument 2:** Introduce a counterargument or alternative perspective and explain its basis.

## Diagrams and Charts

- If the session included visual aids, deconstruct each diagram:
  - **Title/Label:** What is the focus of the diagram?
  - **Components:**
    - **Axes or Parts:** Describe what each label or section represents.
    - **Trends/Patterns:** Identify any observable patterns or relationships.

## "Do Good. Do Better."

This phrase serves as an inspirational reminder to consistently strive for ethical practices and continuous improvement in your field of study.

---

Reflect on these elements as you formulate your questions. Ensure clarity in concepts and address any ambiguities you may have encountered.
```
