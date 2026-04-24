# S18-FilesIO

```markdown
# Files Input/Output

## Computing Foundations 2025-2026

### Core Concepts and Explanations

- **File Input/Output Basics**
  - Understanding how data is read from and written to files in various formats.
  - Importance of file management within computing systems.

- **Types of Files**
  - **Text Files:** Store data in plain text format, easily readable by humans.
  - **Binary Files:** Store data in a format not directly readable by humans but more efficient for machine processing.

- **File Operations**
  - **Reading:** Extracting data from a file.
  - **Writing:** Adding or replacing data in a file.
  - **Appending:** Adding data to the end of a file without altering existing content.
  - **Closing:** Properly terminating access to a file to ensure data integrity and resource management.

### Definitions

- **File Descriptor:** An integer that uniquely identifies an open file in an operating system.
- **Buffering:** A method to temporarily store data while transferring between a program and a file, improving efficiency.

### Formulas and Their Meaning

- No specific formulas are typically associated with file I/O operations.
- Focus is instead on function syntax used in programming languages for performing I/O operations (e.g., `read()`, `write()`, `open()`).

### Examples

- **Python Example: Reading a File**
  ```python
  with open('example.txt', 'r') as file:
      data = file.read()
      print(data)
  ```

- **Python Example: Writing to a File**
  ```python
  with open('example.txt', 'w') as file:
      file.write("Hello, World!")
  ```

### Key Arguments or Reasoning

- **Efficiency:** Proper file handling can significantly enhance the performance of applications.
- **Data Integrity:** Ensuring files are correctly read from and written to prevents data corruption.
- **Error Handling:** Incorporating error checking mechanisms is vital when performing file operations to handle scenarios like missing files or permission issues.

### Detailed Descriptions of Graphs, Charts, or Diagrams

- **Example Diagram: File I/O Process**
  - **Open File** -> **Perform Operations (Read/Write/Append)** -> **Close File**
  - Arrows indicating flow emphasize sequential nature of file operations.

### Additional Notes

- The significance of closing files using methods like `close()` in order to free resources and avoid potential data loss or file corruption.
- The concept of file modes ('r' for read, 'w' for write, etc.) specifying how a file is to be opened.
```

---

```markdown
# Introduction to File I/O

## Interaction with files on a computer:
- **Reading data in, writing data out.**

### Key Concepts:
- **RAM Memory:**
  - When programs are running, **data is in RAM memory.**
  - When the execution of a program finishes, **data in RAM memory is lost (overwritten).**

### Importance of Files:
- Files enable data persistence **beyond program runtime.**
- To store data **permanently**, we use **files**.
```

---

```markdown
## File Types

A file is a container in a storage device that stores data.

Files can be broadly classified based on their format into **text files** and **binary files**.

### Common File Types for I/O:

- **Text files** (.txt, .csv, .json, etc.) contain human-readable text, encoded in standard formats like ASCII.
  - **Pros**: 
    - Easy to open and edit.
    - Portable and interpretable by most programming languages.
  - **Cons**: 
    - Larger file size compared to binary (for the same data).
    - Slower to process for complex data structures.

- **Binary files** (.jpg, .exe, etc.) contain data in raw, machine-readable format.
  - **Pros**: 
    - Compact and efficient storage.
    - Faster to read and write for specific applications.
  - **Cons**: 
    - Not human-readable.
    - Require specific software or libraries to interpret.

Python provides libraries for handling both file types effectively.
```

---

```markdown
# Basic File Handling in Python

The steps to work with files in Python are:

1. **Open the file.**  
2. **Perform read or write (I/O) operations.**  
3. **Close the file.**

### Example

```python
file = open("example.txt", "r")
content = file.read()
file.close()
```

- **Open the file:** The `open()` function is used. In this example, it opens "example.txt" in read mode (`"r"`).
  
- **Perform I/O operations:** The `read()` method reads the entire content of the file.

- **Close the file:** After completing the operations, it is important to close the file using `close()`.
```

---

```markdown
# 1. Open the File

In Python, opening a file involves using the `open()` function to create a file object within the program.

- **If we have a file object, we can use its [methods](https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects) such as reading, writing, or appending data.**
- **The `open()` function takes two parameters, the name (path) of the file and the mode in which the file is opened.**

**Syntax:** 

```python
my_file = open("filename.txt", "mode")
```

**Example:**

```python
file = open("example.txt", "r")
content = file.read()
file.close()
```
```

---

```markdown
# File Modes

The `open()` function takes a second argument, which specifies the **mode** in which the file is opened.

| Mode | Description |
|------|-------------|
| r    | **Read only.** Open for reading (default). The file pointer is placed at the beginning of the file. |
| w    | **Write, overwriting.** Open for writing. If the file already exists, it truncates the file to zero length. If the file does not exist, it creates a new file. |
| a    | **Append to file.** Open for appending. The file pointer is at the end of the file if the file exists. If the file does not exist, it creates a new file. |
| rb   | **Read in binary mode.** |
| wb   | **Write in binary mode.** |
```

---

```markdown
## 2. Reading Files

Once opened (in read mode), we can read a file using one of the **reading methods of the file object**:

### `read()` Function
- The `read()` function reads and returns the entire content of the file.

```python
file = open("example.txt", "r")
content = file.read()
print(type(content))
print(content)
file.close()
```

- **What is the output of this code?**

#### File example:
```
1  Hello
2  World
3  !
```

### `readline()` Function
- The `readline()` function reads and returns one line from the file at a time, and moves the file pointer to the beginning of the next line. The file object keeps track of its current position, so each call to `readline()` reads the next line sequentially.

```python
file = open("example.txt", "r")
line = file.readline()
print(type(line))
print(line)
line = file.readline()
print(line)
file.close()
```

- **What is the output of this code?**

### `readlines()` Function
- The `readlines()` function reads all the lines of a file and return them as a list.

```python
file = open("example.txt", "r")
lines = file.readlines()
print(type(lines))
print(lines)
file.close()
```

- **What is the output of this code?**
```

---

```markdown
## 2. Reading Files

We can also **read and process all the lines** of a file one by one, by **traversing** the file.

### Traverse a file:

#### Iterating through the lines using the method `readline()`.

```python
file = open("example.txt", "r")
line = file.readline()
while line != "":
    print(line)
    line = file.readline()
```

#### Iterating directly through the lines of the file.

```python
file = open("example.txt", "r")
for line in file:
    print(line)
```
```

---

```markdown
## 2. Writing to Files

Once opened (in **write mode**), we can write into a file using the writing **method** of the **file object**:

- **`write(string)`** takes a string as an argument and writes that string to the file (starting at the **beginning** of the file).

```python
my_file = open("nums.txt", "w")
for i in range(1, 11):
    my_file.write(str(i) + "\n")
```

- **Question:** What is the content of the file `nums.txt` at the end of this code execution?

Once opened (in **append mode**), we can write into a file using the writing **method** of the **file object**:

- **`write(string)`** takes a string as an argument and writes that string to the file (starting at the **end** of the file).

```python
my_file = open("nums.txt", "a")
my_file.write("Last line")
```

- **Question:** What is the content of the file `nums.txt` at the end of both code executions?
```

---

```markdown
### 3. Close the File

In Python, closing a file involves using the `close()` function to delete the file object within the program. 

- **Use the `close()` file method** to close the file at the end of its use.

  **Syntax**: `my_file.close()`

**Closing the file is important** for several reasons:
- It ensures that any data buffered in the system is written to the file.
- It frees up system resources associated with the file.
- It prevents any further I/O operations on the file.

**Alternatively**, we can use the **with statement**:
- Automatically closes the file after operations.
- Prevents resource leaks.

  **Syntax**: 
  ```python
  with open("filename.txt", "mode") as file:
      content = file.read()
  ```
```

---

```markdown
# Working with File Paths

When a file is created or accessed for reading and/or writing operations, by default, it works in the **current directory**.

If we want to work in another directory, we must specify the **path**.

### Syntax:
```python
my_file = open("path/filename.txt", "mode")
```

### Example:
```python
my_file = open("/home/macia/Desktop/CF25/S18/nums.txt", "r")
```
```

---

```markdown
# Handling Errors

When an **error** occurs at **runtime**, an **exception** is raised.

- Typically, the program stops (abruptly terminates its execution), and Python prints an **error message** to the screen.
- Usually, it's **not desirable** for the program to **terminate abruptly**.

When dealing with files, errors are common:
- `FileNotFoundError`: File does not exist.
- `PermissionError`: Insufficient permissions.

We can handle errors using **try-except statements**.

### Syntax:
```python
try:
    # Code that can raise an exception
except:
    # Error message
```
```

---

```markdown
# Working with Files

## Best Practices:
- **Always close files** (or use `with` statement).
- **Validate file paths** before operations.
- **Handle exceptions** gracefully.

## Example:

```python
file_name = input("Enter the name of the file: ")
try:
    my_file = open(file_name, "r")
    for line in my_file:
        print(line)
    my_file.close()
except:
    print(f"The file {file_name} does not exist")
```

### Explanation:
- **Input**: Prompts the user to enter the name of the file.
- **Try Block**: Attempts to open the file in read mode.
- **Loop**: Reads and prints each line from the file.
- **Close File**: Closes the file after reading.
- **Exceptions**: Catches situations where the file does not exist and prints an error message.
```

---

```markdown
# Files - Exercises

### Exercise

Using the dictionary `translator` from the previous session, create a Python program that:

1. **Creates a file called `translator.txt`** with the content of the dictionary, following the format:
   
   ```
   *** Dictionary English -> Catalan ***
   house -> casa
   tree -> arbre
   class -> classe
   ```

2. **Adds a new entry to the dictionary.**

3. **Add the information related to the number of dictionary entries** at the end of the file, following the format:

   ```
   *** Dictionary English -> Catalan ***
   house -> casa
   tree -> arbre
   class -> classe
   today -> avui

   4 entries in the translator
   ```
```

---

```markdown
### Files - Exercises

#### Exercise: 

Using the dictionary `translator` from the previous session, create a Python program that:

1. **Creates a file called `translator.txt`** with the content of the dictionary.
2. **Adds a new entry** to the dictionary.
3. **Adds the information related to the number of dictionary entries** at the end of the file, following the format.

#### Code Example:
```python
translator = {"house":"casa", "tree":"arbre", "class":"classe"}

try:
    file = open("translator.txt", "w")
    file.write("*** Dictionary English -> Catalan ***\n")
    for key in translator:
        file.write(key + " -> " + translator[key] + "\n")
    file.close()
except:
    print("Error while creating the file translator.txt")

translator["today"] = "avui"

try:
    with open("translator.txt", "a") as file:
        file.write("\n" + str(len(translator)) + " entries in the translator")
except:
    print("Error with the file translator.txt")
```
- **Purpose:** This code creates and writes a dictionary to a file and then updates the file with a new dictionary entry and the total number of entries.
- **File Handling:**
  - **Open and Write:** Uses `open()` to create a new file and write the dictionary entries.
  - **Append:** Uses `open()` with mode `"a"` to append the number of entries to the file.
- **Error Handling:** Uses `try` and `except` blocks to catch and print errors during file operations.
```

---

```markdown
# Files - Exercises

### Exercise

**Task:** Using the file `translator.txt` from the previous example, create a Python program that:

1. **Reads and prints all the lines of the file in lower case.**

   The following Python code demonstrates how to accomplish this task:

   ```python
   try:
       my_file = open("translator.txt", "r")
       for line in my_file:
           print(line.lower(), end="")
       my_file.close()
   except:
       print("The file translator.txt does not exist")
   ```

### Explanation

- **File Opening**: 
  - The `open()` function is used to open the file `translator.txt` in read mode (`"r"`).
  - `my_file` serves as a file object that now can be iterated over line-by-line.

- **Reading and Printing:**
  - The program loops through each line in `my_file`.
  - `line.lower()` converts all characters in the line to lowercase.
  - `print(line.lower(), end="")` prints each line without additional newline characters.

- **Error Handling**:
  - A `try`-`except` block is used to handle potential errors.
  - If the file does not exist, the program prints a message: `"The file translator.txt does not exist"`.

- **File Closure**:
  - `my_file.close()` closes the file, ensuring proper resource management.
```

---

```markdown
# FilesIO Exercises

## Key Concepts

- **FilesIO**: Understanding how to read from and write to files is crucial for managing data in various applications. This involves using input/output streams effectively.

## Definitions

- **Input Stream**: A sequence of data being read from a source.
- **Output Stream**: A sequence of data being written to a destination.

## Core Exercises

- **Reading from a File**: Learn how to open, read, and close files using programming languages. This includes handling exceptions that may occur during the process.
  
  ```python
  with open('file.txt', 'r') as file:
      data = file.read()
  ```

- **Writing to a File**: Understand how to create or open files for writing data. It includes appending data without overwriting existing content.

  ```python
  with open('file.txt', 'w') as file:
      file.write('Hello, World!')
  ```

## Examples

- **Example 1**: Reading a text file line by line.
  
  ```python
  with open('file.txt', 'r') as file:
      for line in file:
          print(line.strip())
  ```

- **Example 2**: Writing data to a CSV file.

  ```python
  import csv

  with open('file.csv', 'w', newline='') as file:
      writer = csv.writer(file)
      writer.writerow(['Name', 'Age', 'City'])
      writer.writerow(['Alice', 30, 'New York'])
  ```

## Summary

- This module provides a hands-on opportunity to enhance your skills in file operations, a foundational element in data manipulation tasks. Practice consistently to become proficient.

```

---

```markdown
# Questions?

---

## Core Concepts:

- **Understanding the Material:**
  - Break down topics covered into fundamental concepts.
  - Ensure clarity on key points discussed.

- **Definitions:**
  - Clarify any new vocabulary or technical terms.
  - Provide examples to illustrate definitions.

- **Formulas and Meaning:**
  - Identify any formulas presented.
  - Explain the significance of each variable.
  - Discuss how the formula is applied in real-world scenarios.

## Examples:

- **Concrete Examples:**
  - Provide practical applications of the concepts.
  - Use case studies or hypothetical scenarios to deepen understanding.

## Key Arguments or Reasoning:

- **Logical Structure:**
  - Summarize the logical flow of the arguments presented.
  - Highlight the main points and conclusions.

- **Critical Analysis:**
  - Consider the strengths and weaknesses of the arguments.
  - Reflect on alternative perspectives.

## Detailed Descriptions:

- **Graphs, Charts, or Diagrams:**
  - Describe the data represented visually.
  - Explain trends, patterns, or insights drawn from the visuals.
  - Discuss how visuals support or refute the main arguments.

---

### Motto

- **Do Good. Do Better.**
  - Reflect on how the content relates to this overarching mission.
  - Contemplate actions or steps that embody this philosophy.
```
