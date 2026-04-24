# S8-SystemSoftware

```markdown
# Computing Foundations: System Software

## Core Concepts and Explanations

### System Software
- **Definition**: System software is a type of computer program designed to run a computer's hardware and application programs. It serves as the interface between the user and the hardware.
  
- **Components of System Software**:
  - **Operating System (OS)**: Manages hardware resources and provides services for application software.
  - **Device Drivers**: Facilitate communication between the system and peripherals.
  - **Utility Software**: Helps manage, maintain, and control computer resources.

## Definitions

### Operating System (OS)
- **Function**: It is crucial for managing hardware resources like the CPU, memory, and I/O devices.
- **Examples**: Windows, macOS, Linux.

### Device Driver
- **Function**: Acts as a translator between the operating system and hardware devices.
- **Examples**: Printer drivers, Graphics card drivers.

### Utility Software
- **Function**: Provides additional functionalities for managing computer resources.
- **Examples**: Antivirus software, Disk defragmenters.

## Key Arguments or Reasoning

- **Importance of OS**: An operating system simplifies the complexity of hardware management and provides a consistent way for applications to interact with the hardware.
  
- **Role of Device Drivers**: By acting as a bridge between hardware and software, device drivers are essential for the smooth functioning of hardware components.

- **Utility Software Benefits**: These tools ensure the system runs efficiently, securely, and without unnecessary hiccups, enhancing overall performance and security.

## Examples

- **Operating Systems**: They act as a host for applications like web browsers, office suites, etc., by providing necessary resources and services.
  
- **Device Drivers**: For example, to print a document, the OS sends data to the printer driver, which then communicates with the printer hardware.

- **Utility Software**: Antivirus protects the system from malware, ensuring the integrity and security of data.

## Formulas and Their Meaning

- *Note*: System software does not involve mathematical formulas directly. Its primary function is system management.

## Additional Information

- **Trends in System Software**:
  - Virtualization: Allows multiple operating systems to run on a single machine.
  - Cloud Computing: System software is key in managing cloud infrastructure and resources.
```

---

```markdown
# Previously

## Principles of Computing

- **Computing** is fundamentally about **information processes**.
- Information processes can be carried out mechanically via **symbol manipulation**:
  - **Information representation**
  - Procedures to **manipulate** the representations

## Mathematical Foundations

- The **binary system** enables the **representation** of any kind of information using bits, the basic units of information, which take on two values: 1 and 0.
- **Boolean algebra** enables the manipulation of **logical variables** through **logical operators**.

## Hardware Technology

- Digital electronic computers use **transistors** to physically **represent and manipulate** 0s and 1s.
  - By connecting transistors, we can build **logic gates**.
  - By combining multiple logic gates, we build **circuits**.
- Any **Boolean function** can be implemented by a circuit.
```

---

```markdown
# Previously

## Hardware Design

Modern digital electronic computers are based on the **"Von Neumann" architecture**

- **Central Processing Unit (CPU) containing:**
  - **Arithmetic Logic Units (ALUs) and data registers**
  - **A control unit** with an instruction register and an instruction address register
- **Main memory (RAM)** to store both data and instructions
- **External storage** for long-term data retention
- **Input/output (I/O)** mechanisms for interaction with users and external devices

## Instruction Set Architecture (ISA)

- Specifies the **set of instructions** the CPU can understand and execute
- Defines how **instructions are encoded** in binary
- Describes the **format, behavior, and semantics** of instructions, in accordance with the hardware design
- Acts as the **bridge** for utilizing hardware
```

---

```markdown
# Von Neumann Architecture

## Overview

The Von Neumann architecture is a computer design model that uses a single storage structure to hold both instructions and data. This is the foundational architecture for most of today's computers.

## CPU Components

### Registers

- **Register A**: Stores the binary value `00000011`.
- **Register B**: Stores the binary value `00000111`.
- **Register C**: Initializes at `00000000`.
- **Register D**: Initializes at `00000000`.

Registers are small amounts of storage available directly in the CPU used to quickly access frequently used values.

### ALU (Arithmetic Logic Unit)

- Performs arithmetic and logic operations.
- Receives input from registers A, B, C, D.
- Outputs results back into the registers.

The ALU is a fundamental building block of the CPU, executing all arithmetic and logical operations.

### Control Unit

- **Instruction Register**: Holds the current instruction (`01011111`).
- **Instruction Address Register**: Points to the address of the next instruction (`00000100`).
- **Clock**: Synchronizes the operation within the CPU.

The control unit directs the operation of the processor and its interaction with other components.

## Memory and Instructions

Memory has addresses identified in hexadecimal (e.g., `0x0`, `0x1`) for instruction and data storage.

### Program Instructions

- **LOAD_A**: Load data into Register A (`0x0`).
- **LOAD_B**: Load data into Register B (`0x1`).
- **ADD**: Perform addition with contents of registers (`0x2`).
- **STORE_B**: Store result back into Register B (`0x3`).
- **HALT**: Stop execution (`0x4`).

Addresses `0x5` to `0xF` currently store data: `3`, `4`, `7`.

## Input/Output Devices

- **Input Device**: Connected to receive external data.
- **Output Device**: Outputs the results of computations.

The devices allow interaction with the external environment, receiving inputs and providing computed outputs.

---

The Von Neumann architecture simplifies the design of a computing system by using the same memory space for both instructions and data. This model supports the Fetch-Decode-Execute cycle, where each instruction is fetched from the memory, decoded, and then executed to perform necessary operations.
```

---

```markdown
# Human-machine gap

- **A CPU in Von Neumann architecture is programmable**
  - **Hardware** controlled by **easy-to-modify list of instructions** stored in memory to perform **different tasks**
  - The sequences of instructions that allow the CPU to perform **meaningful computations** are called **programs**

- **Humans write programs** to solve problems, and **computers execute them**

### Diagram

- A person is shown thinking about a formula: `C = A + B`
- A computer displays binary code: `001101101 010000110`

### Gaps Addressed

- **Physical Gap**: 
  - Question: How do programs get into the computer’s memory?

- **Abstraction Gap**: 
  - Question: How do we design programs (easily)?
```

---

```markdown
# Early Digital Computing

![IBM Punched Card](image-url)

**Punch Cards:**

- **Definition**: Punch cards were pieces of cardstock that store digital data using punched holes.
- **Example**: The image above shows a 12-row/80-column IBM punched card from around 1950.

**Explanation**:

Punch cards were an early method for data input, processing, and storage in computing. They represented information through the presence or absence of holes in predefined positions. The arrangement and number of holes could indicate data, instructions, or other information applicable in computing processes.

### Key Concepts:

- **Punched Holes**: Holes on the punch card are used to encode data. Each hole corresponds to a specific instruction or data point.
- **Cardstock**: The material used for punch cards, which is sturdy and designed to withstand handling by card readers and sorters.

### Historical Context:

- **1950s Usage**: Punch cards were widely used in the 1950s for various computing applications, including business data processing and scientific calculations.
- **IBM Punched Cards**: IBM was a major manufacturer of punch card equipment, providing standardized cards for digital computing.

The development of punch cards laid the foundation for more advanced data storage technologies, leading to modern digital memory systems.
```

---

```markdown
# Early Digital Computing

![12-row/80-column IBM punched card ~1950](image1.jpg)

- **12-row/80-column IBM Punched Card (circa 1950):**
  - Used for inputting data into computers during the early days of digital computing.

![A deck of punched cards comprising a computer program](image2.jpg)

- **Deck of Punched Cards:**
  - Represents a complete computer program.
  - Each card contains a specific piece of information or code.
  - Programs were run by sequencing and processing these cards.

![Punch card input/output device](image3.jpg)

- **Punch Card Input/Output Device:**
  - Reads the contents of the punched card (input).
  - Writes the contents into the computer's memory.
  - Outputs data back onto punch cards after processing.

**Core Concepts:**
- **Punched Cards:**
  - Early method of data storage and input for computers.
  - Consists of cards with holes punched in specific positions to represent data.

- **Punch Card Readers:**
  - Devices used to interpret the holes in punched cards.
  - Translate punched data into machine-readable form.

**Explanation:**
- Punched cards were an essential component of early digital computing, allowing for data input and output through physical cards. Information was encoded through punched holes and interpreted by machines to execute computational tasks. Each card typically represented a line or part of a program, and entire programs consisted of decks of these cards. The punch card input/output devices facilitated the translation of punched data into machine operations and vice versa.
```

---

```markdown
# Early Digital Computing

- **Largest Punch Card Program (1950s)**
  - **System**: US Air Force's SAGE air defense system
  - **Details**:
    - **62,500 punched cards**
    - **5 MiB of data**

![Image Description: A woman standing next to a large stack of punched cards, illustrating the scale of data storage and processing in early digital systems.]("Image of a person with punched cards, part of the US Air Force's SAGE air defense system program")
```

---

```markdown
# The Need to Bridge the User-Machine Gap

## Programming at the Hardware Level

- **Challenge**: Each instruction must match the exact sequence of 0s and 1s that the computer can understand.
  - **Consequences**: 
    - Highly complex
    - Time-consuming
    - Cumbersome
    - Error-prone
  - **Gap Identified**: Abstraction Gap

## Loading Programs into Memory

- **Challenge**: Programs, often composed of large amounts of instructions, must be loaded into memory for execution.
  - **Consequences**: 
    - If done manually, it is inflexible and impractical.
  - **Gap Identified**: Physical Gap

## Retrieving Information from Memory

- **Challenge**: Program outputs must be retrieved from memory to access results.
  - **Consequences**: 
    - Highly complex
    - Time-consuming
    - Cumbersome
    - Error-prone
  - **Gap Identified**: Physical & Abstraction Gap
```

---

```markdown
# Software

- **Users wanted/needed** a more **friendly** way to use hardware, a **“softer medium”**

- **Software** consists of **computer programs** that perform specific tasks or control hardware

  - **System Software** is software providing a platform or medium for other software to run
    - **Operating systems**
    - **Utility programs**

  - **User Programs / Application Software**
```

---

```markdown
# Hardware and Software

## Hardware
- **Physical components** of a computer, such as the CPU, memory, and input/output devices

## Software
- Set of **instructions** that tells the hardware what to do

### Key Concepts:

- **Hardware is controlled and directed by software**
  - The CPU, memory, and other components rely on software to operate and perform tasks

- **Software bridges the gap between user intention and machine execution**
  - It translates user commands into machine-readable instructions, allowing hardware to carry out complex processes efficiently
```

---

```markdown
# System Software

## Definition
- **System software** is software providing a **platform or medium for other software to run**.

## Types of System Software

### Operating Systems
- System software functions to **abstract and manage hardware resources** and **other software**.

### Utility Programs
- System software to **abstract I/O interfaces**.
- System software to **abstract programming**.
```

---

```markdown
# Operating System (OS)

- **Program to allow computers to "operate themselves"**

  - **Main program** of system softwares
  - **Special privileges** on the hardware to run and manage other programs
  - **First program** to start when a computer is turned on; all subsequent programs are launched by the OS

---

- **Interface between Hardware and Software**

  - An OS is a program that acts as an **interface** between hardware and other software.
  - **OSs control the overall execution** of the computer.

---

## Diagram: Overview of an OS

- **Users** interact with both **System Softwares** and **Application Softwares** through the Operating System.

- **Software**:
  - System Softwares
  - Application Softwares
  - Operating System

- **Hardware**:
  - CPU
  - RAM
  - I/O

The Operating System manages interactions between users, software, and hardware, ensuring seamless functionality and control.
```

---

```markdown
# OS families

- **There are two dominant families of operating systems:**

  - **Unix-like**: 
    - Examples include: 
      - Linux
      - macOS
      - iOS
      - Android

  - **Microsoft Windows**
```

---

```markdown
# OS - Unix

Unix was invented at Bell Labs in the **1960s** by:

- **Ken Thompson** (1943 - )  
  American electrical engineer and computer scientist

- **Dennis Ritchie** (1941 - 2011)  
  American computer scientist

Unix was originally written in assembly code and rewritten in C language in 1973.

## Key Characteristics of Unix

- **Simplicity and Modularity:**  
  Unix is known for emphasizing simplicity and modularity. It follows the **"Unix philosophy"** of doing one thing well with small, specialized tools that combine for complex tasks.

- **Open-source Nature:**  
  Many Unix-like operating systems, such as Linux, are open-source and have large communities of developers and users contributing to their development and improvement.
```

---

```markdown
# OS - GNU/Linux

## Key Figures

### Linus Torvalds (1969 -)
- Finnish-American software engineer.
- Created and led the development of Linux, first released in 1991.

### Richard Stallman (1953 -)
- American free software movement activist and programmer.
- Launched the GNU Project in September 1983 to write a Unix-like computer operating system composed entirely of free software.

## Core Concepts

- **GNU/Linux**: 
  - GNU software components, originally developed for Unix, were ported to Linux, creating the bundle product known as GNU/Linux.

- **Dominance in Markets**: 
  - GNU/Linux dominates the server market, the smartphone market (through Android OS), and the embedded computers market (such as Raspberry Pi OS).

- **Ubuntu**:
  - A popular GNU/Linux distribution composed mostly of free and open-source software.

```

---

```markdown
# OS - Windows

## Key Individuals

- **Bill Gates (1955 - )**
  - American businessperson, investor.
  - Co-founded Microsoft.

- **Paul Allen (1953 - 2018)**
  - American businessperson, investor.
  - Co-founded Microsoft.

## Microsoft and Windows

- **Windows**: A family of operating systems.
  - Created and developed by **Microsoft Corporation**.
  - The first version, **Windows 1.0**, was released in **1985**.

## Images

- The page includes images of two individuals discussed:
  - One image is of an individual in a suit with glasses.
  - Another image is of a different individual also wearing a suit and glasses.
```

---

```markdown
# OS Functions

## Process Management
- **Function**: Controls the execution of programs.
  - **Activities**: 
    - Loading instructions and data into main memory.
    - Managing input/output (I/O) devices and file initializations.
    - Handling multitasking and scheduling.

## Resource Management
- **Function**: Allocates and manages computer resources.
  - **Resources**:
    - Memory
    - CPU time
    - Input/Output devices
  - **Purpose**: To support various software applications.

## User Interface
- **Function**: Provides a user-friendly interface.
  - **Interfaces**:
    - Graphical User Interfaces (GUI)
    - Command-Line Interfaces (CLI)

## File System Management
- **Function**: Manages file storage, organization, and access.
```

---

```markdown
# OS - Process Management

When a program is to be executed, the OS loads its instructions into memory and directs the CPU to run it. Thus, a **process** is created.

## A process is:

- **A program in execution.**
- **An instance of a program running on a computer.**
- **The entity that can be assigned to and executed on a processor.**
- **A unit of activity characterized by:**
  - **A sequence of instructions**
  - **A current state**
  - **An associated set of system resources**

### Key Concepts:

- **Execution**: The process involves the CPU processing the loaded instructions.
- **Instance**: Each running program is a separate instance, maintaining its own state.
- **Processor Assignment**: Processes are managed by the OS to utilize the CPU effectively.
- **System Resources**: Memory, I/O devices, and other resources are allocated to processes.

### Understanding Process:

- A process is dynamic, encompassing all operations performed for an executing program.
- It is distinct from a program, which is a static set of instructions.
- System resources include CPU time, memory allocations, and I/O capabilities tailored for process needs.
```

---

```markdown
# OS - Multitasking

OS _clever scheduling_ allows running **multiple processes at the same time on a single CPU**.

- Some instructions can take several clock cycles to complete (e.g., memory instructions, I/O instructions, etc.).
- During the execution of those instructions, the CPU is idle.

➡️ **The OS can put processes “to sleep” and allow the next program to run.**

In this way, we can have:
- One process running calculations,
- Another printing out data,
- Another reading data from secondary storage.

➡️ **Multitasking** allows a computer to **run multiple processes concurrently**, creating the illusion that multiple tasks are being executed simultaneously.
  - The OS **switches** between them rapidly, **sharing CPU time and other resources**.
```

---

```markdown
# OS - Multitasking and Memory

Each process needs to be in RAM memory.

- We don’t want to lose a program's data when the OS switches to another process.

---

Different processes can be loaded into RAM memory at the same time.

- The OS **allocates** each program into its own block of memory.

## Example

| Memory addresses | Allocated to  |
|------------------|---------------|
| 0-999            | Program A     |
| 1000-1999        | Program B     |
| 2000-2999        | (not allocated) |
| ...              | ...           |

### Diagram

- **Program A**
  - Address 0: Data `10001101`
  - Address 1: Data `10111101`
  - Address 999: Data `00001100`

- **Program B**
  - Address 1000: Data `11001101`
  - Address 1999: Data `10001101`

This diagram illustrates how memory is allocated to different programs by assigning specific memory addresses to each program. Each program is given its unique range of addresses to prevent data loss or conflict when multiple processes are loaded into RAM simultaneously.
```

---

```markdown
# OS - Virtual Memory

## Core Concept

- **Virtual Memory**: An OS technique allowing programs to be allocated in non-sequential blocks of memory. This enables efficient use of RAM and allows the system to run larger applications than the physical memory might support.

## Key Components

1. **Memory Blocks**:
   - Programs are divided into several blocks.
   - These blocks do not need to be contiguous in memory.

2. **Page Tables**:
   - The system utilizes page tables to map virtual addresses to physical addresses within non-sequential blocks.

## Example Structure

- **Memory Allocation Example**:

  | Memory addresses | Allocated to  |
  |------------------|---------------|
  | 0-999            | Program A     |
  | 1000-1999        | Program B     |
  | 2000-2999        | (not allocated)|

- **Diagram Explanation**:
  - Programs A and B have their data stored in non-contiguous memory blocks.
  - `Program A` might use addresses 0-999 and 2000-2999 (discontinuous).
  - `Program B` uses a separate block 1000-1999.
  
- **Address Mapping in Diagram**:
  - **Program A**:
    - Starts at address 0x0000 with data `10001101`.
    - Continues later at address 0x07CF with data `10001101`.
  - **Program B**:
    - Starts at address 0x03E7 with data `00001100`.

## Key Arguments and Reasoning

- **Efficiency**: By using virtual memory, systems maximize the use of available physical memory, avoid memory fragmentation, and enable smooth multitasking.
- **Scalability**: Virtual memory supports the execution of processes that require more memory than physically available, enhancing scalability and flexibility.
```

---

```markdown
# OS - Virtual Memory

OS can allocate programs in **non-sequential blocks** of memory.

- The OS **virtualizes** program memory locations to hide complexity.
- The **virtual memory location** of any program is sequential and starts at address **0**.

## Example

| Physical Memory Addresses | Virtual Memory Addresses | Allocated to  |
|---------------------------|--------------------------|---------------|
| 0-999                     | 0-999                    | Program A     |
| 1000-1999                 | 0-999                    | Program B     |
| 2000-2999                 | 1000-1999                | Program A     |
| ...                       | ...                      | ...           |

## Diagram Explanation

- **Program A**
  - Block of data stored at different physical addresses but seen as sequential from virtual perspective:
    - Physical: `0x0000`, `0x0001` 
    - Virtual: Continuous addresses starting at `0x0000`

- **Program B**
  - Block of data stored and accessed the same sequentially:
    - Physical: Different address block, e.g., `0x03E7`, `0x03E8`
    - Mapped to a new virtual address starting again from `0x0000`

- **Program A (additional block)**
  - Another portion starts at a different physical address but appears as continuing from the virtual memory perspective:
    - Physical: `0x07CF`, `0x07D0`
    - Virtual: Continues as seen from prior allocation.

This system allows multiple programs to appear as if they operate within their own continuous block of memory while being scattered across physical memory, facilitating efficient memory use and isolation.
```

---

```markdown
# OS - Virtual Memory

The OS and the CPU handle the virtual-to-physical memory remapping automatically.

- **Dynamic Memory Allocation:** This mechanism allows programs to have flexible memory sizes.

Virtual memory offers tremendous flexibility to the OS in running multiple processes simultaneously.

## Example:

| Physical Memory addresses | Virtual Memory addresses | Allocated to |
|---------------------------|--------------------------|--------------|
| 0-999                     | 0-999                    | Program A    |
| 1000-1999                 | 0-999                    | Program B    |
| 2000-2999                 | 1000-1999                | Program A    |
| ...                       | ...                      | ...          |

### Question:
If program B requests memory location 42, which memory location will be read by the processor?

- **Answer:** 1042
```

---

```markdown
# OS - File System

The OS-file system manages how data is stored, organized, and accessed on **secondary storage devices** (non-volatile memory).

The file system is organized as a **hierarchical**, or **tree-structure** approach.

![File System Diagram](image/path)

## Key Concepts

- **Root/Master Directory**:
  - The topmost directory in the hierarchy.
  - Contains a number of **user directories**.

- **User Directories**:
  - Can contain subdirectories and files.
  - Each user directory can have its own hierarchy of subdirectories and files.

- **Subdirectories and Files**:
  - Any directory in the system may include entries for subdirectories and files.
  
## Pathways

- **Absolute Path**:
  - A full address path from the root directory to the file.
  - Represents the unique location of a file in the system.
  
- **Working Directory**:
  - Refers to the current directory.
  - Files can be identified relative to this directory using a shorter path.

### Diagram Description

- The diagram illustrates a hierarchical file system structure.
- The **Master Directory** branches out into multiple **Subdirectories**.
- Each Subdirectory can further branch into additional subdirectories or end in files.
```

---

```markdown
# OS - File System

## Core Concepts

- **File Systems** organize data and manage how files are stored and retrieved on a disk. 
- **Paths** are used to locate files within the system, of which there are two types: absolute paths and relative paths.

## Definitions

- **Absolute Path**: This specifies the full path to a file or directory from the root directory `/`.
  - Example: `/home/Desktop/S8.pdf` is the absolute path to the file `S8.pdf`.

- **Relative Path**: This specifies a path relative to the current directory.
  - Example: From the `home` directory, the relative path to `S8.pdf` is `./Desktop/S8.pdf`.

## Diagram Explanation

The diagram illustrates a simple file system structure:

- The root directory is denoted by `/`.
- Under the root, there are several main directories: `home`, `usr`, `tmp`, etc.
- Within the `home` directory:
  - Subdirectories include `Music`, `Desktop`, and `Pictures`.
  - The `Desktop` directory contains files such as `Ex.doc` and `S8.pdf`.

## Example Paths

- **Absolute Path Example**:
  - To access `S8.pdf` from anywhere in the filesystem: 
    - Use: `/home/Desktop/S8.pdf`
    
- **Relative Path Example**:
  - Assuming the current directory is `home`: 
    - To access `S8.pdf`, use: `./Desktop/S8.pdf`

With an understanding of absolute and relative paths, navigating a file system becomes more efficient, allowing precise access and management of files.
```

---

```markdown
## OS - File System

The OS-File system provides an **abstraction** to physical storage devices.

- **Users and applications** interact with files and directories using user-friendly names and paths rather than addressing physical sectors or blocks on secondary storage devices.

- **Applications and users** can perform file-related operations such as creating, opening, reading, writing, and deleting files easily.
```

---

```markdown
# OS - Security and Access Control

The OS enforces security policies, controls user access to system resources, and manages privileges to ensure that only authorized users or processes can perform specific actions.

- **Regular User**: 
  - Have limited privileges 
  - Can perform everyday tasks on the system
  - Examples of activities:
    - Running applications
    - Creating files
    - Accessing their own files and directories

- **Administrator (root on Unix-like systems)**: 
  - Have elevated privileges
  - Can perform administrative tasks 
  - Examples of activities:
    - Installing software
    - Configuring system settings
    - Managing user accounts
```

---

```markdown
# OS - Interaction

Users and applications need to interact with the OS.

- **Users use the shell or Graphical User Interface (GUI):**
  - Graphical elements such as windows, icons, menus, and buttons provide a visually intuitive way for users to interact with the operating system.

## Examples of Operating System Interfaces

1. **Example 1:**
   - Screenshot of an OS interface showing a dock with various system and application icons.
   
2. **Example 2:**
   - Screenshot of a desktop environment with a taskbar and various application windows and shortcuts.

3. **Example 3:**
   - Screenshot displaying a desktop with a graphical design element and application shortcuts in the sidebar.

These examples illustrate different styles of graphical user interfaces that facilitate user interaction with the system.
```

---

```markdown
# OS - Interaction

Users and applications need to interact with the OS.

## User Interaction

- **Shell or Graphical User Interface (GUI)**
  - **Graphical Elements**: Includes windows, icons, menus, and buttons.
  - **Purpose**: Provides a visually intuitive way for users to interact with the operating system.

## Program Interaction

- **Application Program Interfaces (API)**
  - **Function**: Enables applications to utilize services and functionality provided by the OS.
  - **Mechanism**: Invokes the OS's internal code.

## Diagrams and Examples

- **GUI Example**: 
  - **Image Description**: Shows typical GUI elements such as maps and location icons.

- **API Example**: 
  - **Image Description**: Displays a print dialogue interface, indicating interaction with a printer service.
  - **Key Elements**: 
    - Printer settings
    - Print range options
    - Output format (PDF, Postscript, SVG)
```

---

```markdown
# System Software

- **System Software** is software providing a **platform or medium for other software to run**

  - **Operating Systems**
    - System software to **manage hardware resources** and **other softwares**

  - **Utility Programs**
    - System software to **abstract I/O interfaces**
    - System software to **abstract programming**
```

---

```markdown
# I/O Devices - Peripherals

- **Peripherals**: Devices connected to a computer that allow interaction between users and machines. They serve as the interface through which users input data and receive output from the computer.

- In a computer with a **“Von Neumann” architecture**, the CPU interfaces with peripherals to manage input and output operations, allowing seamless communication between hardware and software.

## Von Neumann Architecture Scheme

- **Central Processing Unit (CPU)**:
  - **Control Unit**
  - **Arithmetic/Logic Unit**
  
- **Memory Unit**

- **Input Device**
  - Connects to the CPU to input data.

- **Output Device**
  - Receives data from the CPU to provide output to the user.
  
![Von Neumann architecture scheme](link_to_diagram_if_needed)

This diagram illustrates the relationship between the CPU, memory unit, input devices, and output devices, demonstrating how the Von Neumann architecture facilitates communication and processing within a computer system.
```

---

```markdown
# I/O Devices - Peripherals

- **Peripherals** are devices connected to a computer that allow **interaction between users and machines**. They serve as the interface through which users input data and receive output from the computer.

- In a computer with a **"Von Neumann" architecture**, the **CPU interfaces with peripherals** to manage **input and output** operations, allowing seamless communication between hardware and software.

### Diagram

- **Headphones**: Example of an audio output device.
- **Old Computer Setup**: Represents traditional input (keyboard, mouse) and output (monitor) devices.
- **Printer**: Example of a peripheral for document output.
```

---

```markdown
# I/O Devices - Peripherals

- **Peripherals**: Devices connected to a computer that allow **interaction between users and machines**. Serve as the interface through which users input data and receive output from the computer.

- In a computer with a **"Von Neumann" architecture**, the **CPU interfaces with peripherals** to manage input and output operations, allowing seamless communication between hardware and software.

- Early interfacing with peripherals involved **low-level programming**, requiring developers to have an **in-depth understanding of the hardware specifics** for each device.

- The diversity of peripheral models led to **interoperability challenges**, as developers often faced difficulties ensuring their code worked seamlessly across different devices.
```

---

```markdown
# Device Drivers

Device drivers are **specialized programs** that serve as **intermediaries between software applications and hardware peripherals**.

## Software Abstraction:
- They provide a **software abstraction layer**, enabling easier interaction with hardware through **APIs (Application Programming Interfaces)**.

## Standardized Communication:
- They allow programmers to **communicate with common input and output hardware** using **standardized mechanisms**.
- Serve as **interoperability solutions** that ensure different software applications can work seamlessly with diverse hardware components.

## Importance of Device Drivers:
- Device drivers are **essential system software components** that **abstract hardware interactions**, ensuring that software can efficiently utilize the capabilities of **peripherals**.

**Outcome:**

- Computers become **general-purpose and accessible tools**.
- Programmers can leverage diverse hardware effectively, enhancing overall **system functionality and user experience**.
```

---

```markdown
# System Software

- **System Software**: Software providing a platform or medium for other software to run

  - **Operating Systems**
    - System software to **manage hardware resources** and **other software**

  - **Utility Programs**
    - System software to **abstract I/O interfaces**
    - System software to **abstract programming**
```

---

```markdown
## Abstracting Programming

Programs are lists of individual operations, called **instructions**.

- **Purpose:** Instruct the **computer** what actions to perform to solve a **human-defined** problem.
  - These instructions need to be represented by **0s and 1s**.

### Machine Language or Machine Code

- **Definition:** Sequences of 0s and 1s, instructing the computer what actions to perform at the **hardware** level.
- **Design Requirement:** Instructions must be designed with an **understanding of the CPU microarchitecture**.

- **Role of ISA:** The Instruction Set Architecture (ISA) defines the **encoding scheme** for a family of CPUs (having equivalent microarchitectures):
  - Defines **how software interacts with hardware** to execute instructions.

Example:

- **Binary Code:** `00011101`
  - **Opcode:** `LOAD_A`
  - **Memory Location:** `0xD`

### Program to Add 2 Numbers

1. Take first operand
2. Take second operand
3. Add first and second operands
4. Output the result
```

---

```markdown
# Programming Languages

## Machine Language or Machine Code

- **Definition**: Sequences of 0s and 1s, instructing the computer what actions to perform at the hardware level.
- **Example**: `00011101`

## Assembly Code

- **Definition**: Instructions with operation names, operands, and memory addresses, mapping one-to-one to machine code instructions.
- **Example**: `LOAD_A 0xD`

---

- **HW-Specific**: Machine and assembly code are hardware specific.

---

## High-Level Language Code

- **Definition**: Strong abstraction from the details of the hardware with a well-defined syntax and strict rules.
- **Example**: `c = a + b # Python statement`

---

- **HW Abstracted**: High-level language code abstracts from hardware specifics.

## Pseudocode

- **Definition**: Informal, abstract, high-level description of the steps defining a program.
- **Example**: 
  1. Take first operand
  2. Take second operand
  3. Add first and second operands
  4. Output the result
```

---

```markdown
# Assemblers, compilers and interpreters

**Reusable helper programs** whose inputs are text-based instructions and whose outputs are the corresponding binary instructions → *translators*.

## Source Code

- **Assembly Code**
  - `ADD 00 01`  
  - Processed by: **Assembler**
  
- **High-Level Code**
  - `int a = b + c;`
  - Processed by: **Compiler**
  
- **High-Level Code**
  - `a = b + c`
  - Processed by: **Interpreter**

## Result

- **Low-Level Machine Code**
  - `10000001`
```

---

```markdown
# Assemblers, compilers and interpreters

## Core Concepts

**Reusable helper programs**  
- Inputs: text-based instructions  
- Outputs: corresponding binary instructions  
- Known as **translators**.

### Source Code Translation

1. **Assembly Code**  
   - **Assembler**: Translates assembly code into low-level machine code.

2. **High-Level Code**
   - **Compiler**: Converts entire high-level code into low-level machine code.
   - **Interpreter**: Translates and executes high-level code one instruction at a time, producing low-level machine code.

## Key Reasoning

- Assemblers, compilers, and interpreters are types of **system software**.
- They **abstract programming from hardware details**, simplifying development by hiding unnecessary complexities.

- By using these tools, computers become **general-purpose and accessible**. This allows programmers to effectively utilize the processing power of modern computers.
```

---

```markdown
# Programming Pioneers

## Kathleen Booth (1922–2022)
- **Background**: British computer scientist and mathematician.
- **Contribution**: Wrote the first assembly language in 1951.
- **Significance**: Pioneered the development of assembly languages, which are low-level programming languages used for controlling the hardware directly.

---

## Alick Gleenie (1925–2003)
- **Background**: British computer scientist.
- **Contribution**: Developed Autocode in 1952.
- **Significance**: Autocode is regarded by many as the first ever computer compiler. Compilers are programs that translate high-level code into machine code that can be executed by the computer.

---

## Grace Hopper (1906–1992)
- **Background**: American computer scientist, mathematician, and United States Navy rear admiral.
- **Contributions**:
  - First to devise the theory of machine-independent programming languages.
  - Designed a high-level programming language (A-0).
  - Wrote the first compiler converting English terms into machine code in 1952.
- **Significance**: Her work led to the development of high-level programming languages, which enable programmers to write instructions in a language that is easier for humans to understand.

---

### Images

**Photo 1**: Depicts an individual working with early computing hardware, showcasing the technological environment of the time.

**Photo 2**: Illustrates a person wearing a U.S. Navy uniform, indicating a connection to military and technological advancements.

---
```

---

```markdown
# Programming Pioneers

## Key Concepts

- **First Computer "Bug" (1947)**
  - The term "bug" refers to a flaw or error in a computer program or system.
  - The log book from 1947 captures the **first actual case of a "bug"** being found.
  - The physical "bug" was a moth stuck in a relay of the computer.

## Details from the Log Book

- **Date and Time Entries**
  - **9/9 (9:00 AM)**: Auton started.
  - **10:00 AM**: Auton stopped due to problems.
  - **11:00 AM**: Started Cosine Tape (Sine check).

- **Notable Entry at 3:45 PM**
  - Relay #70 Panel F had a moth in the relay.
  - This event is recorded as the "First actual case of bug being found."

## Photo Content

- **Log Book Photo**
  - Visual documentation includes handwritten notes and the insect taped to the log book page.

- **Portrait**
  - Image of an individual in a military uniform, possibly related to the document or historical context.

## Historical Context

- This event demonstrates the early days of computer science and the origins of a now-common term in programming.
- Recognizes the foundational work of pioneers in the computing field who encountered and documented early challenges.

```

---

```markdown
# Programming Languages

## High-level Languages
- **Portable and architecture-independent**
- **Resemble to human language**: strong abstraction from the details of the hardware with a well-defined syntax and strict rules.
  - **Example**: `c = a + b` // Python statement
- **Classified according to programming paradigm** (procedural, object-oriented, functional,...)

## Low-level Languages
- **Architecture-specific (not portable)**
- **Assembly Code**: Instructions with operation names, operands and memory addresses, mapping one-to-one to machine code instructions.
  - **Example**: `LOAD_A 0x0D`
- **Machine Language or Machine Code**: Sequences of 0s and 1s, instructing the computer what actions to perform at the hardware level.
  - **Example**: `00011101`
```

---

```markdown
# High-level Programming Languages

## Interpreted Languages

- **Program Source Code**: This is the original form of code written by the programmer in a high-level language.
- **Interpreter**: A program that reads and executes the source code directly. It interprets the code line by line at runtime, translating it to machine code.
- **Output**: The result of executing the interpreted code.

**Diagram Explanation**:
- Flow: Source Code → Interpreter → Output
- Interpreted languages do not produce an intermediate object code. They are suitable for dynamic and interactive environments.

## Compiled Languages

- **Program Source Code**: The original code written by the programmer.
- **Compiler**: A program that translates the source code into object code (machine code) before execution. This process is done once and can be reused.
- **Program Object Code**: The compiled code that can be executed by the computer’s processor without further translation.
- **Executor**: Runs the object code to produce the final output.
- **Output**: The result of executing the compiled code.

**Diagram Explanation**:
- Flow: Source Code → Compiler → Object Code → Executor → Output
- Compiled languages produce an object code, which can be executed multiple times. They are often used for performance-oriented applications.

**Key Points**:
- **Interpreted languages** are generally slower due to line-by-line execution.
- **Compiled languages** tend to perform better as they execute pre-compiled code.
- Choosing between interpreted and compiled languages depends on the application's needs—whether it's more dynamic or performance-critical.
```

---

```markdown
# Python

- **High-level, general-purpose, interpreted programming language.**
  - Each instruction must match the exact sequence of 0s and 1s that the computer can understand

- **Powerful, easy and user-friendly**
  - It provides an intuitive syntax for beginners, it is as powerful as major competitors, its versatility and readability make it an excellent tool for computational problem-solving

- **Industry standard**
  - Python is currently the industry standard across tech fields

- **Open-source - Abundant documentation**
  - Anyone can contribute to its development. The Python community is very active. Extensive online resources are available for easy troubleshooting

- **Rapid application development** in various domains and on most platforms

- **Modular**
  - Provides a large collection of standard modules that can be used as a foundation for developing programs
```

---

```markdown
# Python

**Guido van Rossum** (31 January 1956): Dutch programmer best known as the creator of the Python programming language.

## Background

- In December 1989, Van Rossum was seeking a "hobby" programming project to occupy his time during the Christmas holiday as his office was closed.

- He decided to write an interpreter for a "new scripting language" he had conceptualized:
  - The language was intended as a descendant of ABC, aiming to appeal to Unix/C hackers.

- The name **"Python"** was chosen due to:
  - Van Rossum's slightly irreverent mood.
  - His admiration for "Monty Python's Flying Circus."

## Reference

- "Foreword for 'Programming Python' (1st ed.)"

![Guido van Rossum Image](attached-image) (Image not translatable to markdown)
```

---

```markdown
# Using Python

- Two ways of using the Python interpreter:

  - **Command-line mode**
    - Commands instruct the interpreter to do something.
    - Commands are written directly in the command line.
    - **Diagram**:
      - **Python commands** ➔ **Python Interpreter** ➔ **output**

  - **Script mode**
    - Sequence of instructions stored in a file with `.py` extension → python program.
    - **Diagram**:
      - **Python Program Source code** ➔ **Python Interpreter** ➔ **output**
```

---

```markdown
# Python Statements

- **Statement**: A single line of code that performs a specific action or task; it is an **instruction** that a Python interpreter can execute.

## Basic Types of Instructions/Statements:

- **Assignment**: Assigning a value to a variable.
  
- **Input**: Obtaining data from the keyboard, files, or another device.

- **Output**: Displaying data on the screen, sending it to a file, or any other device.

- **Mathematical Operations**

- **Conditional Execution**

- **Iterative Execution**
```

---

```markdown
# Python Simple Program

## Python Program: Source Code

```python
x = 3
y = 4
z = 3 + 4
```

- A simple Python program that assigns the values 3 and 4 to variables `x` and `y`. It then computes `z` as the sum of `x` and `y`.

## Flow of Execution

1. **Python Interpreter:** Translates the Python source code into assembler code.
   
   ### Assembler Code:
   ```
   MOV 3 0x0A
   MOV 4 0x0B
   LOAD_A 0x0A
   LOAD_B 0x0B
   ADD A B
   STORE_B 0x0C
   ```

   - **MOV 3 0x0A**: Move the value `3` into the memory address `0x0A`.
   - **MOV 4 0x0B**: Move the value `4` into the memory address `0x0B`.
   - **LOAD_A 0x0A**: Load the value from address `0x0A` (3) into register `A`.
   - **LOAD_B 0x0B**: Load the value from address `0x0B` (4) into register `B`.
   - **ADD A B**: Add the values in registers `A` and `B` and store the result in register `B`.
   - **STORE_B 0x0C**: Store the content of register `B` into memory address `0x0C`.

2. **Operating System:** Executes the machine code generated from the assembler code.

   ### Machine Code:
   ```
   00...10
   10...01
   00...00
   11...00
   01...10
   10...11
   ```

## RAM Structure

- The RAM diagram represents how the assembler instructions and data are stored.
  
  ### Data | Address:
  
  | Instruction  | Data  | Address |
  |--------------|-------|---------|
  | MOV 3 0xD    |       | 0x0     |
  | MOV 4 0xE    |       | 0x1     |
  | LOAD_A 0xD   |       | 0x2     |
  | LOAD_B 0xE   |       | 0x3     |
  | ADD A B      |       | 0x4     |
  | STORE_B 0xC  |       | 0x5     |
  | HALT         |       | 0x6     |
  |              |       | 0x7 - 0x9|
  |              |       | 0xA     |
  |              |       | 0xB     |
  |              | 3     | 0xD     |
  |              | 4     | 0xE     |
  |              | 7     | 0xF     |

- **HALT**: Marks the end of execution.
- Memory addresses `0xD`, `0xE`, and `0xF` store the values `3`, `4`, and `7` respectively, with `7` being the result of the addition.

## Key Concepts

- **Interpreter and Assembler**: Converts high-level language to machine-understandable code.
- **Registers**: Small storage locations within the CPU used during instruction execution.
- **Memory Addressing**: Uses hexadecimal notation to reference locations in RAM.
- **Instructions**: Basic operations performed by the CPU like moving data, loading values, and arithmetic operations.
```

---

```markdown
# Questions?

---

## Concept: Asking Questions

The prompt on the slide, "Questions?" acts as a transition point for engaging with an audience, focusing on clarification and deeper understanding of the previously discussed content.

### Importance of Questions

- **Clarification**: Questions allow for clarification of complex topics.
- **Engagement**: Facilitates interaction, ensuring participants are active.
- **Understanding**: Helps assess the audience's understanding of the material.
- **Feedback**: Provides feedback to the presenter on effectiveness.

### Strategies for Effective Questions:

1. **Open-Ended Questions**:
   - Encourage expansive discussion and critical thinking.

   **Example**: "What are your thoughts on implementing these strategies?"

2. **Closed Questions**:
   - Useful for checking facts or understanding.

   **Example**: "Did everyone understand the main concept discussed?"

3. **Reflective Questions**:
   - Prompt reflection and personal connection to topics.

   **Example**: "How would this theory apply to your current project?"

4. **Hypothetical Questions**:
   - Stimulate imagination and problem-solving skills.

   **Example**: "What if we applied this model to an international context?"

---

## Concept: Continuous Improvement

The phrase "Do Good. Do Better." suggests a philosophy of continuous improvement and striving for excellence.

### Key Elements:

- **Incremental Improvement**:
  - Encourages small, consistent enhancements over time.

  **Example**: Implementing weekly reviews to gauge progress and identify areas for improvement.

- **Excellence**:
  - Setting high standards and striving to exceed them.

  **Example**: Regularly updating processes based on the latest research and best practices.

- **Learning and Adaptation**:
  - Emphasizing the importance of learning from experiences and adapting accordingly.

  **Example**: Conducting post-project assessments to learn from successes and failures.

### Practical Application:

- **Setting Goals**:
  - Establish clear, measurable goals to track improvement.
  
- **Feedback Loops**:
  - Use feedback from peers and stakeholders to make informed adjustments.

---

---

*Note: This slide serves as a prompt for discussion and reflection on the topics covered in the presentation.*
```

---

```markdown
# Bibliography

- **Stallings, W.** *Operating Systems Internals and Design Principles*, Ninth Edition 2021. ISBN-13: 9780137516742

### Key Concepts and Explanations

1. **Operating Systems Internals**:
   - Understanding the core components and mechanisms of operating systems.
   - Analysis of kernel operations, including process management and memory handling.
   
2. **Design Principles**:
   - Exploration of the architectural aspects of operating systems.
   - Emphasis on modularity, performance optimization, and scalability.
   
3. **Process Management**:
   - Concepts of process states, life cycle, and scheduling algorithms.
   - Examples of process synchronization and communication.

4. **Memory Management**:
   - Techniques for memory allocation and paging.
   - Virtual memory mechanisms and their efficiency.

5. **Device Management**:
   - Overview of I/O systems and device drivers.
   - Handling of interrupts and DMA in operating systems.
   
6. **File Systems**:
   - Structure and management of file systems and databases.
   - File system interfaces and implementation techniques.
   
7. **Security and Protection**:
   - Examination of security models and access control.
   - Methods for protecting data and resources.

### Examples and Key Arguments

- **Examples of Scheduling Algorithms**:
  - First-Come, First-Served (FCFS)
  - Shortest Job First (SJF)
  - Round Robin (RR)
  
- **Explanation of Virtual Memory**:
  - Illustrates the abstraction of using more memory than physically available through techniques like paging.

### Important Formulas and Descriptions

- **Page Replacement Algorithms**:
  - Methods for efficient memory usage, such as Least Recently Used (LRU).

### Recommended Diagrams

- **Process State Diagrams**:
  - Visual representation of process lifecycle, showcasing transitions between states like Running, Sleeping, and Terminated.

- **Memory Management Schemes**:
  - Graphical depiction of paging and segmentation to enhance understanding of memory allocation.

This documentation provides insights into operating systems' core principles and design, essential for mastering system architecture and functionality.
```
