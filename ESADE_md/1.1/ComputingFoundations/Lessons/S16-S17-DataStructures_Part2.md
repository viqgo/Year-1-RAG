# S16-S17-DataStructures_Part2

```markdown
# Data Structures - Part 2

## Computing Foundations 2025-2026

---

## Topics Covered

### Core Concepts and Explanations

- **Data Structures Overview**
  - Introduction to various data structures and their importance in computing.
  - Understanding the efficiency and application of different structures.

- **Linear and Non-linear Data Structures**
  - **Linear Structures:** Arrays, Linked Lists, Stacks, Queues.
  - **Non-linear Structures:** Trees, Graphs.

### Definitions

- **Array:**
  - A collection of items stored at contiguous memory locations.
  - Each element can be accessed via an index.

- **Linked List:**
  - A sequence of nodes where each node points to the next node.
  - Types: Singly, Doubly, and Circular Linked Lists.

- **Stack:**
  - A collection of elements with Last In First Out (LIFO) access pattern.
  - Operations: Push, Pop, Peek.

- **Queue:**
  - A collection of elements with First In First Out (FIFO) access pattern.
  - Operations: Enqueue, Dequeue, Front, Rear.

- **Tree:**
  - A hierarchical structure with a root node and child nodes.
  - Types: Binary Tree, Binary Search Tree, AVL Tree.

- **Graph:**
  - A collection of nodes connected by edges.
  - Types: Directed, Undirected, Weighted, Unweighted graphs.

### Examples

- **Array Example:**
  - Accessing the third element: `array[2]`.

- **Stack Example:**
  - Push 1 -> Push 2 -> Pop (removes 2) -> Push 3 -> Peek (displays 3).

### Key Arguments

- **Efficiency Considerations:**
  - Arrays vs. Linked Lists: Trade-offs between access time and dynamic sizing.
  - Trees vs. Graphs: Usage in hierarchical data vs. complex networks.

### Detailed Descriptions

- **Tree Diagram:**
  - Root node at the top.
  - Connected nodes representing parent-child relationships.

- **Graph Chart:**
  - Nodes represented as circles.
  - Edges connecting nodes showing relationships.

---

### Formulas

- **Array Indexing:**
  - Access time: O(1).

- **Linked List Operations:**
  - Insertion/Deletion: O(1) at the beginning.

- **Stack Operations:**
  - Push/Pop: O(1).

- **Queue Operations:**
  - Enqueue/Dequeue: O(1).

---

### Conclusion

Understanding and utilizing the correct data structure is crucial for efficient algorithm design and implementation. Mastery of these structures enhances problem-solving and computational efficiency.

```

---

```markdown
# Data Structures

A **data structure** is a way of **organizing** and **storing** data to perform operations efficiently.

Python provides several **built-in data structures**, and each has its own characteristics and use cases.

- **Strings**: ordered collection of characters; **immutable**  
  *Example*: `my_string = "Hello world!"`

- **Lists**: ordered collection of items; **mutable**  
  *Example*: `my_list = [1,2,3,'four',5.0]`

- **Tuples**: ordered collection of items; **immutable**  
  *Example*: `my_tuple = (1,2,3,'four',5.0)`

- **Sets**: unordered collection of **unique** items; **mutable**  
  *Example*: `my_set = {1,2,3,'four',5.0}`

- **Dictionaries**: unordered collection of **key-value pairs**; **mutable**  
  *Example*: `my_dict = {'name':'Pedro','age':52,'city':'Barcelona'}`
```

---

```markdown
# Tuples

- **Ordered** sequence of items

- Each value in the tuple is identified by an **index**

- They can be formed by:
  - Elements of the same type → common case
  - Elements of different types
  
- The elements of a tuple cannot be modified → **Immutable**
```

---

```markdown
# Tuples - Operations

## Declaration

- **Empty tuple**: 
  ```python
  my_tuple = ()
  ```
```

---

```markdown
# Tuples - Operations

## Declaration

- **Empty tuple:**
  ```python
  my_tuple = ()
  ```

- **Initialized tuple:**
  ```python
  int_tuple = (1, 2, 3, 4)
  ```

### int_tuple Representation:

| Value | Index |
|-------|-------|
| 1     | 0     |
| 2     | 1     |
| 3     | 2     |
| 4     | 3     |

- **data_tuple:**
  ```python
  data_tuple = ("CF", 8, "ECTS")
  ```

### data_tuple Representation:

| Value | Index |
|-------|-------|
| CF    | 0     |
| 8     | 1     |
| ECTS  | 2     |
```

---

```markdown
# Tuples - Operations

- **Access to elements** using square brackets `[]`
  - To retrieve the value from an element within the tuple.

### Example

```python
int_tuple = (1, 2, 3, 4)
int_tuple[0]
```

- The output will be `1`, accessing the first element of the tuple.

### Diagram

- **int_tuple**:
  - A tuple containing integers: `(1, 2, 3, 4)`

```
+---+---+---+---+
| 1 | 2 | 3 | 4 |
+---+---+---+---+
```

- **Index**:
  - The index for accessing elements starts at `0`.
  - Corresponding index for elements:
    - `1` at index `0`
    - `2` at index `1`
    - `3` at index `2`
    - `4` at index `3`
```
index →   0   1   2   3
```

Using these indices allows you to access each element in the tuple based on its position.
```

---

```markdown
# Tuples - Operations

- **Access to elements** using square brackets [ ]

  - To retrieve the value from an element.
  
    **Example:**
    ```python
    >>> int_tuple = (1, 2, 3, 4)
    >>> int_tuple[0]
    1
    ```

  - To reassign a value to an element.

    **Example (not allowed):**
    ```python
    >>> int_tuple[0] = 11
    ```

    ! This operation is not possible because tuples are immutable.

## Diagram:

- **int_tuple**

  | 1 | 2 | 3 | 4 |
  |---|---|---|---|

- **Index**

  | 0 | 1 | 2 | 3 |
  
**Note:** Tuples are immutable! This means once a tuple is created, its elements cannot be changed. Attempting to reassign a value will result in an error.
```

---

```markdown
# Tuples - Operations

### Calculate Length using Function `len`

To determine the number of elements in a tuple, use the `len` function. This is an essential operation when working with tuples, as it helps you understand how many elements are contained within.

#### Example

```python
int_tuple = (1, 2, 3, 4)
len(int_tuple)
```

- **Output**: `4`

#### Diagram

- **int_tuple**: Represents the tuple `(1, 2, 3, 4)`.
- **Indices**: The position of elements in a tuple starts from `0`.

| Element | Index |
|---------|-------|
|    1    |   0   |
|    2    |   1   |
|    3    |   2   |
|    4    |   3   |

The indices illustrate the position of each element in the tuple, which is crucial for accessing elements individually using indexing.
```

---

```markdown
## Tuples - Operations

### Traverse the elements of a tuple, directly, through an index.

```python
int_tuple = (1, 2, 3, 4)
for i in range(len(int_tuple)):
    elem = int_tuple[i]
    print(elem)
```

- **int_tuple**: A tuple consisting of the elements `(1, 2, 3, 4)`.
- **Traversal**:
  - Loop iterates over the indices of `int_tuple` using `range(len(int_tuple))`.
  - **i**: The variable used as the index in the loop.
  - For each `i`, `elem = int_tuple[i]` assigns the current element to `elem`.
  - `print(elem)` outputs each element.

### Diagram Explanation

- **int_tuple**:
  - Element values: `1, 2, 3, 4`
  - Corresponding indices: `0, 1, 2, 3`

### Questions

1. **What is the output of this code?**
   - The output will be:
     ```
     1
     2
     3
     4
     ```

2. **What is the variable being used as index?**
   - The variable `i` is used as the index to access elements of the tuple.
```

---

```markdown
# Tuples - Operations

### Traversing Tuples

- **Traverse** the elements of a tuple directly through an **index**.

### Example Code to Traverse a Tuple

```python
int_tuple = (1, 2, 3, 4)
for i in range(len(int_tuple)):
    elem = int_tuple[i]
    print(elem)
```

- **Output of this code:**
  ```
  1
  2
  3
  4
  ```

- **Variable used as index:** `i`

### Diagram

- **Tuple:** `int_tuple = (1, 2, 3, 4)`
  
  | Element | 1 | 2 | 3 | 4 |
  | ------- |-- |-- |-- |-- |
  | Index   | 0 | 1 | 2 | 3 |

### Key Concepts

- **Accessing Elements by Index:**
  - Access each element of a tuple using a `for` loop and the `range()` function to iterate over indices.
  - `range(len(int_tuple))` gives a sequence of indices from `0` to `len(int_tuple) - 1`.

- **Print Elements:**
  - Retrieve each element within the loop using the current index `i`.
  - Print each element individually.
  
Using an index to traverse a tuple allows for accessing and processing each element sequentially.
```

---

```markdown
# Tuples - Operations

### Traverse the elements of a tuple, indirectly, through its elements

```python
int_tuple = (1, 2, 3, 4)
for elem in int_tuple:
    print(elem)
```

**Diagram:**

- **int_tuple:**
  - Elements: `1 2 3 4`
  - Index: `0 1 2 3`

**What is the output of this code?**

- The code traverses the tuple `int_tuple` and prints each element.
- The output will be:
  ```
  1
  2
  3
  4
  ```

**Key Concepts:**

- **Tuples** are immutable sequences in Python used to store collections of items.
- **Iteration** over a tuple involves accessing each element one at a time.
- The `for` loop is utilized to traverse through all elements, printing them individually.

```markdown
- **Immutable**: Tuples cannot be changed after their creation.
- **Indexing**: Each element in a tuple can be accessed using its index from `0` to `n-1`, where `n` is the number of elements.
```
```

---

```markdown
# Tuples - Operations

### Traverse the elements of a tuple, indirectly, through its elements

```python
1 int_tuple = (1, 2, 3, 4)
2 for elem in int_tuple:
3     print(elem)
```

### What is the output of this code?
```
1
2
3
4
```

### Explanation:

- **Tuple Definition**: A tuple is defined using parentheses `()` and is immutable.
- **Traversal**: The `for` loop traverses each element of the tuple `int_tuple`.

### Diagram:

- **int_tuple**:
  - Elements: 1, 2, 3, 4
  - Indices: 0, 1, 2, 3

In the given diagram, each element of `int_tuple` (1, 2, 3, 4) is shown along with their respective indices (0, 1, 2, 3).

### Key Concepts:

- **Tuple Traversal**: Using a `for` loop to iterate over each element inside the tuple.
- **Output**: Each element of the tuple is printed on a new line when traversed.
```

---

```markdown
# Tuples as Function Return

In Python, tuples are often used when **returning more than one value from a function**:

- **Immutability** prevents unintentional modification of the returned values.
- Tuples are generally more **memory-efficient** and have slightly faster **performance** than lists.
- Tuples can be easily **unpacked**, allowing to assign multiple return values to separate variables.
```

---

```markdown
# Tuples as Function Return

In Python, tuples are often used when **returning more than one value from a function**:

- **Immutability**: Their immutability prevents unintentional modification of the returned values.
- **Memory-Efficiency**: Tuples are generally more memory-efficient and have slightly faster performance than lists.
- **Unpacking**: Tuples can be easily unpacked, allowing to assign multiple return values to separate variables.

### Example:

```python
def add_subtract(a, b):
    add = a + b
    subtract = a - b
    return (add, subtract)

addition, subtraction = add_subtract(10, 4)
print(addition)
print(subtraction)
```
```markdown
- This example defines a function `add_subtract(a, b)` that calculates the sum and the difference of two numbers `a` and `b`.
- The function returns a tuple `(add, subtract)`.
- The returned tuple is unpacked into two variables: `addition` and `subtraction`.
- The values of `addition` and `subtraction` are then printed.

This demonstrates the use of tuples to return and handle multiple values efficiently and safely.
```
```

---

```markdown
# Tuples as Function Return

In Python, tuples are often used when **returning more than one value from a function**:

- **Immutability:** Their immutability prevents unintentional modification of the returned values.
- **Memory Efficiency:** Tuples are generally more memory-efficient and have slightly faster performance than lists.
- **Unpacking:** Tuples can be easily unpacked, allowing to assign multiple return values to separate variables.

## Example:

```python
def add_subtract(a, b):
    add = a + b
    subtract = a - b
    return (add, subtract)

addition, subtraction = add_subtract(10, 4)
print(addition)
print(subtraction)
```

### What is the output of this code?

- `addition` will be `14`
- `subtraction` will be `6`
```
14
6
```
```

---

```markdown
## Tuples as Function Return

In Python, tuples are often used when **returning more than one value from a function**:

- Their **immutability** prevents unintentional modification of the returned values.
- Tuples are generally more **memory-efficient** and have slightly faster **performance** than lists.
- Tuples can be easily **unpacked**, allowing to assign multiple return values to separate variables.

### Example

```python
def add_subtract(a, b):
    add = a + b
    subtract = a - b
    return (add, subtract)

addition, subtraction = add_subtract(10, 4)
print(addition)
print(subtraction)
```

**What is the output of this code?**

- **14**
- **6**
```

---

```markdown
## Tuples - Exercises

**Exercise**: Create a Python program that calculates the square and cube of an integer value introduced by the user. To do this, implement the function `calc_square_cube`, which will receive one parameter and return its square and cube values. Print the results.

### Core Concepts and Explanations

- **Tuples in Python**:
  - Tuples are immutable sequences used to store collections of items.
  - They are similar to lists but immutable, meaning they cannot be changed after creation.
  - Syntax: `(value1, value2, ...)`

### Definitions

- **Immutable**: Once created, the data structure cannot be altered.

### Formulas and Their Meaning

- **Square of a number**: The value obtained by multiplying the number by itself.
  - Formula: \( \text{square} = x^2 \)
- **Cube of a number**: The value obtained by multiplying the number by itself twice.
  - Formula: \( \text{cube} = x^3 \)

### Example Explanation

1. **Function Implementation**:
   - Define a function `calc_square_cube` that takes an integer `x` as a parameter.
   - Compute the square and cube of `x`.
   - Return the results in a tuple.

2. **Usage in a Program**:
   - Prompt the user for an integer input.
   - Pass this input to the `calc_square_cube` function.
   - Unpack the tuple returned by the function.
   - Print the square and cube.

### Key Reasoning

- Using tuples to return multiple values from a function is efficient and syntactically clear.
- This exercise demonstrates basic mathematical operations and illustrates how to handle user input and output in Python.

### Python Example Code

```python
def calc_square_cube(x):
    square = x ** 2
    cube = x ** 3
    return (square, cube)

# Example Usage
user_input = int(input("Enter an integer: "))
result = calc_square_cube(user_input)

square, cube = result
print(f"The square of {user_input} is {square}, and the cube is {cube}.")
```
```

---

```markdown
## Tuples - Exercises

**Exercise:** Create a Python program that calculates the square and cube of an integer value introduced by the user. To do this, implement the function `calc_square_cube`, which will receive one parameter and return its square and cube values. Print the results.

```python
def calc_square_cube(n):
    square = n**2
    cube = n**3
    return (square, cube)

num = int(input("Enter an integer number: "))
num2, num3 = calc_square_cube(num)
print(f"{num}² = {num2}, {num}³ = {num3}")
```
```

- **Function Definition:**
  - **`calc_square_cube(n):`** A function that:
    - Takes an integer `n` as input.
    - Calculates the **square** (`n**2`) and **cube** (`n**3`) of `n`.
    - Returns a tuple `(square, cube)`.

- **Program Execution:**
  - **Input:**
    - Prompts the user to enter an integer number with `input()`.
    - Converts the input string to an integer using `int()`.
  - **Call Function:**
    - Calls `calc_square_cube(num)` to calculate the square and cube.
    - Destructures the returned tuple into `num2` and `num3`.
  - **Output:**
    - Prints the results using an f-string: `"f"{num}² = {num2}, {num}³ = {num3}"`
```

---

```markdown
# Sets

## Core Concepts and Definitions

- **Set**: A collection of distinct objects, considered as an object in its own right. For example, the numbers 1, 2, and 3 are distinct objects when considered separately, but when they are considered collectively as the set {1, 2, 3}, they form a single object.

- **Element**: An object that belongs to a set. If \( a \) is an element of set \( A \), we write \( a \in A \).

- **Subset**: A set \( A \) is a subset of a set \( B \) if all elements of \( A \) are also elements of \( B \). This is denoted \( A \subseteq B \).

- **Proper Subset**: A set \( A \) is a proper subset of \( B \) if \( A \subseteq B \) and \( A \neq B \).

- **Empty Set**: The set with no elements, denoted \( \emptyset \) or \( \{\} \).

- **Universal Set**: The set that contains all the objects under consideration, usually denoted by \( U \).

## Operations on Sets

- **Union**: The union of two sets \( A \) and \( B \), denoted \( A \cup B \), is the set of elements that are in \( A \), in \( B \), or in both.

- **Intersection**: The intersection of two sets \( A \) and \( B \), denoted \( A \cap B \), is the set containing all elements that are both in \( A \) and \( B \).

- **Difference**: The difference of two sets \( A \) and \( B \), denoted \( A - B \) or \( A \backslash B \), is the set containing elements that are in \( A \) but not in \( B \).

- **Complement**: The complement of a set \( A \), denoted \( A' \) or \( \overline{A} \), is the set of all elements in the universal set that are not in \( A \).

## Examples

- Given sets:
  - \( A = \{1, 2, 3\} \)
  - \( B = \{3, 4, 5\} \)

- **Union**: 
  - \( A \cup B = \{1, 2, 3\} \cup \{3, 4, 5\} = \{1, 2, 3, 4, 5\} \)

- **Intersection**:
  - \( A \cap B = \{1, 2, 3\} \cap \{3, 4, 5\} = \{3\} \)

- **Difference**:
  - \( A - B = \{1, 2, 3\} - \{3, 4, 5\} = \{1, 2\} \)

- **Complement**:
  - If the universal set \( U = \{1, 2, 3, 4, 5, 6\} \),
  - \( A' = U - A = \{1, 2, 3, 4, 5, 6\} - \{1, 2, 3\} = \{4, 5, 6\} \)

## Key Arguments and Reasoning

- Understanding sets is fundamental in mathematics as it forms the basis of various mathematical concepts including functions, relations, and more.

- Set operations such as union and intersection are analogous to basic operations on numbers, helping to conceptualize and solve problems involving collections of objects.

- Sets are used to define algebraic structures such as groups, rings, and fields, making them central objects of study in abstract algebra.

- The operations and properties of sets aid in forming logical statements and reasoning about mathematical and real-world problems.

```

---

```markdown
# Sets

- **Unordered** sequence of items 
  - Sets **do not support indexing**.

- Each value in the set is **unique**:
  - Sets automatically eliminate duplicate values.

- They can be formed by:
  - Elements of the same **data type**.

- Sets can be modified:
  - We can add and remove elements after its creation. However, individual elements cannot be modified directly.
  - **Mutable**
```

---

```markdown
# Sets - Operations

## Declaration

- **Empty set:**
  ```python
  my_set = set()
  ```

### Explanation

- **Set Declaration:** 
  - A set is a collection of unique elements in Python.
  - To declare an empty set, you use the `set()` function.
  - Unlike lists or tuples, sets cannot have duplicate elements.
  
#### Example

- **Creating an Empty Set:**

  ```python
  my_set = set()
  ```
  This initializes `my_set` as an empty set. 

### Key Points

- **Sets and Unique Elements:** 
  - They are useful in scenarios where you need to ensure that no duplicates are included.
  
- **Use Cases of Sets:**
  - Membership testing: Checking if an item is in the collection.
  - Elimination of duplicate entries from a sequence.
  - Operations involving mathematical set theory: intersection, union, difference, etc.

Keep in mind, sets in Python are unordered collections, meaning the items do not have a defined order and cannot be accessed by index.
```

---

```markdown
# Sets - Operations

## Declaration

### Empty Set
- **Syntax**: `my_set = set()`
- **Explanation**: This line of code declares an empty set called `my_set`.

### Initialized Set
- **Syntax**: `int_set = {1, 2, 3, 4}`
- **Explanation**: This line of code initializes a set `int_set` with elements `1, 2, 3,` and `4`.

**Key Concepts:**

- **Set**: A set is an unordered collection of unique elements. Sets are mutable, meaning they can be modified after creation.
- **Empty Set Creation**: The function `set()` is used to create an empty set. Note that `{}` creates an empty dictionary, not a set.
- **Initialization**: Sets can be initialized with elements by enclosing them in curly braces `{}`.

**Example:**

```python
empty_set = set()         # Creates an empty set
initialized_set = {1, 2}  # Creates a set with the elements 1 and 2
```

This is a basic overview of how sets are declared and initialized in Python for performing various operations.
```

---

```markdown
# Sets - Operations

- **Set elements** cannot be accessed by index.

### Core Concepts

- **Accessing Elements**:
  - Unlike lists or arrays, the elements of a set in programming cannot be accessed using an index. This is due to the inherent unordered nature of sets.

### Key Characteristics of Sets:

- **Unordered Collection**:
  - A set is a collection of distinct elements.
  - The lack of order means that no specific position or index is assigned to an element.

- **Unique Elements**:
  - Each element in a set is unique; duplicates are not allowed.

- **Use Cases**:
  - Commonly used when the presence or absence of elements is more important than their order or frequency.

### Operations Specific to Sets:

- Operations like union, intersection, and difference can be performed on sets, but they are not part of this slide. These operations enable handling collections of unique items efficiently.

### Practical Example:

- Suppose a set `S` = {1, 2, 3, 4}.
  - Attempting to access `S[0]` would result in an error, as set elements do not have indices.
```

---

```markdown
# Sets - Operations

- **Set elements cannot be accessed by index.**
  - Sets are unordered collections, which means their elements do not have a defined order and cannot be accessed by their position.

- **Calculate length using function `len`.**
  - You can determine the number of elements in a set using the `len()` function, which returns the total count of distinct elements.

## Example

```python
int_set = {1, 2, 3, 4}
len(int_set)
# Output: 4
```

- In this example, `int_set` contains 4 unique integers. The `len()` function returns 4, the total number of elements in the set.
```

---

```markdown
# Sets - Operations

- **Set elements** cannot be accessed by index.

- **Calculate length** using function `len`.

  **Example:**
  ```python
  int_set = {1, 2, 3, 4}
  len(int_set)
  ```
  Output:
  ```
  4
  ```

- **Traverse** the elements of a set indirectly through its elements.

  **Code example:**
  ```python
  int_set = {1, 2, 3, 4}
  for elem in int_set:
      print(elem)
  ```
```

---

```markdown
# Sets - Operations

- **Set elements** cannot be accessed by index.

- **Calculate length** using function `len`
  - **Example:**
    ```python
    int_set = {1, 2, 3, 4}
    len(int_set)  # Output: 4
    ```

- **Traverse** the elements of a set indirectly, through its elements.
  - **Code Example:**
    ```python
    int_set = {1, 2, 3, 4}
    for elem in int_set:
        print(elem)
    ```

- **Check** if an element is present in the set.
  - **Example:**
    ```python
    int_set = {1, 2, 3, 4}
    3 in int_set  # Output: True
    ```
```

---

```markdown
# Sets - Operations

### Methods to add/remove elements in Python include:

| Method name | Method description                                                                 | Example of use                        |
|-------------|------------------------------------------------------------------------------------|---------------------------------------|
| **add**     | Adding a single element to the set                                                 | `my_set.add(value)`                   |
| **update**  | Adding multiple elements to the set                                                | `my_set.update({val1, val2})`         |
| **remove**  | Remove the specified element from the set if present. If not present, it raises an error | `my_set.remove(value)`              |
| **discard** | Remove the specified element from the set if present. If not present, no error is raised | `my_set.discard(value)`            |
| **pop**     | Removes and returns an arbitrary element from the set                               | `popped_elem = my_set.pop()`          |

- **add**: Use this method to insert a single element into a set. 
  - **Example**: `my_set.add('apple')` will add 'apple' to `my_set`.

- **update**: Allows you to add multiple elements at once. The elements should be in an iterable like a set or list. 
  - **Example**: `my_set.update({'banana', 'cherry'})` adds both 'banana' and 'cherry' to `my_set`.

- **remove**: Used to eliminate a specified element from the set. If the element is not found, an exception is raised.
  - **Example**: `my_set.remove('apple')` will remove 'apple' from `my_set`.

- **discard**: Similar to `remove`, but it does not raise an error if the element is not present.
  - **Example**: `my_set.discard('apple')` will try to remove 'apple', but it won't raise an error if 'apple' is not in `my_set`.

- **pop**: This method removes and returns a random element from the set.
  - **Example**: `popped_elem = my_set.pop()` will remove an arbitrary element and store it in `popped_elem`.

Each of these methods are essential for manipulating sets in Python, allowing for dynamic modification through additions and deletions of set elements.
```

---

```markdown
# Sets - Operations

**Methods to compare sets in Python include:**

| Method name  | Method description                                                  | Example of use                       |
|--------------|---------------------------------------------------------------------|--------------------------------------|
| intersection | Returns a new set containing elements that are in common sets       | `common_set = set1.intersection(set2)` |
| union        | Returns a new set containing all unique elements from the sets involved | `combined_set = set1.union(set2)`    |
```

---

```markdown
# Sets - Exercises

**Exercise:** Create a Python program that:

1. **Eliminates the duplicates from the list**

   ```python
   list1 = [1, 2, 3, 4, 4, 5, 1, 6]
   ```

   - **Core Concept:** Use the `set` data structure to remove duplicate elements from a list. Sets automatically enforce uniqueness, making them a suitable choice for this task.

   - **Example Code:**

     ```python
     list1 = [1, 2, 3, 4, 4, 5, 1, 6]
     unique_list1 = list(set(list1))
     print(unique_list1)  # Output: [1, 2, 3, 4, 5, 6]
     ```

2. **Finds the common elements of the two lists**

   ```python
   listA = [12, 14, 35]
   listB = [12, 13, 14, 15]
   ```

   - **Core Concept:** Use set intersection to identify common elements between two lists. The intersection operation returns a set containing elements that are present in both sets.

   - **Example Code:**

     ```python
     listA = [12, 14, 35]
     listB = [12, 13, 14, 15]
     common_elements = list(set(listA) & set(listB))
     print(common_elements)  # Output: [12, 14]
     ```

- **Key Arguments for Using Sets:**
  - Sets provide an efficient way to check membership and eliminate duplicates.
  - Operations such as intersection, union, and difference are inherently supported by sets and can simplify code related to these tasks.
```

---

```markdown
## Sets - Exercises

**Exercise:** Create a Python program that:

1. Eliminates the duplicates from the list  
   `list1 = [1, 2, 3, 4, 4, 5, 1, 6]`
   
2. Finds the common elements of the two lists:  
   `listA = [12, 14, 35]`  
   `listB = [12, 13, 14, 15]`

### Code Example:

```python
# Part 1
list1 = [1, 2, 3, 4, 4, 5, 1, 6]
set1 = set(list1)
print(set1)

# Part 2
listA = [12, 14, 35]
listB = [12, 13, 14, 15]
common_set = set(listA).intersection(set(listB))
print(common_set)
```

### Explanation:

- **Eliminating Duplicates**:
  - Use the `set()` function to convert `list1` into a set. Sets automatically eliminate duplicates because they store only unique elements.
  - Example: Converting `list1` to a set will result in `{1, 2, 3, 4, 5, 6}`.

- **Finding Common Elements**:
  - Use the `intersection` method to find common elements between `listA` and `listB`.
  - Convert both lists to sets and then use the `.intersection()` method.
  - Example: The common elements between `listA` and `listB` are `{12, 14}`.
```

---

```markdown
# Dictionaries

## Core Concepts

- **Definition**: In programming, a dictionary is a data structure that stores pairs of elements – keys and values. It allows for efficient data retrieval using keys, which are unique identifiers.

- **Key-Value Pairs**: Each element in a dictionary is a pair of items, consisting of a key and a value. The key acts as an identifier or index, and the value is the data associated with the key.

- **Mutability**: Dictionaries are typically mutable, meaning that the data they contain can be changed after the dictionary is created. You can add, remove, or modify key-value pairs.

## Examples

1. **Creating a Dictionary**:
   ```python
   student_ages = {
       "Alice": 25,
       "Bob": 22,
       "Charlie": 23
   }
   ```

2. **Accessing Values**:
   ```python
   age_of_alice = student_ages["Alice"]  # Output: 25
   ```

3. **Adding Elements**:
   ```python
   student_ages["David"] = 24
   ```

4. **Modifying Elements**:
   ```python
   student_ages["Alice"] = 26
   ```

5. **Removing Elements**:
   ```python
   del student_ages["Bob"]
   ```

## Key Arguments and Reasoning

- **Lookup Efficiency**: Dictionaries provide quick access to values when the key is known. This efficiency is due to the underlying hash table implementation (in most languages like Python).

- **Use Cases**: 
   - Storing configurations, where each configuration option is a key-value pair.
   - Handling JSON objects in web development.
   - Associating user IDs with user data in applications.

## Summary

Dictionaries are versatile and efficient data structures used extensively in programming for tasks that require data association, quick lookups, and storage of complex data sets. Understanding how to manipulate dictionaries is critical for modern software development.
```

---

```markdown
# Dictionaries

- **Unordered** sequence of items
  - Dictionaries **do not support indexing**.
```

---

```markdown
# Dictionaries

- **Unordered sequence of items**  
  - Dictionaries **do not support indexing**.

- Each element in a dictionary is a **key-value pair**. 
  - The key is a **unique identifier**, and the value is associated with that key.
```

---

```markdown
## Dictionaries

- **Unordered** sequence of items → dictionaries **do not support indexing**.

- Each element in a dictionary is a **key-value pair**. The key is a **unique** identifier, and the value is associated with that key.

- They can be formed by pairs of:
  - Keys and values of the **same data type**.
  - Keys and values of **different data type**.
```

---

```markdown
## Dictionaries

- **Unordered** sequence of items —dictionaries **do not support indexing**.

- Each element in a dictionary is a **key-value pair**. The key is a **unique** identifier, and the value is associated with that key.

- They can be formed by pairs of:
  - Keys and values of the **same data type**.
  - Keys and values of **different data type**.

- Key-value pairs elements of the same dictionary can also be of the same or different data type.
```

---

```markdown
# Dictionaries

- **Unordered** sequence of items → dictionaries **do not support indexing**.

- Each element in a dictionary is a **key-value pair**. The key is a **unique** identifier, and the value is associated with that key.

- They can be formed by pairs of:
  - Keys and values of the **same data type**.
  - Keys and values of **different data type**.

- Key-value pair elements of the same dictionary can also be of the same or different data type.

- Dictionaries can be modified: we can add, remove, and modify key-value pairs after its creation. However, keys cannot be modified directly. → **mutable**
```

---

```markdown
# Dictionaries

- **Python's built-in** mapping type.
- A map is an unordered **associative collection**.
- The association, or mapping, is from a key to a value.

## Diagram

- **Keys**: The unique identifiers for the values.
  - John
  - Mary
  - Rob

- **Values**: The data associated with the keys.
  - A
  - C
  - B

### Key Points

- A dictionary in Python is used to store data values in **key:value pairs**.
- Each key must be unique.
- Values can be of any data type and can repeat.
- **Unordered**: The order that the keys and values are stored can vary.

### Example

A simple dictionary in Python:

```python
example_dict = {
    "John": "A",
    "Mary": "C",
    "Rob": "B"
}
```

In this example:
- "John" is a key, and "A" is the value associated with "John".
- "Mary" is a key, and "C" is the value associated with "Mary".
- "Rob" is a key, and "B" is the value associated with "Rob".
```

---

```markdown
# Dictionaries

Python's built-in **mapping** type.  
A map is an unordered **associative** collection.  
The association, or mapping, is from a key to a value.

### Keys
- Must be unique.
- Immutable type: int, float, string, tuple, bool.

### Values
- Can be repeated.
- Any type (mutable or immutable).

### Diagram
- **Keys**: Examples include `John`, `Mary`, `Rob`.
- **Values**: Corresponding values include `A`, `C`, `B`.

Each key points to (maps to) a value, forming a one-to-one relationship. 

This setup is crucial for efficient data retrieval based on a unique identifier (the key).
```

---

```markdown
## Dictionaries - Operations

### Declaration

- **Empty dictionary:**
  ```python
  my_dict = {}
  ```

A dictionary in programming, particularly in Python, is an unordered collection of data values used to store data values like a map. Unlike other data types that hold only a single value as an element, a dictionary holds a key: value pair. Key-value pairs provide a useful way to store and organize data.

### Core Concepts

- **Dictionaries** are collections of key-value pairs.
- **Keys** are unique within a dictionary while values may not be.
- **Values** can be any data type and can repeat, while keys must be immutable (strings, numbers, or tuples).

### Example

```python
my_dict = {}
```

This initializes an empty dictionary named `my_dict`. You can later add key-value pairs to this dictionary as needed.

Dictionaries are mutable, meaning they can change after creation. This mutability makes dictionaries a powerful tool for storing and manipulating large datasets.
```

---

```markdown
# Dictionaries - Operations

## Declaration

- **Empty dictionary:**
  ```python
  my_dict = {}
  ```

- **Initialized dictionary:**
  ```python
  dict = {key1: value1, key2: value2, …}
  ```
  - **Example:**
    ```python
    dict_numbers = {"one": 1, "two": 2}
    ```

### Key Concepts

- A **dictionary** is a collection of key-value pairs.
- Keys must be unique and can be of any immutable type (such as strings, numbers, or tuples).
- Values can be of any type and can be duplicated.

### Example Explanation

In the example `dict_numbers = {"one": 1, "two": 2}`, the dictionary `dict_numbers` has:

- `"one"` as a key with a value of `1`.
- `"two"` as a key with a value of `2`.

This structure allows for efficient data retrieval based on unique keys.
```

---

```markdown
# Dictionaries - Operations

## Declaration

### Empty dictionary:
```python
my_dict = {}
```

### Initialized dictionary:
```python
dict = {key1 : value1, key2 : value2, …}
```

**Example:**
```python
dict_numbers = {"one" : 1, "two" : 2}
```

## Exercise: What is the output of this code?

```python
dict1 = {"one" : 1, "two" : 2}
dict2 = {"two" : 2, "one" : 1}

if dict1 == dict2:
    print("dict1 equals dict2")
else:
    print("dict1 differs from dict2")
```

- **Explanation:**

  - **Equality of Dictionaries:** In Python, dictionaries are equal if they have the same keys and values, regardless of the order.
  - **Output:** The code will print `dict1 equals dict2` because both dictionaries have the same keys and associated values, just in a different order.
```

---

```markdown
# Dictionaries - Operations

- **Values** are **accessed** through their key, using square brackets `[ ]`

## Syntax

```plaintext
value = dict[key]
```

## Example

```python
>>> dict_numbers = {"one": 1, "two": 2}
>>> dict_numbers["two"]
2
```
```

---

```markdown
# Dictionaries - Operations

- **Values** are **accessed** through their key, using square brackets `[]`

  **Syntax:** 
  ```
  value = dict[key]
  ```

  **Example:**
  ```python
  >>> dict_numbers = {"one": 1, "two": 2}
  >>> dict_numbers["two"]
  2
  ```

- **Values** can also be **accessed** through their key, using the `get` method:

  **Syntax:** 
  ```
  value = dict.get(key)
  ```

  **Example:**
  ```python
  >>> dict_numbers = {"one": 1, "two": 2}
  >>> dict_numbers.get("two")
  2
  ```
```

---

```markdown
# Dictionaries - Operations

- **All values** can be retrieved using the method `values()`.

## Syntax

```python
dictionary.values()
```

## Example

```python
>>> dict_numbers = {"one": 1, "two": 2}
>>> dict_numbers.values()
dict_values([1, 2])
```
```

---

```markdown
# Dictionaries - Operations

- **All values** can be retrieved using the method `values()`.

  - **Syntax:** `dictionary.values()`

  - **Example:**
    ```python
    dict_numbers = {"one": 1, "two": 2}
    dict_numbers.values()
    # Output: dict_values([1, 2])
    ```

- **All keys** can be retrieved using the method `keys()`.

  - **Syntax:** `dictionary.keys()`

  - **Example:**
    ```python
    dict_numbers = {"one": 1, "two": 2}
    dict_numbers.keys()
    # Output: dict_keys(['one', 'two'])
    ```
```

---

```markdown
# Dictionaries - Operations

→ **All key, values** can be retrieved, using the method `items()`

## Syntax:
```python
dictionary.items()
```

## Example:
```python
>>> dict_numbers = {"one": 1, "two": 2}
>>> dict_numbers.items()
dict_items([('one', 1), ('two', 2)])
```
```

---

```markdown
## Dictionaries - Operations

- **Keys** from **key-value pair elements** cannot be directly accessed one by one.
```

---

```markdown
# Dictionaries - Operations

- **Keys** from **key-value pair elements** cannot be directly one by one accessed.

- **Calculate length** using function `len`.

### Example:

```python
>>> dict_numbers = {"one" : 1, "two" : 2, "zero" : 0}
>>> len(my_dict)
3
```
```

---

```markdown
# Dictionaries - Operations

- **Keys** from key-value pair elements cannot be directly one by one accessed.

- **Calculate length** using function `len`.

  **Example:**

  ```python
  dict_numbers = {"one": 1, "two": 2, "zero": 0}
  len(my_dict)
  # Output: 3
  ```

- **Check if a key** is present in the dictionary using operator `in`/`not in`.

  **Example:**

  ```python
  dict_numbers = {"one": 1, "two": 2, "zero": 0}
  "three" in dict_numbers
  # Output: False
  "three" not in dict_numbers
  # Output: True
  ```
```

---

```markdown
# Dictionaries - Operations

- **Add** or modify a **key-value pair element** by accessing the value and creating or reassigning it.

## Core Concepts:

### Key-Value Pair
- In a dictionary, data is stored as a collection of key-value pairs.
- Each key is unique, and each key is associated with a value.

### Operations on Dictionaries

#### Adding a Key-Value Pair
- To add a new key-value pair, assign a value to a new key:
  ```python
  my_dict['new_key'] = 'new_value'
  ```

#### Modifying a Key-Value Pair
- To modify an existing key’s value, simply assign a new value to the key:
  ```python
  my_dict['existing_key'] = 'modified_value'
  ```

### Considerations:
- If the key does not already exist in the dictionary, the operation will add the key and the value.
- If the key exists, the operation will update the value associated with the key.

By efficiently adding or modifying the key-value pairs, dictionaries allow for dynamic and flexible data management.
```

---

```markdown
# Dictionaries - Operations

- **Add or Modify a Key-Value Pair Element**: Access the value to create or reassign it.

## Syntax

```plaintext
dict[key] = new_value
```

### Example

```python
>>> dict_numbers = {"one" : 1, "two" : 2, "zero" : 0}
>>> dict_numbers["three"] = 3
>>> dict_numbers
{'one': 1, 'two': 2, 'zero': 0, 'three': 3}
```

- **Initial Dictionary**: `{"one" : 1, "two" : 2, "zero" : 0}`
- **Adding a New Element**: Add `"three": 3` to `dict_numbers`.
- **Resulting Dictionary**: `{'one': 1, 'two': 2, 'zero': 0, 'three': 3}`
```

---

```markdown
# Dictionaries - Operations

**Add** or modify a **key-value pair element** by accessing the value and creating or reassigning it.

## Syntax
```python
dict[key] = new_value
```

### Example 1
```python
dict_numbers = {"one" : 1, "two" : 2, "zero" : 0}
dict_numbers["three"] = 3
dict_numbers
```
Output:
```python
{'one': 1, 'two': 2, 'zero': 0, 'three': 3}
```

### Example 2
```python
dict_numbers = {"one" : 1, "two" : 2, "zero" : 0}
dict_numbers["one"] = "uno"
dict_numbers
```
Output:
```python
{'one': 'uno', 'two': 2, 'zero': 0}
```
```

---

```markdown
# Dictionaries - Operations

### Concatenate Two Dictionaries

- To concatenate two dictionaries, use the `update` method.

#### Syntax

```python
dict1.update(dict2)
```

- **Explanation**: The `update` method adds the key-value pairs from `dict2` into `dict1`. If both dictionaries have the same key, the value in `dict1` will be updated with the value from `dict2`.

- **Example**:

  ```python
  dict1 = {'a': 1, 'b': 2}
  dict2 = {'b': 3, 'c': 4}
  
  dict1.update(dict2)
  
  # Resulting dict1: {'a': 1, 'b': 3, 'c': 4}
  ```

- **Key Points**:
  - The `update` method modifies `dict1` in place and does not return a new dictionary.
  - This operation is efficient for merging dictionaries.
```

---

```markdown
# Dictionaries - Operations

### Concatenate two dictionaries using the `update` method:

**Syntax**: 
```python
dict1.update(dict2)
```

**Example**:

```python
>>> dict1_numbers = {"one" : 1, "two" : 2, "zero" : 0}
>>> dict2_numbers = {"three" : 3}
>>> dict1_numbers.update(dict2_numbers)
>>> dict1_numbers
{'one': 1, 'two': 2, 'zero': 0, 'three': 3}
```

- **Explanation**: 
  - The `update` method adds the key-value pairs from `dict2_numbers` to `dict1_numbers`.
  - After the update, `dict1_numbers` contains all the key-value pairs from both dictionaries.
```

---

```markdown
## Dictionaries - Operations

- **Eliminate a key-value pair element** through the key, using the `pop` method or the `del` operator.

### Key Concepts:

- **Elimination of Key-Value Pairs**: 
  - You can remove key-value pairs from a dictionary in Python using two main methods: `pop` and `del`.

### Methods to Eliminate:

1. **Using `pop`**:
   - `pop` method allows you to remove a key-value pair by specifying the key.
   - It returns the value associated with the key that is removed.

   **Example**:
   ```python
   my_dict = {'a': 1, 'b': 2, 'c': 3}
   value = my_dict.pop('b')  # removes the key 'b' and returns 2
   ```

2. **Using `del`**:
   - `del` operator allows you to delete a key-value pair by specifying the key.
   - It doesn't return the value. Just deletes the entry.

   **Example**:
   ```python
   my_dict = {'a': 1, 'b': 2, 'c': 3}
   del my_dict['b']  # removes the key 'b'
   ```
```

---

```markdown
## Dictionaries - Operations

- **Eliminate a key-value pair element** through the key, using the `pop` method or the `del` operator.

### The `pop` Method
- The `pop` method **returns the value** of the key-value pair element eliminated.

**Syntax:**
```python
value_eliminated = dict.pop(key)
```

**Example:**
```python
dict1_numbers = {"one": 1, "two": 2, "zero": 0}
dict1_numbers.pop("zero")
# Output: 0
dict1_numbers
# Output: {'one': 1, 'two': 2}
```
```

---

```markdown
# Dictionaries - Operations

### Eliminate a key-value pair element through the key, using the `pop` method or the `del` operator

- **The `pop` method** returns the value of the key-value pair element eliminated  
  **Syntax**: `value_eliminated = dict.pop(key)`

  **Example**:  
  ```python
  dict1_numbers = {"one": 1, "two": 2, "zero": 0}
  dict1_numbers.pop("zero")
  ```
  - Returns: `0`
  - After operation, `dict1_numbers`: `{'one': 1, 'two': 2}`

- **The `del` operator** eliminates the element  
  **Syntax**: `del dict[key]`

  **Example**:  
  ```python
  dict1_numbers = {"one": 1, "two": 2, "zero": 0}
  del dict1_numbers["zero"]
  ```
  - After operation, `dict1_numbers`: `{'one': 1, 'two': 2}`
```

---

```markdown
# Dictionaries - Operations

## Traverse Dictionaries

### Iterating Through the Values

- **Method**: `values`

#### Syntax

```python
for value in dictionary.values():
    # use value
```

- This syntax is used to iterate over all values in a dictionary.
- The `values()` method returns a view object that displays a list of all the values in the dictionary.

**Example:**

Given a dictionary:

```python
my_dict = {'a': 1, 'b': 2, 'c': 3}
```

You can iterate through its values:

```python
for value in my_dict.values():
    print(value)
```

Output:
```
1
2
3
```

- This loop will print each value in the dictionary one by one.
```

---

```markdown
# Dictionaries - Operations

## Traverse Dictionaries

### Iterating through the values using the method `values`

- **Syntax**: 
  ```python
  for value in dictionary.values():
      # use value
  ```

#### Example:
```python
dict1 = {"one": 1, "two": 2}
for value in dict1.values():
    print(value)
```

- This example demonstrates how to iterate over the values in a dictionary using a `for` loop.
- `dict1` is defined with keys `"one"` and `"two"` and their corresponding values `1` and `2`.
- The loop iterates through each value provided by `dict1.values()`, printing each value.
```

---

```markdown
# Dictionaries - Operations

### Traverse Dictionaries

- **Iterating through the values** using the method `values`

  **Syntax:**
  ```python
  for value in dictionary.values():
      # use value
  ```

  **Example:**
  ```python
  dict1 = {"one" : 1, "two" : 2}
  for value in dict1.values():
      print(value)
  ```

- **Iterating through the keys**

  **Syntax:**
  ```python
  for key in dictionary:
      # use key
  ```
```

---

```markdown
# Dictionaries - Operations

## Traverse dictionaries

### Iterating through the **values** using the method `values`

- **Syntax:** 
  ```python
  for value in dictionary.values():
      # use value
  ```

- **Example:**

  ```python
  dict1 = {"one": 1, "two": 2}
  for value in dict1.values():
      print(value)
  ```

### Iterating through the **keys**

- **Syntax:**
  ```python
  for key in dictionary:
      # use key
  ```

- **Example:**

  ```python
  dict1 = {"one": 1, "two": 2}
  for key in dict1:
      print(key)
  ```
```

---

```markdown
## Dictionaries - Example

**Exercise:** Create a Python program that 

1. **Creates an empty dictionary** called `translator`.
2. **Adds key-value pairs** for three words, using English spellings as keys and their Spanish translations as values.
3. **Prompts the user** to input a word in English. Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).
4. **Checks if the input exists** as a key in the dictionary.
5. **If the key exists, returns the Spanish translation**. Otherwise, it displays a message indicating that the entry is not in the dictionary.
```

---

```markdown
# Dictionaries - Example

**Exercise:** Create a Python program that:

1. **Creates an empty dictionary** called `translator`.
2. **Adds key-value pairs** for three words, using English spellings as keys and their Spanish translations as values.
3. **Prompts the user** to input a word in English. Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).
4. **Checks** if the input exists as a key in the dictionary.
5. **If the key exists,** returns the Spanish translation. Otherwise, it displays a message indicating that the entry is not in the dictionary.

---

### Step 1:

```python
translator = {}
```

- This line of code initializes an **empty dictionary** named `translator`.
- Dictionaries in Python are used to store **key-value pairs**.
- In this exercise, English words will be used as **keys**, and their Spanish translations will be the **values**.
```

---

```markdown
# Dictionaries - Example

### Exercise: Create a Python program that:

1. **Creates an empty dictionary** called `translator`.

2. **Adds key-value pairs** for three words, using English spellings as keys and their Spanish translations as values.

   ```python
   translator = {}
   translator["house"] = "casa"
   translator["tree"] = "arbol"
   translator["class"] = "clase"
   ```

3. **Prompts the user to input a word** in English. Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).

4. **Checks if the input exists** as a key in the dictionary.

5. **If the key exists**, returns the Spanish translation. Otherwise, it displays a message indicating that the entry is not in the dictionary.
```

---

```markdown
# Dictionaries - Example

### Exercise: 
Create a Python program that:

1. **Creates an empty dictionary** called `translator`.
2. **Adds key-value pairs** for three words, using English spellings as keys and their Spanish translations as values.
3. **Prompts the user** to input a word in English. 
   - Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).
4. **Checks** if the input exists as a key in the dictionary.
5. **If the key exists**, returns the Spanish translation. 
   - Otherwise, it displays a message indicating that the entry is not in the dictionary.

### Python Code Example

```python
translator = {}
translator["house"] = "casa"
translator["tree"] = "arbol"
translator["class"] = "clase"

user_word = input("Enter the English spelling of a word: ")
user_word = user_word.lower()
```

- The `translator` dictionary is initialized as empty and populated with key-value pairs representing English and Spanish translations.
- Input from the user is taken and converted to lowercase to ensure case-insensitivity.
- The code snippet provides the foundation for a simple English to Spanish dictionary lookup program.
```

---

```markdown
# Dictionaries - Example

### Exercise: Create a Python program that

1. **Creates an empty dictionary called `translator`.**
2. **Adds key-value pairs for three words,** using English spellings as keys and their Spanish translations as values.
3. **Prompts the user to input a word in English.** Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).
4. **Checks if the input exists as a key in the dictionary.**
5. **If the key exists, returns the Spanish translation.** Otherwise, it displays a message indicating that the entry is not in the dictionary.

### Code Example

```python
translator = {}
translator["house"] = "casa"
translator["tree"] = "arbol"
translator["class"] = "clase"

user_word = input("Enter the English spelling of a word: ")
user_word = user_word.lower()

if user_word in translator:
    print(translator[user_word])
else:
    print("The word is not in the dictionary.")
```

### Key Points

- **Dictionary Creation:** 
  - Initialized an empty dictionary.
  - `translator = {}`

- **Adding Key-Value Pairs:**
  - English word is the key, and Spanish translation is the value.

- **User Input Processing:**
  - Converts user input to lowercase to ensure case insensitivity.

- **Dictionary Lookup:**
  - Checks if the user-inputted word exists in the dictionary keys.

- **Conditional Output:**
  - Outputs the translation if found.
  - Displays an informative message if not found.
```

---

```markdown
# Dictionaries - Example

**Exercise**: Create a Python program that:

1. **Creates an empty dictionary** called `translator`.
2. **Adds key-value pairs** for three words, using English spellings as keys and their Spanish translations as values.
3. **Prompts the user to input a word** in English. Adjust the input to match the case of the keys in the dictionary (e.g., convert to lowercase or uppercase as needed).
4. **Checks** if the input exists as a key in the dictionary.
5. **If the key exists**, returns the Spanish translation. Otherwise, a message is displayed indicating that the entry is not in the dictionary.

```python
translator = {}
translator["house"] = "casa"
translator["tree"] = "arbol"
translator["class"] = "clase"

user_word = input("Enter the English spelling of a word: ")
user_word = user_word.lower()

if user_word in translator:
    print(f"The Spanish translation of {user_word} is {translator[user_word]}")
else:
    print(f"The entry {user_word} is not in the dictionary")
```

### Key Concepts:

- **Dictionaries** in Python are collections that store data in key-value pairs. 
- **Adding entries** to a dictionary can be done using assignment: `dictionary[key] = value`.
- **User Input** can be processed by prompting and using functions like `input()` and string methods such as `lower()` to ensure case consistency.
- **Conditional Statements** (`if`-`else`) allow you to check for the presence of a key and execute corresponding blocks of code.

### Explanation:

- The dictionary `translator` stores English words as keys and their Spanish equivalents as values.
- User input is converted to lowercase to standardize matching with keys.
- The program checks for the existence of the input word in the dictionary:
  - If found, it prints the translation.
  - If not found, it notifies the user of the absence.
```

---

```markdown
# Dictionaries - Example

**Exercise:** Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

1. **Modifies the values** of the dictionary elements to translate from English to another language of your choice.
2. **Prints the dictionary** using the following format (encapsulate the printing logic in a function).

   ```
   *** Dictionary English -> Catalan ***
   house -> casa
   tree -> arbre
   class -> classe
   ```

3. **Adds an entry** for the word "day".
4. **Remove any entry** from the dictionary.
5. At the end of the program, **print the updated dictionary**.
```

---

```markdown
## Dictionaries - Example

**Exercise:** Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

![Code snippet showing dictionary initialization](image)

### Dictionary Initialization

- **Code Snippet:**

  ```python
  translator = {"house": "casa", "tree": "arbol", "class": "clase"}
  ```

### Key Concepts

- **Dictionaries in Python:**
  - A dictionary is a collection of key-value pairs.
  - Keys are unique within a dictionary while values can be duplicates.
  - Dictionaries are defined using curly braces `{}` with keys and values separated by a colon `:`.

### Explanation

- The `translator` dictionary shows a simple key-value structure:
  - The key "house" is associated with the value "casa".
  - The key "tree" is associated with the value "arbol".
  - The key "class" is associated with the value "clase".
- This can be used in a Python program to translate English words to Spanish.
```

---

```markdown
## Dictionaries - Example

### Exercise:
Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

1. **Modifies the values** of the dictionary elements to translate from English to another language of your choice.

#### Example Code:
```python
translator = {"house": "casa", "tree": "arbol", "class": "clase"}

translator["tree"] = "arbre"
translator["class"] = "classe"
```

- **Dictionary Initialization**: A dictionary `translator` is initialized with English words as keys and corresponding words in another language as the values.

- **Modifying Dictionary Values**: The code snippet demonstrates how to update the values of specific keys in the dictionary to translate words into a different language.

  - `translator["tree"] = "arbre"` updates the value for the key `"tree"`.
  - `translator["class"] = "classe"` updates the value for the key `"class"`.
```

---

```markdown
## Dictionaries - Example

**Exercise:** Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

2. Prints the dictionary using the specified format (encapsulate the printing logic in a function).

```python
def print_translator(dictionary):
    print("*** Dictionary English -> Catalan ***")
    for keys in dictionary:
        print(f"{keys} -> {dictionary[keys]}")

translator = {"house": "casa", "tree": "arbol", "class": "clase"}

translator["tree"] = "arbre"
translator["class"] = "classe"

print_translator(translator)
```

### Explanation:

- **Function Definition:**
  - The function `print_translator` is defined to take one parameter, `dictionary`.
  - It prints a header message indicating the nature of the dictionary (English to Catalan).

- **Dictionary Iteration:**
  - Uses a `for` loop to iterate over the keys of the provided dictionary.
  - For each key, it prints the key and its corresponding value in the dictionary.

- **Dictionary Initialization:**
  - A dictionary `translator` is initialized with English words as keys and Spanish words as initial values.

- **Dictionary Modification:**
  - The values for the keys `"tree"` and `"class"` are updated to their Catalan equivalents.

- **Function Call:**
  - `print_translator(translator)` is called to print the updated dictionary.
```

---

```markdown
# Dictionaries - Example

**Exercise:** Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

1. **Adds an entry for the word "day".**

## Code Example

```python
def print_translator(dictionary):
    print("*** Dictionary English -> Catalan ***")
    for keys in dictionary:
        print(f"{keys} -> {dictionary[keys]}")

translator = {"house": "casa", "tree": "arbre", "class": "classe"}

translator["tree"] = "arbre"
translator["class"] = "classe"

print_translator(translator)

translator["day"] = "dia"
```

### Explanation

- **`dictionary` Initialization:**
  - A dictionary named `translator` is initialized with key-value pairs.

- **Function `print_translator`:**
  - Prints a header indicating the dictionary translates English to Catalan.
  - Iterates over each key-value pair in the dictionary and prints them.

- **Update dictionary:**
  - Key `"tree"` is explicitly set to `"arbre"`.
  - Key `"class"` is set to `"classe"`.

- **Add New Entry:**
  - Adds a new entry `"day"` with the translation `"dia"`.

### Concepts

- **Dictionary:**
  - A data type in Python for storing key-value pairs.
  - Allows for efficient retrieval and update of values based on keys.

- **Key-Value Pair:**
  - A mapping of a unique key to a specific value.

- **Function Definition:**
  - Encapsulates code to perform reusable functionality using the `def` keyword.

- **Iteration Over Dictionaries:**
  - Using a `for` loop to access and manipulate the key-value pairs.
```

---

```markdown
# Dictionaries - Example

### Exercise:
Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

4. **Remove any entry from the dictionary.**

```python
def print_translator(dictionary):
    print("*** Dictionary English -> Catalan ***")
    for keys in dictionary:
        print(f"{keys} -> {dictionary[keys]}")

translator = {"house": "casa", "tree": "arbre", "class": "clase"}

translator["tree"] = "arbre"
translator["class"] = "classe"

print_translator(translator)

translator["day"] = "dia"

translator.pop("house")
```

### Explanation:

- **Dictionary Initialization**: 
  - The `translator` dictionary is initialized with key-value pairs where English words are keys, and their Catalan translations are values.

- **Modifying and Adding Entries**:
  - Existing entries can be modified, e.g., `translator["class"] = "classe"`.
  - New entries can be added, e.g., `translator["day"] = "dia"`.

- **Removing Entries**:
  - Entries can be removed using the `pop()` method, e.g., `translator.pop("house")`.

- **Printing Dictionary Entries**:
  - The `print_translator` function loops through the dictionary, displaying each key-value pair.

### Key Points:
- **Dictionaries**: A data structure in Python for storing unordered collections of key-value pairs.
- **`pop()` Method**: Used to remove a specified key-value pair from the dictionary.
- **Looping Through Dictionaries**: You can loop through keys in a dictionary to access and print values.

```
```

---

```markdown
# Dictionaries - Example

**Exercise:** Initialize a dictionary with the same elements as in the previous exercise, then create a new Python program that:

5. At the end of the program, print the updated dictionary.

```python
def print_translator(dictionary):
    print("*** Dictionary English -> Catalan ***")
    for keys in dictionary:
        print(f"{keys} -> {dictionary[keys]}")

translator = {"house": "casa", "tree": "arbre", "class": "clase"}
translator["tree"] = "arbre"
translator["class"] = "classe"

print_translator(translator)

translator["day"] = "dia"
translator.pop("house")

print_translator(translator)
```
```
```
- **Function `print_translator(dictionary)`:**
  - Prints a header indicating the translation direction (English -> Catalan).
  - Iterates over the dictionary, printing each key and its corresponding value.

- **Dictionary Initialization:**
  - A dictionary `translator` is initialized with English words as keys and their Catalan translations as values.

- **Modifications:**
  - The translation for "tree" is updated to "arbre".
  - The translation for "class" is updated to "classe".

- **Additions and Deletions:**
  - A new translation ("day" -> "dia") is added to the dictionary.
  - The entry for "house" is removed using the `pop` method.

- **Output:**
  - The function `print_translator` is called before and after the dictionary modifications to display the changes.
```
```

---

```markdown
# Introduction to Algorithmics on Data Structures

---

### Core Concepts and Explanations

- **Algorithmics**: The study of algorithms, which are step-by-step procedures or formulas for solving a problem.
  
- **Data Structures**: Ways of organizing and storing data so that they can be accessed and modified efficiently.

---

### Definitions

- **Algorithm**: A finite sequence of well-defined instructions, typically to solve a class of problems or to perform a computation.

- **Complexity**: A measure of the amount of resources, such as time and space, that an algorithm uses relative to the input size.

---

### Key Topics

1. **Types of Data Structures**:
   
   - **Arrays**: A collection of items stored at contiguous memory locations.
   
   - **Linked Lists**: A sequence of elements in which each element points to the next.
   
   - **Stacks**: Data structures that follow LIFO (Last In First Out) principle.
   
   - **Queues**: Data structures that follow FIFO (First In First Out) principle.
   
   - **Trees**: Hierarchical data structures with a root element and sub-elements as children.

   - **Graphs**: Collections of nodes connected by edges.

2. **Algorithm Analysis**: Understanding the efficiency of algorithms. Analyzing time complexity (how the running time of an algorithm scales with input size) and space complexity (how the memory usage of an algorithm scales with input size).

---

### Formulas and Their Meaning

- **Big O Notation**: Describes the upper limit of the time complexity for an algorithm as a function of the input size \( n \). 
  - Example: Insertion Sort has a worst-case time complexity of \( O(n^2) \).

- **Space Complexity**: The total space or memory taken by the algorithm including the space of input values.
  - Formula: \( S(n) = input \ space + auxiliary \ space \)

---

### Examples

- **Sorting Algorithms**:
  - **Bubble Sort**: Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.
  
  - **Merge Sort**: Divides the array into equal halves and then combines them in a sorted manner.

- **Search Algorithms**:
  - **Binary Search**: Searches a sorted array by repeatedly dividing the search interval in half.

---

### Key Arguments or Reasoning

- **Efficiency**: The choice of data structures and algorithms determine the efficiency of a program in terms of runtime and memory usage.
  
- **Scalability**: Understanding and analyzing algorithms ensures they can handle large inputs effectively.

---

### Detailed Descriptions of Graphs, Charts, or Diagrams

- **Tree Diagram Example**: Depicts hierarchical data, showing a parent node and connected child nodes, useful for representing structures like family trees, organizational structures, etc.

- **Graph Example**: Shows interconnected nodes (vertices) and lines (edges) that help in understanding networks like social networks or transportation systems.

---
```

---

```markdown
## Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).
```

---

```markdown
# Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).

- Focuses on **time** and **space complexity** to evaluate **algorithm performance**.
  - **Time complexity**: How fast they run.
  - **Space complexity**: How much memory they use.
```

---

```markdown
## Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).

- Focuses on **time and space complexity** to evaluate **algorithm performance**.
  - **Time complexity**: how fast they run.
  - **Space complexity**: how much memory they use.

**Data structures** organize data.
```

---

```markdown
# Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).

- Focuses on **time and space complexity** to evaluate **algorithm performance**.
  - **Time complexity**: how fast they run.
  - **Space complexity**: how much memory they use.

**Data structures** organize data.

- They define how data is stored, accessed and manipulated in memory RAM.
  - **Ex**: A list stores elements in contiguous memory locations.
```

---

```markdown
# Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).

- Focuses on **time and space complexity** to evaluate **algorithm performance**.
  - **Time complexity**: how fast they run.
  - **Space complexity**: how much memory they use.

**Data structures** organize data.

- They define how data is stored, accessed, and manipulated in memory RAM.
  - **Example**: A list stores elements in contiguous memory locations.

**Algorithms** manipulate data structures.
```

---

```markdown
# Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing algorithms (step-by-step procedures for solving conceptual problems).

- Focuses on **time** and **space complexity** to evaluate algorithm performance.
  - **Time complexity**: how fast they run.
  - **Space complexity**: how much memory they use.

---

**Data structures** organize data.

- They define how data is stored, accessed, and manipulated in memory RAM.
  - *Ex: A list* stores elements in contiguous memory locations.

---

**Algorithms** manipulate data structures.

- The layout of data influences the algorithm's speed and memory usage.
```

---

```markdown
## Introduction to Algorithmics on Data Structures

**Algorithmics** is the study of designing and analyzing **algorithms** (step-by-step procedures for solving conceptual problems).

- Focuses on **time and space complexity** to evaluate **algorithm performance**.
  - **Time complexity**: how fast they run.
  - **Space complexity**: how much memory they use.

**Data structures** organize data.

- They define how data is stored, accessed, and manipulated in memory RAM.
  - **Ex**: A list stores elements in contiguous memory locations.

**Algorithms** manipulate data structures.

- The layout of data influences the algorithm’s speed and memory usage.

> The goal is to choose the **right combination of data structures and algorithms** to solve problems as **efficiently** as possible, in terms of both **time and space**.
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- It measures how much time (time complexity) and how much memory (space complexity) the algorithm requires as the input increases.
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- It measures how much time (time complexity) and how much memory (space complexity) the algorithm requires as the input increases.

- Algorithms with lower complexity are more **efficient**, especially when dealing with large datasets.
```

---

```markdown
## Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- It measures how much time (**time complexity**) and how much memory (**space complexity**) the algorithm requires as the input increases.
  
- Algorithms with lower complexity are more **efficient**, especially when dealing with large datasets.
  
- **Scalable** algorithms work well not just for small inputs but for large-scale problems.
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- **Time Complexity:** Measures how much time the algorithm requires as the input increases.
- **Space Complexity:** Measures how much memory the algorithm requires as the input increases.

### Key Concepts

- **Efficient Algorithms:** 
  - Algorithms with lower complexity are more efficient, especially when dealing with large datasets.

- **Scalable Algorithms:** 
  - These algorithms work well not just for small inputs but also for large-scale problems.

### Importance

- Understanding complexity helps us choose the right algorithm and data structure for the task.
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- **Time Complexity:** Measures how much time the algorithm requires as the input increases.
- **Space Complexity:** Measures how much memory the algorithm requires as the input increases.

### Key Points:

- **Efficiency:** Algorithms with lower complexity are more efficient, especially when dealing with large datasets.
- **Scalability:** Scalable algorithms work well not just for small inputs but for large-scale problems.

> Understanding complexity helps us choose the right algorithm and data structure for the task.

## Types of Complexity:
- (Further details to be explored in subsequent sections)
```

---

```markdown
# Complexity

**Complexity** refers to how the **performance** of an algorithm changes as the **size of the inputs** grows.

- It measures how much time (**time complexity**) and how much memory (**space complexity**) the algorithm requires as the input increases.
- Algorithms with lower complexity are more **efficient**, especially when dealing with large datasets.
- **Scalable** algorithms work well not just for small inputs but for large-scale problems.

➡️ Understanding complexity helps us choose the right algorithm and data structure for the task.

## Types of Complexity:

- **Time Complexity**: How the execution **time** of an algorithm increases as the size of the input grows. Measured in terms of **input size n**.

- **Space Complexity**: How much **memory** an algorithm uses as the size of the input grows. Measured in terms of **input size n**.
```

---

```markdown
# Complexity

## Notation of Complexity:

- **In terms of input size n.**

- **Big-O Notation**:
  - Used to describe the upper bound of an algorithm's complexity.
  - Focuses on the worst-case scenario.
  - Ignores constant factors and lower-order terms.
  - Provides a high-level estimate of efficiency.
```

---

```markdown
# Complexity

## Notation of Complexity:

- **In terms of input size n.**

- **Big-O Notation**: 
  - Used to describe the upper bound of an algorithm's complexity, focusing on the worst-case scenario.
  - Ignores constant factors and lower-order terms, providing a high-level estimate of efficiency.

### Example:
- **O(n) time complexity** means that in the worst case, the algorithm will take a time proportional to the size of the input n.
```

---

```markdown
# Complexity

## Notation of Complexity:

- In terms of **input size n**.
- We use the **Big-O Notation**: 
  - Used to describe the upper bound of an algorithm's complexity, focusing on the worst-case scenario.
  - Ignores constant factors and lower-order terms, **providing a high-level estimate of efficiency**.

### Example: O(n) Time Complexity

- O(n) means that in the worst case, the algorithm will take a time proportional to the size of the input n.

```python
for i in range(n):
    print(i)
```

- The loop runs n times: once for each value of i from 0 to n - 1.
- Each iteration does a constant amount of work: `print(i)`, which is **O(1)**.

  - **The total time grows linearly with n**.
```

---

```markdown
# Complexity

## Notation of Complexity
- **In terms of input size n.**
- We use the **Big-O Notation**: describes the upper bound of an algorithm's complexity, focusing on the worst-case scenario. It ignores constant factors and lower-order terms, providing a high-level estimate of efficiency.

### Example: O(n) Time Complexity
- **O(n)** time complexity means that in the worst case, the algorithm will take a time proportional to the size of the input *n*.

```python
for i in range(n):
    print(i)
```

- **The loop runs n times**: once for each value of *i* from 0 to n - 1.
- **Each iteration does a constant amount of work**: `print(i)`, which is **O(1)**
  - The total time grows linearly with n.

**Time Complexity O(n)**: In the worst case, if n doubles, the number of loop iterations (and the running time) also doubles.
```

---

```markdown
# Common Time Complexities

## O(1): Constant time
- **Description**: The algorithm takes the same time regardless of the size of the input.
- **Example**:
  ```python
  my_list[0]
  ```

## O(n): Linear time
- **Description**: The algorithm takes time proportional to the size of the input.
- **Example**:
  ```python
  for elem in my_list:
      print(elem)
  ```

## O(log n): Logarithmic time
- **Description**: The algorithm's time grows logarithmically with the input size. Efficient for large datasets.

## O(n²): Quadratic time
- **Description**: The algorithm's time grows quadratically with the input size. Inefficient for large datasets.
- **Example**:
  ```python
  for i in range(len(my_list)):
      for j in range(len(my_list)):
          print(i, j)
  ```
```

---

```markdown
## Space Complexity

**Space Complexity:**

- Measures the amount of memory the algorithm uses relative to the input size.
- Consider both the input data and the temporary space used during execution.
```

---

```markdown
## Space Complexity

### Space Complexity:
- Measures the amount of memory the algorithm uses relative to the input size.
- Consider both the input data and the temporary space used during execution.

### Examples:

- **List Operations**:
  - Creating a list of size n requires \( O(n) \) space.

- **Dictionary Operations**:
  - Storing n key-value pairs in a dictionary requires \( O(n) \) space.
```

---

```markdown
# Space Complexity

## Space Complexity:
- Measures the amount of memory the algorithm uses relative to the input size.
- Consider both the input data and the temporary space used during execution.

## Example:

- **List Operations:** Creating a list of size n requires `O(n)` space.

- **Dictionary Operations:** Storing n key-value pairs in a dictionary requires `O(n)` space.

  The dictionary requires n units of space for keys and another n units for values, why not expressing space complexity as `O(2n)`?

  - In Big O notation, constant factors are ignored, so `O(2n)` simplifies to `O(n)`.
```

---

```markdown
# Space Complexity

**Space Complexity:**

- Measures the amount of memory the algorithm uses relative to the input size.
- Consider both the input data and the temporary space used during execution.

**Ex:**

- **List Operations:** Creating a list of size n requires **O(n)** space.
- **Dictionary Operations:** Storing n key-value pairs in a dictionary requires **O(n)** space.

  The dictionary requires n units of space for keys and another n units for values, why not expressing space complexity as **O(2n)**?

  - **O(2n)** implies that the space required grows at twice the rate of n, but in Big-O, we only care about the **growth rate relative to n**.
```

---

```markdown
## Time and Space Complexity in Data Structures

### List operations:

#### Access by index:
- **Time:** O(1) 
  - *Constant time* (direct access to elements).
- **Space:** O(1) 
  - *Constant space* (no extra memory needed).

#### Append:
- **Time:** O(1) 
  - *Constant time* for adding an element to the end.
- **Space:** O(1) 
  - *Constant space* (only the new element is added).

#### Search (linear):
- **Time:** O(n) 
  - *Linear time* (we need to look through all elements).
- **Space:** O(1) 
  - *Constant space* (searching doesn’t require extra memory).
```

---

```markdown
# Time and Space Complexity in Data Structures

## Set operations:

### Union:
- **Time Complexity**: O(n + m) Linear time (union of two sets).
  - This indicates that the time taken to perform the union operation depends on the combined size of the two sets.
- **Space Complexity**: O(n + m) Linear space (requires space for both sets).
  - This means that performing the union operation will require space proportional to the combined size of the two sets.

### Intersection:
- **Time Complexity**: O(min(n, m)) Linear time depending on the smaller set.
  - The time taken to find the intersection is linear relative to the size of the smaller set, optimizing the operation by focusing on fewer elements.
- **Space Complexity**: O(min(n, m)) Linear space for storing the intersection.
  - The space required will depend on the size of the smaller set, as the intersection cannot contain more elements than the smaller set.
```

---

```markdown
## Time and Space Complexity in Data Structures

### Dictionary Operations:

- **Insertion:**
  - **Time:** O(n + m) Linear time (union of two sets).
  - **Space:** O(n + m) Linear space (requires space for both sets).

- **Search:**
  - **Time:** O(1) Average case (lookup).
  - **Space:** O(1) Constant space (searching does not require extra space).

- **Deletion:**
  - **Time:** O(1) Average case (hash table).
  - **Space:** O(1) Constant space (removal doesn’t require additional space).
```

---

```markdown
## Algorithmics on Data Structures

- **Algorithms** are step-by-step procedures for solving problems.
- **Data structures** are methods for organizing and storing data.
- Together, they form the backbone of **efficient programming**.
```

---

```markdown
# Algorithmics on Data Structures

**Algorithms** are step-by-step procedures for solving problems, while **data structures** are methods for organizing and storing data → Together, they form the backbone of **efficient programming**.

Understanding **time and space complexity** helps assess the **efficiency of algorithms**, especially when handling large datasets. → Choosing the right algorithms and the right data structures can significantly impact performance and resource usage.
```

---

```markdown
# Algorithmics on Data Structures

**Algorithms** are step-by-step procedures for solving problems, while **data structures** are methods for organizing and storing data. Together, they form the backbone of **efficient programming**.

- **Understanding time and space complexity** helps assess the efficiency of algorithms, especially when handling large datasets.
  - Choosing the right algorithms and the right data structures can significantly impact performance and resource usage.

- **Algorithmic efficiency** drives applications in fields like AI, machine learning, databases, networking, and software development.
```

---

```markdown
# Study Notes for Assignment 8

## Key Message
You are even more ready for Assignment 8.

## Core Concepts and Explanations

### Preparedness
- Emphasizes readiness for the upcoming task or assignment.
- Confidence and preparation are key elements.

## Example
- Application in real-life scenarios or case studies can enhance understanding and preparedness.

## Motivational Insight
- "Do Good. Do Better." 
  - Suggests continuous improvement and striving for excellence in assignments and tasks.
```

---

```markdown
## Questions?

---

### Key Concepts:

1. **Core Concepts and Explanations**
   - This slide is designed to open the floor to questions, ensuring the audience can clarify any doubts or seek further information on the topic presented.

2. **Definitions**
   - A **Question** is a sentence formulated to elicit information.

3. **Formulas and Their Meaning**
   - Not applicable.

4. **Examples**
   - **Example Question:** "How does this theory apply in practical scenarios?"
   - **Example Answer:** "In practical scenarios, this theory guides decision-making by providing a structured approach to evaluate options."

5. **Key Arguments or Reasoning**
   - Encouraging questions promotes engagement and deeper understanding of the topic.

6. **Detailed Descriptions of Graphs, Charts, or Diagrams**
   - Not applicable in this slide.

---

### Additional Information:

- **Motto:** 
  - "Do Good. Do Better."
  
  This motto emphasizes the importance of striving for continuous improvement and ethical conduct.
```
