# Assignment4

```markdown
# Assignment 4 Guidelines

## Computing Foundations

---

### Core Concepts and Explanations

- **Topic Overview**: Present a comprehensive understanding of foundational computing concepts relevant to the course material.
  
- **Key Objectives**:
  - Develop problem-solving skills using computational methods.
  - Understand and apply computing principles to practical scenarios.

### Definitions

- **Algorithm**: A step-by-step procedure for solving a problem or accomplishing a task.

- **Data Structure**: A method of organizing and storing data to enable efficient access and modification.

### Formulas and Their Meaning

- **Big O Notation**: Describes the performance or complexity of an algorithm:
  - `O(1)`: Constant time complexity.
  - `O(n)`: Linear time complexity.
  - `O(n^2)`: Quadratic time complexity.

### Examples

- **Sorting Algorithms**: Explore different algorithms like Merge Sort and Quick Sort.
  - **Merge Sort**: Divides the data into smaller arrays, sorts and merges them. Complexity is `O(n log n)`.
  - **Quick Sort**: Selects a 'pivot' and partitions the data around it, repeating the process on sub-arrays. Average complexity is `O(n log n)`.

### Key Arguments or Reasoning

- **Importance of Algorithm Efficiency**: Efficient algorithms save time and resources, crucial for handling large datasets.

- **Choosing the Right Data Structure**: Selecting appropriate data structures impacts the efficiency of algorithms significantly.

### Detailed Descriptions of Graphs, Charts, or Diagrams

- **Diagram: Comparison of Sorting Algorithms**:
  - Illustrates the performance differences between algorithms in various scenarios, emphasizing best and worst-case complexities.
  - Graph axes: `Input Size` (x-axis) vs `Time` (y-axis), with curves denoting different algorithms.

---
```

---

```markdown
# Computer Architecture

## 1. Memory and Addressing

### Questions:

a. **How many bytes can a 64 KiB RAM store?**

   - 64 KiB = 64 x 1024 bytes = 65,536 bytes.

b. **If the memory is byte-addressable, how many unique addresses are needed to access all memory locations?**

   - For byte-addressable memory, the number of unique addresses required is the same as the number of bytes, which is 65,536 addresses for 64 KiB.

c. **How many bits are required to define a memory address?**

   - To calculate the number of bits, use the formula for binary logarithm: \( \text{Number of bits} = \log_2(\text{Number of addresses}) \).
   - \( \log_2(65,536) = 16 \). Therefore, 16 bits are required.

## 2. Statement Evaluation: True or False

a. **Memory holds both data and instructions.**

   - **True.** Memory stores both data and the instructions for processing those data.

b. **The ALU is capable of performing arithmetic and logic operations on data.**

   - **True.** The Arithmetic Logic Unit (ALU) performs mathematical, logical, and decision operations.

c. **A processor register is a quickly accessible location in the CPU that consists of a small amount of fast storage.**

   - **True.** Registers provide a location for quick data storage and retrieval within the CPU.

d. **The control unit manages the flow of data within the CPU.**

   - **True.** The control unit directs operations of the processor and its interaction with memory and input/output devices.

e. **The instruction cycle of a processor consists of the Fetch, Decode, and Execute phases.**

   - **True.** These are the main stages in processing an instruction.

f. **The clock speed of a CPU is measured in bytes per second.**

   - **False.** CPU clock speed is measured in Hertz (Hz), indicating cycles per second.

g. **The CPU (Central Processing Unit) is responsible for executing instructions and performing calculations.**

   - **True.** The CPU executes program instructions and performs arithmetic and logic operations.

h. **CPU cores in a multi-core processor can execute instructions independently and in parallel.**

   - **True.** Multi-core architectures allow simultaneous execution of instructions, improving performance.

i. **All CPUs, regardless of architecture or design, execute the same instructions in exactly the same way.**

   - **False.** Different architectures (e.g., x86, ARM) have different instruction sets.

## 3. Analysis of a Computing Device

### Questions about Personal Device:

a. **What kind of CPU does the device have? (Include the model and manufacturer if possible.)**

   Example: Intel Core i7-9700K.

b. **Is the CPU 32-bit or 64-bit?**

   - Example: 64-bit.

c. **Does the CPU have L1, L2, or L3 cache?**

   - Example: Yes, 32 KB L1 cache, 256 KB L2 cache, and 12 MB L3 cache.

d. **What is the CPU's clock frequency?**

   - Example: 3.6 GHz.

e. **How many cores does the CPU have?**

   - Example: 8 cores.

f. **What is the Instruction Set Architecture (ISA) of the CPU?**

   - Example: x86-64.

g. **What type and amount of main memory (RAM) does the device have?**

   - Example: 16 GB DDR4 RAM.

h. **What input/output (I/O) devices are available on the device?**

   - Example: Keyboard, touchscreen, camera, USB ports.
```

---

```markdown
### Gated Latch Circuit Analysis

#### Gated Latch Circuit Diagram
- The circuit includes logic gates for data input and write enable, resulting in a data output of 1 bit.

#### Configuration Steps
For each configuration:
- **Output values of each logic gate** should be determined.
- The initial state of the gated latch for **Configuration 1** is as shown in the image (all input, stored, and output values are 0).
- For each subsequent configuration, use the **output state** from the previous configuration as the new initial state.

#### Configurations
1. **Config 1:**
   - Data input = 1
   - Write enable = 1

2. **Config 2:**
   - Data input = 0
   - Write enable = 0

3. **Config 3:**
   - Data input = 1
   - Write enable = 0

4. **Config 3:**
   - Data input = 0
   - Write enable = 1

#### Questions:
- **How many times has the memory cell been read?**
- **How many times has the memory cell been written to?**

### Design of Logic Circuit

#### Requirements
Design a logic circuit using AND, OR, and NOT gates to process a 4-bit input and yield a 1-bit output:
- The circuit outputs 1 if the 4-bit input corresponds to the **ADD opcode (1000)**.
- Outputs 0 otherwise.

#### Tasks
a. **Truth Table:**
   - Complete for all possible 4-bit input combinations.
   
b. **Logic Circuit Design:**
   - Use the completed truth table to design the logic circuit with the appropriate gates.
```

---

```markdown
### Instruction Cycle and Processor Specifications

#### 6. Instruction Cycle
- **a. What is an instruction cycle?**  
  An instruction cycle is the process by which a computer retrieves a program instruction from its memory, determines what actions the instruction describes, and carries out those actions.

- **b. Main Phases Involved:**
  1. **Fetch:** Retrieve an instruction from memory.
  2. **Decode:** Determine what the instruction is.
  3. **Execute:** Perform the intended operation.

- **c. Component Responsible:**
  - The Control Unit is responsible for initiating the instruction cycle.

#### 7. Hypothetical 5-bit Processor
- **a. Maximum Number of Distinct Instructions:**
  - With 2 bits for the opcode, the processor can support \(2^2 = 4\) distinct instructions.

- **b. Maximum Physical Addressable Memory:**
  - With 3 address bits, the memory capacity is \(2^3 = 8\) addresses.

- **c. Bits for Instruction Address Register:**
  - Requires 3 bits to address the 8 different memory locations.

- **d. Bits for Instruction Register:**
  - Requires 5 bits as each instruction is 5 bits long.

#### 8. Writing Instructions for a Program
- **Task:** Load a data value from memory address 0x12, increment it by one, and store it in memory address 0x11.

  - **Using Assembly Code:**
    1. `LOAD_A 0x12` – Load the value from address 0x12 into register A.
    2. `INCREMENT_A` – Increment the value in register A by one.
    3. `STORE_A 0x11` – Store the incremented value back to address 0x11.

  - **Using Machine Code:**
    1. `00010012` – Load instruction with 4-bit opcode `0001` and 8-bit address `00010010`.
    2. `0101xxxx` – Increment instruction with 4-bit opcode `0101` and register ID.
    3. `01000011` – Store instruction with 4-bit opcode `0100` and 8-bit address `00010001`.

- **Example Calculation:**
  - Given memory address 0x12 content is `01101011` (107 in decimal).
  - Increment `01101011` by one: `01101100` (108 in decimal).
  - The content of memory address 0x11 will be `01101100`.

#### Instructions Table

| Instruction Name | Description                                 | 4-bit Opcode | RAM Address or Registers ID |
|------------------|---------------------------------------------|--------------|-----------------------------|
| LOAD_A           | Read RAM location into register A           | 0001         | 8-bit RAM address           |
| LOAD_B           | Read RAM location into register B           | 0010         | 8-bit RAM address           |
| INCREMENT_A      | Increment the content of register A by one  | 0101         | 8-bit register ID           |
| INCREMENT_B      | Increment the content of register B by one  | 0111         | 8-bit register ID           |
| STORE_A          | Write from register A into RAM location     | 0100         | 8-bit RAM address           |
| STORE_B          | Write from register B into RAM location     | 1000         | 8-bit RAM address           |

**Table 1: Instructions Table**
```
