# FilesIOExercises

```markdown
# Files Input/Output Exercises

## Computing Foundations

### Core Concepts

- **File Handling:** Understanding how to read from and write to files using programming languages.
  
- **Input/Output Operations:** Methods to handle different types of data exchange between the program and files, such as text, numbers, and binary data.

### Definitions

- **File:** A named location on disk to store related information. It is used to store data permanently.
- **Input Stream:** A flow of data from an external source into a program.
- **Output Stream:** A flow of data from a program to an external destination.

### Explanation

- **File Operations:**
  - **Open a File:** Prepares the file for reading or writing. You need to specify the mode in which the file is to be opened (e.g., read, write, append).
  - **Read from a File:** Extracting and processing data from a file.
  - **Write to a File:** Sending or storing data to a file.
  - **Close a File:** Releases the resources and commit any unwritten data to the file.

### Examples

1. **Reading a File:** 
   ```python
   with open('example.txt', 'r') as file:
       data = file.read()
       print(data)
   ```
   *This example opens a file named `example.txt` in read mode, reads the data, and prints it.*

2. **Writing to a File:**
   ```python
   with open('example.txt', 'w') as file:
       file.write("Hello, World!")
   ```
   *This example opens `example.txt` in write mode and writes "Hello, World!" to it. If the file does not exist, it is created.*

### Key Arguments

- **Efficiency:** Proper file handling techniques are crucial for the efficient and secure use of file storage.
- **Error Handling:** It is vital to manage exceptions and errors when performing file operations to prevent data loss or corruption.

### Detailed Descriptions

- **Input/Output Functions:**
  - Depending on the programming language, I/O functionalities might vary but they generally include methods for opening, reading, writing, and closing files.
  - Languages often provide additional libraries or modules to simplify file operations.

- **Data Types in Files:**
  - **Text Files:** Store data in a readable format (e.g., `.txt` files). Typically encoded in ASCII or UTF-8.
  - **Binary Files:** Store data in binary format and are not human-readable without decoding (e.g., `.bin`, `.jpg`).

### Graphs and Diagrams
*No graphs or diagrams included on this page.*

---
```

---

```markdown
# Files Input/Output

### Exercise 1:

Create a program that reads information from the file `figures.txt` and stores the information in a dictionary.

- **File Format**:
  - The first line contains an integer indicating the number of figures in the file.
  - It is followed by the figure name and its graphical representation for each figure.
  - An empty line separates each figure.

- **Objective**:
  - Store the names of the figures as keys in a dictionary.
  - Use strings as values to contain the graphical representation of the figures.

- **Program Output**:
  - The program should display all the information from the dictionary on the screen.

### Example of Execution:

```
Name: rectangle
Figure:
************
*          *
*          *
*          *
************

Name: triangle
Figure:
   *
  * *
 *   *
*******
```
```

---

```markdown
## Exercise 2

**Objective**: Extend the program from exercise 13 of the `DataStructuresExercises.pdf` to allow the user to store its phone book at any moment into a new file called `phoneBook.txt`.

### Steps:

1. **Modify the Code**: Add the option to generate the `phoneBook.txt` file within the program.

### Example of Execution

```
************
Phone book: 
************

Menu
1. Show the list of contacts
2. Get the phone from a contact
3. Modify the phone from a contact
4. Eliminate a contact
5. Add a contact
6. Write phone Book into file
7. Exit

Enter an option from 1 to 7: 6
Phone book written into file phoneBook.txt

************
Phone book: 
************

Menu
1. Show the list of contacts
2. Get the phone from a contact
3. Modify the phone from a contact
4. Eliminate a contact
5. Add a contact
6. Write phone Book into file
7. Exit

Enter an option from 1 to 7: 7
Bye!
```

### Key Concepts:

- **Program Extension**: Enhancing the existing functionality to store data into a file.
- **File Operations**: Writing data to a text file to persist phone book entries.

### Explanation:

- The user is presented with a menu allowing different operations on a phone book.
- New option **6** allows writing the current state of the phone book to a file named `phoneBook.txt`.
- Option **7** is used to exit the program.

This task involves understanding file I/O operations, managing data structures like contact lists, and extending existing code functionality with new features for improved user interaction.
```

---

```markdown
## Phone Book Code Task

### Task Overview

The goal is to write a main program that creates a file with a list of contacts in the specified format.

### Required Output Format

- **Header:**  
  ```
  *** Phone Book  
  Name : Phone number  
  ```

- **Contacts Example:**
  ```
  James Smith: 68784587  
  Olivia Miller: 68784584  
  Taylor Johnson: 627313444  
  ```

### Steps to Achieve the Task

1. **Define the Structure:**
   - Begin the file with a header.
   - Ensure each contact follows the "Name : Phone number" format.

2. **Coding the Solution:**
   - Use a programming language like Python to automate file creation.
   - Store contacts in a suitable data structure, such as a list of dictionaries for easier access and formatting.

3. **Writing to a File:**
   - Open or create a text file.
   - Write the header followed by each contact in the correct format.
   - Ensure proper handling of the file to avoid data loss or corruption.

4. **Example Code:**

   Here's an example using Python:

   ```python
   contacts = [
       {"name": "James Smith", "phone": "68784587"},
       {"name": "Olivia Miller", "phone": "68784584"},
       {"name": "Taylor Johnson", "phone": "627313444"},
   ]

   with open("phone_book.txt", "w") as file:
       file.write("*** Phone Book\n")
       file.write("Name : Phone number\n\n")
       for contact in contacts:
           file.write(f"{contact['name']}: {contact['phone']}\n")
   ```

5. **Testing and Verification:**
   - Run the program to ensure the text file is correctly formatted.
   - Verify the file contains the header and the list of contacts as intended.

### Key Considerations

- **Data Integrity:** Ensure no data is lost or misformatted during the writing process.
- **Error Handling:** Consider implementing basic error checking, such as verifying the file opens correctly.
- **Readability:** Maintain clear and legible formatting within both the code and output file.
```

---

```markdown
## Exercise 3:

**Objective:**

Extend the program from exercise 16 of the *DataStructuresExercises.pdf* to allow the user to store the list of students and their grades at any moment into a new file.

### Tasks:

1. Modify the code to add the option for generating the file within the menu.

### Example of Execution:

```
********************
Student Grades:
********************

Menu
1. Display student grades
2. Add a new grade
3. Calculate average grade
4. Write students list into file
5. Exit

Enter an option from 1 to 5: 4
Enter the name of the file: listStudentsGrades.txt
Student list written into file listStudentsGrades.txt

********************
Student Grades:
********************

Menu
1. Display student grades
2. Add a new grade
3. Calculate average grade
4. Write students list into file
5. Exit

Enter an option from 1 to 5: 5
Bye
```

### Key Concepts:

- **Menu Options:**
  - Option 1: Displays the grades of all students.
  - Option 2: Allows the user to add a new student grade.
  - Option 3: Calculates and displays the average grade.
  - Option 4: Writes the current list of students and grades to a specified file.
  - Option 5: Exits the program.

- **File Storage:**
  - When option 4 is selected, the user is prompted to enter a filename.
  - The student list is then written to the specified filename, ensuring data persistence.

### Important Steps:

- **Option Selection:**
  - The user is prompted to choose an option from the menu by entering a number from 1 to 5.

- **File Handling:**
  - When writing to a file, the user's input for the filename is used to create the file.
  - Proper confirmation is displayed after the file operation to inform the user of success.

These enhancements ensure that student data can be saved and retrieved, facilitating organization and management of student grades.
```

---

```markdown
## Study Notes

### Creating a Function to Write to a File

**Objective:**
Develop a function named `to_file` that takes two parameters:
1. A dictionary of students and their grades.
2. A filename (a string specifying the file name to be created).

**Function Output:**
The `to_file` function should generate a file using the provided filename. In this file, the students and their grades should be formatted as follows:

```
*** Student grades
Name : Grade

Alice: 9.2
Bob: 8.5
Charlie: 7.8
Diana: 9.5
Eva: 8.8
```

### Implementation Steps

1. **Function Definition:**
   - Define the function `to_file`.
   - Accept a dictionary and a filename as arguments.
   
2. **File Creation:**
   - Open/Create a file using the given filename in write mode.
   
3. **Writing to File:**
   - Start with the header: `*** Student grades\nName : Grade\n\n`.
   - Iterate through the dictionary.
   - Write each student's name and grade in the format `Name: Grade`.

4. **Close the File:**
   - Ensure the file is closed after writing to prevent data loss.

### Example

Here's a simplified version of how the function might be written in Python:

```python
def to_file(grades_dict, filename):
    with open(filename, 'w') as file:
        file.write("*** Student grades\nName : Grade\n\n")
        for name, grade in grades_dict.items():
            file.write(f"{name}: {grade}\n")
```

### Extending to Main Program

- **Handling File Creation in Main:**
  - Add logic in the main application to invoke `to_file` with appropriate arguments.
  - Ensure the dictionary containing student grades is passed, alongside a desired filename, when this functionality is executed.

This approach encapsulates the functionality of writing to files, enabling easy generation of formatted student grade reports.
```
