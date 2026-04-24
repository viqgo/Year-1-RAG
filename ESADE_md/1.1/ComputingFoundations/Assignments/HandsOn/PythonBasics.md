# PythonBasics

```markdown
# Visual Studio Code & Python Hands-on Guidelines

## Computing Foundations

---

### Core Concepts and Explanations

#### Visual Studio Code
- **Definition**: Visual Studio Code (VS Code) is a free source-code editor developed by Microsoft. 
- **Core Features**:
  - **Syntax Highlighting**: Displays text, especially source code, in different colors and fonts according to the category of terms.
  - **Code Navigation**: Helps in locating functions, classes, and methods within a codebase, aiding in better understanding and modification.
  - **Integrated Terminal**: Provides a built-in terminal for executing shell commands and running scripts.

#### Python
- **Definition**: Python is a high-level, interpreted, general-purpose programming language. Python's design philosophy emphasizes code readability with the use of significant indentation.
- **Key Features**:
  - **Dynamic Typing**: Variable types are determined at runtime and not in advance.
  - **Rich Libraries**: Includes libraries for data analysis, machine learning, web development, and more.
  - **Community Support**: Strong community support contributing to extensive libraries and tools.

### Guidelines for Hands-on Practice

1. **Setting Up the Environment**:
   - **Install Visual Studio Code**: Download from the official website and set up according to your operating system.
   - **Install Python**: Make sure Python is installed and accessible from the command line.
   - **Extensions**: Use VS Code extensions for Python development such as Python Indent and Pylint for linting support.

2. **Basic Python Coding**:
   - **Creating a Python File**: Use `.py` extension.
   - **Running Python Code**: Execute directly from VS Code using the integrated terminal.

### Examples

- **Hello World**:
  ```python
  print("Hello, World!")
  ```
  - This basic example prints "Hello, World!" to the console.

- **Simple Addition**:
  ```python
  def add(a, b):
      return a + b
      
  print(add(5, 3))  # Output: 8
  ```

### Key Arguments or Reasoning

- **Why Use VS Code for Python**: 
  - **Efficiency**: Streamlined code editing and debugging capabilities.
  - **Customization**: Offers a range of plugins customized for Python.
  - **Integration**: Combines seamlessly with Git for version control.

### Detailed Descriptions of Diagrams

- **No graphs, charts, or diagrams provided on this page**.

---
```

---

```markdown
# Hands-on with Visual Studio Code & Python

The main objective of this hands-on session is to help students set up their local development environment using **Visual Studio Code (VS Code)** as the **Integrated Development Environment (IDE)** for Python programming.

An **IDE** integrates a **text editor**, an **interpreter**, and a **code debugger** into a single graphical environment, as well as a set of automated mechanisms that facilitate the programmer’s task.

There are many IDEs available for Python development, but for this course, we have chosen Visual Studio Code due to its flexibility, ease of use, and wide adoption in both academic and professional settings. This setup will be used throughout this course, and likely in future courses as well, so it’s important to get everything ready from the start.

## Download and install Visual Studio Code

Download Visual Studio Code from the official website: [https://code.visualstudio.com/download](https://code.visualstudio.com/download)

- **Windows/Linux**: Run the installer and follow the instructions.
- **macOS**: Drag the application into the Applications folder after downloading.

Make sure you choose the version compatible with your **operating system**.

## Launching VS Code for the first time

Once installed, open Visual Studio Code. The first time you open it, you’ll be presented with a "Get Started" screen. You may be asked to enable or disable certain optional features, including:

- Copilot (AI coding assistant)
- Settings sync
- Custom themes
- Setup profiles 

### Figure 1: VS Code get started screen

![VS Code get started screen](image)

**Important**: Do not enable copilot or AI tools.
```

---

```markdown
# Learning to Code in Python

## Writing Code Independently

- **Recommendation**: Uncheck all optional tools, especially Copilot or any AI-based programming assistants.
- **Reason**: While tools like Copilot can be helpful for experienced developers, they are not allowed during final exams or practical assessments. Writing code independently strengthens problem-solving skills and builds confidence, preparing you for real-world programming tasks.

### Core Principle

- **Postpone AI Assistants**: Delay use until you've built a solid foundation in Python.
  - **Purpose**: Focus on becoming a programmer through personal effort before relying on AI tools.

## Setting Up Your Environment

### Installing Python Extensions in VS Code

- **Visual Studio Code**: Offers extensions to enhance coding experience.
  - **Required Extensions**:
    - Python
    - Python Debugger

### Installation Process

1. **Access Extensions**:
   - **Locate**: Click on the Extensions icon in the sidebar.
   - **Icon Appearance**: A square made of four smaller squares. ![Extensions icon](image-url-placeholder)

2. **Installation**:
   - **Search and Install**: Search for the required extensions and click Install.
```

---

```markdown
### Python Extension and Debugger for VS Code

#### Figure 3. Python Extension
- **Purpose**: Enhance Visual Studio Code (VS Code) with Python development capabilities.
- **Features**:
  - Syntax highlighting
  - Code completion
  - Integration with Python environments
  - Basic linting and formatting
- **Importance**: Essential for writing and executing Python code efficiently in VS Code.

#### Figure 4. Python Debugger Extension
- **Purpose**: Aids in the debugging of Python applications within VS Code.
- **Features**:
  - Breakpoints
  - Call stack inspection
  - Variable tracking 
  - Interactive debugging console
- **Importance**: Critical for identifying and resolving issues in Python code in an interactive and visual manner.

#### Additional Notes
- **Exploration**: While these extensions are fundamental, users are encouraged to explore other extensions to further personalize and enhance their VS Code experience. This foundational setup will provide support throughout the course and beyond.
```

---

```markdown
# Setting up your workspace in VS Code

A key part of learning to program is **organizing your files and folders properly**. Keeping your projects well-structured makes it easier to manage assignments and practical exercises efficiently.

- **Folder Setup**: 
  - Create a main folder named **CF25** on your Desktop (or an easy-to-find location avoiding folders like Downloads or Trash).
  - Once created, open this folder in VS Code from the Welcome screen (see Figure 6 below).
  
- **Subfolder Structure**:
  - Inside the main folder, create a separate subfolder for each practical session or assignment using clear and descriptive names.
  - Store all related Python files in the appropriate subfolder to keep your work organized and easy to navigate.

This organization reflects the underlying file system used by your operating system, which VS Code accesses through its sidebar. 

**Explorer Panel in VS Code**:
- Use the Explorer panel to:
  - Open folders
  - Create new folders
  - Create new files

Maintaining this structure will help you stay organized and quickly find your work throughout the course.

![Figure 6: Explorer panel in VS Code showing folder organization.](figure6)

```

---

```markdown
# Creating and Running Your First Python Program

Once you've opened your working folder in VS Code, you're ready to create your first Python program:

- **Ensure Proper Location:**
  - Make sure you're located in the folder where you want to save the file.
  
- **Creating a New File:**
  - Click the New File icon in the Explorer panel (see Figure 7).
  - Choose a name for your file and make sure it ends with `.py` (e.g., `helloWorld.py`).

![Figure 7](#)  
Figure 7. Use the Explorer panel to create a Python file.

- **File Extension:**
  - The `.py` extension tells your computer and VS Code that this is a Python file. In the same way that `.docx` is for Word documents and `.pdf` is for PDF files, `.py` identifies the file as containing Python code, ensuring correct interpretation.

- **Writing Your First Line of Code:**
  - Once your file is created, you can start writing your first line of Python code:
    ```python
    print("hello World")
    ```

- **Running Your Program:**
  - To run your program, click the play icon located at the top right corner of the screen. Your code will execute, and the output will appear in the terminal.

![Figure 8](#)  
Figure 8. You can use the Play icon to run your program.
```

---

```markdown
# Command line and Python REPL

The command line (or terminal) is a powerful tool that allows users to interact with their operating system and programming languages like Python using typed commands. One of the most common ways to use Python is through its interactive interpreter, also known as the REPL.

REPL stands for Read, Evaluate, Print and Loop. This is the loop that Python follows when you're working in an interactive session:

- **Read your input** (e.g., `2 + 2`)
- **Evaluate** the expression
- **Print** the result
- **Loop** back to wait for the next input

The REPL is an ideal environment for getting instant feedback, experimenting with code without creating files, learning Python interactively, and quickly debugging small pieces of code.

You can launch a REPL session directly inside VS Code in two different ways:

## 1. Using the Terminal

In the terminal, type: `python` as shown in the image below:

![Accessing the python interpreter through the terminal](image-REPL-terminal.png)

Once the REPL is open, type and run the following examples and exercises directly:

### Example 1: Perform a mathematical operation: `2+2`

![Math operation example in terminal](image-math-operation.png)

Which type of Python statement are you using?
```

---

```markdown
# Python Programming Study Notes

## Example 2: Assign a Value to a Variable and Display It

To assign a value to a variable and display it in Python:

```python
>>> x = 14
>>> x
14
```

- **Concept**: Assign a value `14` to a variable `x` and then display it by simply typing `x` in the interactive shell.

## Example 3: Calculate Distance Covered by a Car

Calculate how many kilometers a car traveling at 98 km/h covers in 24 minutes.

```python
>>> car_speed = 98
>>> duration = 24
>>> min_per_hour = 60
>>> car_speed * duration / min_per_hour
39.2
```

- **Concept**: Use basic arithmetic operations to calculate distance. Multiply speed by time and divide by `60` to convert minutes to hours.

## Example 4: Display 'Hello, world!' on the Screen

To display text on the screen, use the `print` function:

```python
>>> print("Hello world")
Hello world
```

- **Concept**: The `print` function outputs text to the screen. Syntax: `print("text")`.

## Practice 1: Output of a Sequence of Statements

What would be the output of the following sequence?

```python
>>> x = 10
>>> x
10
>>> x = 14
>>> x
14
```

- **Concept**: Variable reassignment. Initial value `10` is updated to `14`.

## Practice 2: Calculate the Area of a Circle

Calculate the area of a circle with a radius of 2.3 using the formula `πr^2`.

- **Concept**: To calculate:
  ```python
  import math
  radius = 2.3
  area = math.pi * radius ** 2
  print(area)
  ```
  
  - **Formula**: Area = π × radius²
  - **Explanation**: Use the `math` module for π value (`math.pi`). Calculate power using `**`.

To exit the interpreter, type: `ctrl + d`.
```

---

```markdown
# Using the Native Python REPL from VS Code

An alternative and often more convenient option is to use the Native Python REPL built into VS Code. Unlike the standard terminal, this REPL integrates better with the editor and provides a more consistent interactive experience.

### To enable and view it:
1. Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on macOS) to open the command palette.
2. Type **REPL**.
3. Select **Python: Start Native Python REPL** from the list.

Alternatively, you can find it via the menu:
- Go to **Help** → **Show All Commands** → **Python: Start Native Python REPL**

Once the Native REPL is open, repeat the same examples and practices used in the standard terminal REPL. The functionality is the same, but the interface may feel more integrated within your development workflow.

## Examples

### Example 1
Perform a mathematical operation: `2+2`

```plaintext
Python REPL:
> 2+2
4
```

### Example 2
Assign a value to a variable and display it.

### Example 3
Calculate how many kilometers a car traveling at 98 km/h covers in 24 minutes.

### Example 4
Display the phrase `'Hello, world!'` on the screen.

## Practices

### Practice 1
What would be the output of the following list of statements?

### Practice 2
Calculate the area of a circle with a radius of 2.3 using the python interpreter in the terminal. What type of python statements do you use?
```

---

```markdown
# VS Code Layout Overview

Visual Studio Code's interface is divided into several key areas to help you efficiently write and manage your Python code.

## Key Components:

- **File Explorer**: 
  - Navigate and manage your project files and folders.

- **Editor**: 
  - Write and edit your Python scripts here.

- **Terminal**: 
  - Run your code and see program output or enter commands.

- **REPL**: 
  - An interactive Python shell, ideal for testing small code snippets, experimenting with functions, or quickly evaluating expressions (*).

- **Interactive Window**: 
  - A REPL-like interface with support for running code cells and viewing rich output (**).

- **Jupyter Variables**: 
  - View variables, their values, and types after code execution (***).

### Diagrams

- **Figure 10**: Recommended VS Code Layout
  - **File Explorer**: Located on the left, allows for easy project navigation.
  - **Terminal**: Situated at the bottom, for command execution and output.
  - **Editor**: Central area for writing and editing code.
  - **REPL**: Right-hand side, for interactive coding and testing.

### Tips

- To keep the Python REPL visible for future sessions, pin it by right-clicking on the REPL tab and selecting "Pin". This saves your layout so the panel stays open the next time you launch VS Code.

```

---

```markdown
## Interactive Window and Jupyter Variables in Python

### Running Python Files in Interactive Window
- **To Run Python Files**:  
  - Access the Interactive Window by right-clicking at the Editor tab.
  - Select **Run Current File in Interactive Window**.
  - This action opens a REPL-like tab, commonly placed next to the REPL tab.

### Accessing Jupyter Variables
- **Steps**:  
  1. In the Interactive Window, click the (… More) menu.
  2. Select **Jupyter Variables**.
  3. The variables pane appears in the Terminal panel, providing detailed information about program variables.

### Diagram Description
- **File Explorer**:  
  - Located to the left, this allows navigation through files.

- **Editor**:  
  - This section is used for writing and editing Python code.

- **Interactive Window**:  
  - On the right side, it shows the output and can be used for interactive programming.

- **Jupyter Variables Panel**:  
  - Appears below and is utilized to inspect variables after code execution.

### Summary
- The Interactive Window opens as a tab.
- Jupyter Variables pane allows for inspection of program variables to see details about their name, type, size, and value.
```

---

```markdown
# Your First Python Programs

## Exercise 1:
Create a Python program that prints a simple message to the screen, like: `Hello, world!` 

- Create a new file in your working directory named `ex1.py`.
- Write the Python statement that displays the greeting using `print()`.

**Note:** Use the following syntax:
```python
print("Your message here")
```

## Exercise 2:
Create a Python program that stores your name in a variable and prints a greeting with it.

- Create a new file in your working directory named `ex2.py`.
- Write the Python statements to store your name and display the message using `print()`.

## Exercise 3:
Create a Python program that asks the user to enter their name and then prints a personalized greeting.

- Create a new file in your working directory named `ex3.py`.
- Write the Python statements that prompt for input and display the greeting using `input()` and `print()`.

**Note:** Use the following syntax:
```python
in_variable = input("Your message here")
```

## Exercise 4:
Create a Python program that calculates the area of a circle with a radius of 2.3 and display the result using `print()`.

**Formula for the area of a circle:**
\[ \text{Area} = \pi \times \text{radius}^2 \]

- Use 3.14 for \(\pi\) or import from the `math` module for more precision.
- Example:
```python
import math
radius = 2.3
area = math.pi * radius ** 2
print("The area of the circle is:", area)
```
```

---

```markdown
# Submission Guidelines

Now that you have successfully set up your working environment as per the guidelines, it's time to put it to use. Complete exercises 1 to 4 on your personal computer in your local working environment.

**The submission of the hands-on exercises is required. This submission also serves as proof of concept for what is expected in future assignment submissions.**

## Submission Guidelines: Compressing Multiple Files for Upload

To streamline the submission process and ensure that your files are organized, please follow these submission guidelines. Since assignments may require multiple files with different extensions (e.g., .py, .pdf), you are required to compress them into a single folder before uploading. Here's how to do it:

### Step 1: Create a Submission Folder
Create a new folder on your computer with a clear and concise name that identifies the assignment or activity. For example, you can name it "CF_HandsOn".

### Step 2: Place Your Files Inside the Folder
Move or copy all the required files related to your assignment into this newly created folder. Make sure all the files are organized and correctly named.

### Step 3: Compress the Folder
Now, compress the entire folder. You can use various compression formats like ZIP, TAR, or RAR, depending on your preference and operating system.

### Step 4: Name the Compressed Folder
Rename the compressed folder with your first and last name, followed by the assignment or activity name. For example, "JohnDoe_Assignment6.zip".

### Step 5: Upload the Compressed Folder
When submitting your assignment through Moodle, select and upload the compressed folder you created in Step 4.
```
