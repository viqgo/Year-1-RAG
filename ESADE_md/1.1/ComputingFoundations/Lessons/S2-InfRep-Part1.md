# S2-InfRep-Part1

```markdown
# Computing Foundations: Information Representation

### Core Concepts and Explanations

- **Information Representation:**  
  The method by which data and instructions are formatted and stored in a computer system.

- **Binary Data:**  
  Describes the use of binary digits (0 and 1) to represent data. The fundamental language of computers.

- **Data Types:**  
  Different kinds of data that can be identified in programming languages such as integers, floats, characters, and booleans.

### Definitions

- **Bit:**  
  The smallest unit of data in a computer, represented by a 0 or 1.

- **Byte:**  
  A group of 8 bits. 

### Formulas and Their Meaning

- **Binary to Decimal Conversion:**  
  To convert a binary number to a decimal:
  \[
  \text{Decimal} = \sum_{i=0}^{n} \text{bit}_i \times 2^i
  \]
  Where \( \text{bit}_i \) is the bit at position \( i \).

- **Decimal to Binary Conversion:**  
  By dividing the decimal number by 2 repeatedly and recording the remainder, from the last to the first remainder, you get the binary equivalent.

### Examples

- **Binary to Decimal Example:**  
  Binary 1011 is equivalent to Decimal:
  \[
  1 \times 2^3 + 0 \times 2^2 + 1 \times 2^1 + 1 \times 2^0 = 8 + 0 + 2 + 1 = 11
  \]

- **Decimal to Binary Example:**  
  Decimal 13 is equivalent to Binary:
  - 13 / 2 = 6, remainder 1
  - 6 / 2 = 3, remainder 0
  - 3 / 2 = 1, remainder 1
  - 1 / 2 = 0, remainder 1

  Binary: 1101

### Key Arguments or Reasoning

- **Efficiency in Data Storage:**  
  Binary representation is efficient for electronic storage and processing because it aligns directly with the on-off nature of electronic circuits.

- **Universal **Numeration System:**  
  Binary is a base-2 numeral system that can represent any form of data, making it universally applicable and crucial for computer architecture.

- **Importance of Data Types in Programming:**  
  Using correct data types enhances processing efficiency and memory management.

### Detailed Descriptions of Graphs, Charts or Diagrams

No specific graphs or charts are provided in this content.

---

By laying the foundation of how information is represented in computing through binary data and different data types, students are prepared to understand more advanced computing concepts that build on these fundamentals.
```

---

```markdown
# Principles of Computing

## Core Concepts
- **Computing** focuses on **information processes**.
- These processes are carried out mechanically via **symbol manipulation**.

> **Note:** Computation involves the manipulation of symbols.

## Symbol Manipulation

- **Definition:** A mechanical process where symbolic structures are taken as **input**, broken apart, compared, and reassembled to form an **output** based on a **procedure**.

### Example Process
- **Input:** `x = 4+8+15+42+42`
- **Procedure (P):** Computes the sum of these numbers.
- **Output:** `x = 108`

## Computer Science

- **Field Overview:** Involves computation carried out by computers, focusing on **information processes** with two main components:

  1. **Representations:**
     - Use of symbols (e.g., 0s and 1s).

  2. **Procedures:**
     - Sequence of rules for symbol manipulation.
     - Implemented as **algorithms/programs**.
```

---

```markdown
# Information Processes

1. **Identify/define a problem** that needs to be solved.

2. **Represent/encode information** using symbols.

3. **Process** the symbols according to procedures.

4. **Interpret/decode** the result to extract new information.

## Diagram: Ball Trajectory

- **Illustration**: A diagram showing the trajectory of a ball. The path is depicted as a parabola starting from a player kicking the ball.
- **Axes**: Labeled as `x` (horizontal) and `y` (vertical).

### Problem Example

- **Question**: What total distance will the ball travel?

### Formula

- **s = √(x² + y²)**
  - `s`: Represents the distance.
  - `x`: Horizontal displacement, given as 6 meters.
  - `y`: Vertical displacement, given as 3 meters.

### Calculation

- **Given**: 
  - `x = 6 m`
  - `y = 3 m`
  
- **Procedure**: Substitute the values into the formula:
  - \( s = \sqrt{6^2 + 3^2} = \sqrt{36 + 9} = \sqrt{45} \approx 6.7 \, \text{meters} \)

### Conclusion

- **The ball will travel approximately 6.7 meters.**
```

---

```markdown
# Computer Science, Again

- **Use of computers** to perform computations
- Fundamentally about **information processes**

## Computer Science Studies

- **How to represent information**
- **How to design programs** to apply **procedures/algorithms**

...in order to **effectively** use computers for performing computations
```

---

```markdown
# How is Information Represented in Computers?

## Core Concepts and Explanations

- **Binary System**: Information in computers is represented using the binary system, which comprises only two numbers: 0 and 1. This is due to the digital nature of computers, where each bit can be in one of two states.

- **Bits and Bytes**: 
  - **Bit**: The smallest unit of data in computing, which can have a value of either 0 or 1.
  - **Byte**: A group of 8 bits, which can represent 256 different values (2^8).

- **Data Representation**: 
  - **Numbers**: 
    - Integer numbers use binary coding directly.
    - Floating-point numbers represent real numbers using a scientific notation in binary.
  - **Characters**: Characters are stored using standards like ASCII or Unicode, where each character is assigned a unique binary number.
  
- **Images, Videos, and Sound**: 
  - Images are represented by pixels, where each pixel's color is stored as a binary value.
  - Videos use a series of images (frames) and additional binary data for sound tracks.
  - Sound is stored digitally by sampling an analog input and representing the samples as binary data.

## Examples

- **Binary Representation**:
  - Integer **5** in binary is represented as `101`.
  - The character **'A'** in ASCII is represented as `01000001` (binary).

- **Formula Application**:
  - For binary to decimal conversion, use the formula:
    - \[ \text{Decimal} = \sum_{i=0}^{n} b_i \times 2^i \]
    - Example: Convert binary `110` to decimal: (1×2^2) + (1×2^1) + (0×2^0) = 6

## Key Arguments or Reasoning

- Computers use binary because it is reliable in representing two distinct states (on/off, true/false) with physical devices like transistors.
- This digital representation supports error checking and correction, making computing systems robust and reliable.

## Additional Notes

- **Encoding Standards**:
  - ASCII encodes 128 specific characters using 7-bit binary numbers.
  - Unicode extends this to encompass a far more extensive range of characters and symbols globally, offering multiple encoding forms such as UTF-8.

By understanding these binary representations, we unlock how computers process all forms of digital information.
```

---

```markdown
# Information

---

## Def. Information, n.

- **Knowledge communicated** [...]  
  [Oxford English Dictionary, [Link](https://www.oed.com/search/dictionary/?scope=Entries&q=information)]

- **Message contents**, which when **interpreted**, or perceived by our senses, causes certain **mental responses**  
  [Foundations of Computer Science. 2021]

- Information is **data** that has been **organized, structured, or processed** in a **meaningful** way to convey **knowledge**, facts, or insights  
  [ChatGPT-3]

- Information is **data** that has been **processed, organized, or structured** in a way that makes it **meaningful and useful**  
  [ChatGPT-5]

---

**Information is knowledge that needs to be represented/encoded into some form for its use—transmission, storage, manipulation, etc.**
```

---

```markdown
# Information Use

- **Information** is abstract/virtual
- To measure, store, process, or transmit it, we need concrete physical media or devices
- To use information, it must first be quantified/digitized: **represented using symbols**
- This process, **represent/encodes** information into **data**.

## Examples of Representing Information:

### 1. Vinyl Record
- Analog storage of music
- Represents sound waves as physical grooves on the record

### 2. Wristwatch (Analog)
- Represents time using hands on a clock face

### 3. Digital Watch
- Represents time as numbers on a digital display

### 4. Radio
- Transmits sound through radio waves
- Converts signals into audio using speakers

### 5. Mobile Phone with Earbuds
- Digitally stores music
- Represents sound waves in digital formats like MP3

### 6. Scales
- **Analog Scale**: Represents weight through needle movement
- **Digital Scale**: Represents weight as numbers on a display
```

---

```markdown
# Information Representation; Data

There exists plenty of **types of data**…

- **Numbers**
- **Texts**
- **Colors**
- **Images**
- **Audio**
- **Videos**
- …

… and many ways to **represent it**.

These include both **analog** and **digital** primary approaches.
```

---

```markdown
# Analog Approach

- **In analog approaches**, data is represented by **continuous physical quantities**.

  - Physical devices serve as models for the real world, capturing and replicating **continuous variations** in data.

## Pros

- **Human readable**
- **Intuitive continuous representation of data**

## Cons

- **Creating a common device to use any data type would be difficult** → no universal device is possible.
- **Inaccuracy of the components** (continuity is always approximated).
- **Inaccuracy of the computation**
- **Difficult or impossible reproducibility**
```

---

```markdown
# Digital Approach

- **Digital Approaches**: Data is represented by **discrete symbols**.

  - **Simplification**: 
    - Reality is simplified into a finite set of **analog values**.
    - Physical devices model information using a fixed set of **discrete symbols** representing those values.

  - **Pros**:
    - **Simplest Representation**: Everything is represented in terms of a set of symbols.
    - **Versatility**: Common devices can be used for different types of data.
    - **High Accuracy**: Ease of differentiating between symbols.

  - **Cons**:
    - **Human Readability**: Digital data is not always human-readable.
    - **Approximation**: Continuous phenomena are approximated, resulting in a **discrete representation** of continuous data.
```

---

```markdown
# Digital Approach Using 2 Symbols

- **Digital Approaches**: Data can be represented by only **2 discrete symbols**.
  - Reality is **simplified** into a finite set of **analog values**.
  - Physical devices model information using **two discrete symbols**, whose combinations can represent those values.

## Information Theory

- Any data type can be represented with just **2 symbols**.
```

---

```markdown
## Digital Approach Using 2 Symbols

### Core Concepts

- **Digital Approaches**
  - Data is represented using only **2 discrete symbols**.

- **Simplification of Reality**
  - Reality is transformed into a finite set of analog values.
  - Physical devices model information using two discrete symbols.
  - Combinations of these symbols can represent the analog values.

### Pros

- **Simplest Representation**
  - Everything is represented using only 2 symbols.

- **Flexibility of Devices**
  - Common devices can handle different types of data.

- **High Accuracy**
  - Easy to differentiate between two symbols.

- **Ease of Building Computational Machines**
  - Devices capable of having two distinct states can function as computational devices.

### Cons

- **Human Readability**
  - Not always human-readable format.

- **Approximation of Continuous Data**
  - Original continuous data is approximated.
  - Discrete representation of continuous phenomena.
```

---

```markdown
# Computers Approach

## Binary Digital Approach for Internal Information Representations:

- **Data Representation:**
  - Data is represented as a collection of binary digits, or **bits**, which can be either **0** or **1**.

- **Fundamental Unit:**
  - A bit is the **fundamental unit of information** in a computer’s internal information representation.

## Non-Binary Digital Approach for External Information Representations:

- **External Representation:**
  - To present information to humans, computers use various digital formats to represent data, including:
    - Texts
    - Images
    - Audios
    - Videos
    - Etc.

---

To handle different information representations, computers must encode and decode data as needed.
```

---

```markdown
# How are numbers represented internally in computers?

## Core Concepts and Explanations

Computers use binary number systems to represent numbers internally. This is due to their reliance on switches and transistors that can only be in one of two states: on or off.

## Definitions

- **Binary System**: A base-2 numeral system which uses two symbols, typically 0 and 1. 

## Internal Representation

1. **Integers**: 
   - Represented using fixed number of bits.
   - Positive and negative integers can be represented using various methods such as:
     - **Signed Magnitude**: Uses one bit for the sign (0 for positive, 1 for negative) and the rest for the value.
     - **Two's Complement**: Most common method for representing signed integers, provides easy arithmetic operations and a unique representation for zero.
 
2. **Floating Point Numbers**: 
   - Represents real numbers.
   - Consists of three parts: a sign bit, an exponent, and a fraction (mantissa).
   - Follows the IEEE 754 standard.

## Formulas and Their Meaning

- **Two's Complement Representation**: 

  To find the negative of a number:
  1. Invert all bits.
  2. Add one to the least significant bit.

- **Floating Point Representation**:

  \[
  \text{Value} = (-1)^{\text{sign}} \times 1.\text{fraction} \times 2^{\text{exponent}}
  \]

  - **sign**: Determines positivity or negativity of the number.
  - **fraction**: Provides precision.
  - **exponent**: Determines the scale.

## Examples

1. **Binary to Decimal Conversion**:

   - Binary `1011` is \(1 \times 2^3 + 0 \times 2^2 + 1 \times 2^1 + 1 \times 2^0 = 11\) in decimal.

2. **Two's Complement**:

   - To find \(-5\): 
     - 5 in binary: `0101`
     - Invert bits: `1010`
     - Add 1: `1011` (which equals \(-5\) in two's complement)

## Key Arguments or Reasoning

- **Advantages of Two's Complement**:
  - Simplifies hardware for arithmetic operations.
  - Eliminates need for separate subtraction instructions.
  - Symmetrical range around zero.

- **Accuracy in Floating Point Representation**:
   - Provides a way to represent very small and very large numbers.
   - Trade-offs between precision and range.

## Detailed Descriptions of Any Graphs, Charts, or Diagrams

(No graphs, charts, or diagrams present in this content.)

```

---

```markdown
# Revisiting the Decimal System

- **Decimal Digits Representation**
  - We use decimal digits to represent numbers.
  - There are 10 symbols: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9.

## Example
### Consider the number 34:
- **What does 34 mean?**  
- **How can you decompose it?**

### Another example: 4728
- **How to decompose 4728?**

- **Understanding Base 10**  
  - The decimal system is based on **base 10**.
  - Each digit in the number is multiplied by 10 raised to a power corresponding to that digit's position.
```

---

```markdown
# First, Revisit the Decimal System

- **Decimal Fractions**: These are fractions using negative powers of 10.

  **Example**: Consider the number 0.256. How can you decompose it?  
  - Decomposition:  
    - \( 0.256 = 2 \times 10^{-1} + 5 \times 10^{-2} + 6 \times 10^{-3} \)

- **Numbers with Both Integer and Fractional Parts**: These have digits raised to both positive and negative powers of 10.

  **Example**: Consider the number 442.256. How can you decompose it?  
  - Decomposition:  
    - \( 442.256 = 4 \times 10^{2} + 4 \times 10^{1} + 2 \times 10^{0} + 2 \times 10^{-1} + 5 \times 10^{-2} + 6 \times 10^{-3} \)

```

---

```markdown
# Revisiting the Decimal System

### Decimal Representation of a Number

**Example:**
\[ 442.256 = (4 \times 10^2) + (4 \times 10^1) + (2 \times 10^0) + (2 \times 10^{-1}) + (5 \times 10^{-2}) + (6 \times 10^{-3}) \]

### Positional Chart

| Digit | 4   | 4   | 2   | 2     | 5        | 6            |
|-------|-----|-----|-----|-------|----------|--------------|
| Name  | 100s| 10s | 1s  | tenths| hundredths| thousandths |
| Weight| \(10^2\) | \(10^1\) | \(10^0\) | \(10^{-1}\) | \(10^{-2}\) | \(10^{-3}\) |
| Position | 2   | 1   | 0   | -1    | -2       | -3          |

### Positional Interpretation of a Decimal Number

- **Positions Represent Successive Powers of 10:**
  - Each position \(i\) is weighted by the value \(10^i\).
  
- **Most Significant Digit:**
  - The leftmost digit in a number.

- **Least Significant Digit:**
  - The rightmost digit in a number.

### General Decimal Representation

- A decimal number \(X\) can be denoted as:
  \[ X = \{...d_2, d_1, d_0, d_{-1}, d_{-2}, ... \} \]
  - Value of \(X\) is calculated by:
  \[ X = \sum (d_i \times 10^i) \]

This representation elucidates how each digit in a decimal number has a specific weight based on its position and contributes to the overall value of the number.
```

---

```markdown
# Positional Number Systems

- **Concept**: Numbers are represented by strings of symbols, i.e., sequences of symbols in a specific base.

- **Value Determination**: The value of each symbol depends on:
  - **Symbol itself**: Represented by \(d_i\).
  - **Position within the number**: Index \(i\).
  - **Base of the number system**: \(b\).

- **Details**:
  - The value of any **symbol \(d_i\)** is a symbol determined by the base \(b\): symbol in the range \([0, b-1]\).
  - Each symbol **position \(i\)** has an associated weight \(b^i\), where \(b\) is the base of the number system.
  - **General Form**: A number in a positional system is represented as \((\ldots d_2 d_1 d_0, d_{-1} d_{-2} \ldots)_b\).

- **Formula**:
  - Numbers are defined to have the value:

    \[
    \ldots + d_2b^2 + d_1b^1 + d_0b^0 + d_{-1}b^{-1} + d_{-2}b^{-2} + \ldots = \sum(d_i b^i)
    \]

- **Examples of Positional Number Systems**:
  1. **Decimal System**:
     - Base: 10
     - Digits as symbols in the range: [0, 9]
  2. **Octal System**:
     - Base: 8
     - Digits as symbols in the range: [0, 7]
  3. **Binary System**:
     - Base: 2
     - Digits as symbols in the range: [0, 1]
```

---

```markdown
# Some Positional Number Systems

- **The subscript** of a number indicates its **base**.
- When there is **no subscript**, we assume **base 10**.

| Base            | Symbols allowed         | Example of a number |
|-----------------|-------------------------|---------------------|
| Base 2          | 0, 1                    | 1011100<sub>2</sub> |
| **Binary**      |                         |                     |
| Base 3          | 0, 1, 2                 | 122<sub>3</sub>     |
| Base 8          | 0, 1, 2, 3, 4, 5, 6, 7  | 357<sub>8</sub>     |
| **Octal**       |                         |                     |
| Base 10         | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | 357           |
| **Decimal**     |                         |                     |

### Core Concepts

1. **Positional Number Systems:** Numerical systems where the position of a digit is significant in determining its value.

2. **Base or Radix:** The number of unique symbols (including zero) used to represent numbers in a positional numeral system.

3. **Binary (Base 2):** Uses symbols 0 and 1. Commonly used in computing.

4. **Ternary (Base 3):** Uses symbols 0, 1, 2.

5. **Octal (Base 8):** Uses symbols 0 to 7. It simplifies binary representations.

6. **Decimal (Base 10):** Most commonly used system, uses symbols 0 to 9.

### Examples

- **Binary Example:** 
  - `1011100<sub>2</sub>` translates to decimal as follows:

  ```
  1×2^6 + 0×2^5 + 1×2^4 + 1×2^3 + 1×2^2 + 0×2^1 + 0×2^0
  = 64 + 0 + 16 + 8 + 4 + 0 + 0 
  = 92
  ```

- **Ternary Example:** 
  - `122<sub>3</sub>` translates to decimal:

  ```
  1×3^2 + 2×3^1 + 2×3^0
  = 9 + 6 + 2 
  = 17
  ```

- **Octal Example:**
  - `357<sub>8</sub>` translates to decimal:

  ```
  3×8^2 + 5×8^1 + 7×8^0
  = 192 + 40 + 7 
  = 239
  ```

### Key Reasoning

- Positional number systems allow for a compact representation of numbers by utilizing the concept of base or radix.
- Changing the base changes the numeral system, which can simplify certain operations like computing binary systems.
- Understanding these systems is foundational in various fields such as computer science and mathematics.
```

---

```markdown
# Binary System

- **Positional System**: Utilizes **base 2**.
- Consists of **2 digits** as symbols: **0 and 1**.

## Interpretation of Symbols
- The symbols **0** and **1** in binary have the same meaning as in decimal:
  - \(0_2 = 0_{10}\)
  - \(1_2 = 1_{10}\)

## Positional Values
- In binary notation, each position of a number corresponds to a **power of 2**.

### Examples
- **Example 1**: Convert binary to decimal.
  - Binary: \(101_2\)
  - Binary: \(1010_2\)

## Counting in Binary
- Representation of numbers from binary to decimal:
  - \(0_2\): Decimal 0
  - \(1_2\): Decimal 1
  - \(10_2\): Decimal 2
  - \(11_2\): Decimal 3
  - \(100_2\): Decimal 4
```

---

```markdown
# How are numbers represented internally in computers?

- **Using bits and sequences of bits in the binary system**

## Core Concepts

### Binary System
- The binary system is a base-2 numeral system.
- It uses two symbols: `0` and `1`.
- Each digit in this system is called a bit.

### Bit
- A bit is the smallest unit of data in a computer.
- It represents a binary value, either `0` or `1`.

## Explanation

Computers represent numbers using bits in the binary system. These sequences of bits can represent any numerical value or data through a combination of `0`s and `1`s.

### Examples

1. **Decimal to Binary Conversion**

   - Decimal `2` is represented as `10` in binary.
   - Decimal `3` is `11` in binary.

2. **Binary Value Interpretations**

   - A single bit can store two possible values, 0 or 1.
   - Two bits can represent up to four values: 00, 01, 10, 11.

## Key Arguments

Binary representation is fundamental for computer operations because:

- **Simplicity**: It is easier for computers to handle two states (`on` and `off`).
- **Reliability**: Binary systems reduce the complexity and increase the reliability of hardware.

Understanding binary representation is crucial for computer science and digital electronics.

```

---

```markdown
# Computers Numbers Internal Representation

- **Core Concept:** Computers represent numbers using *units of digital information* and the *binary system*.

## Definitions

- **Bit:** 0 or 1 binary digit (symbol)
- **Byte:** Sequence of 8 bits
- **Binary System:** Positional system with base 2 and digits in the range [0, 1] as symbols

## Example

**Question:** How many positive values can we represent using 2 bits of digital information?

### Binary to Decimal Conversion Table

| Binary | Decimal |
|--------|---------|
| 00     | 0       |
| 01     | 1       |
| 10     | 2       |
| 11     | 3       |

## Additional Example

**Question:** In unsigned binary, what is the range of decimal positive integers that can be represented using 2 bits?
```

---

```markdown
# Computers Numbers Internal Representation

- **Computers represent numbers using units of digital information and the binary system**.

  - **Bit**: 0 or 1 binary digit (symbol).
  - **Byte**: Sequence of 8 bits.
  - **Binary system**: Positional system with base 2 and with digits in the range [0,1] as symbols.

  - **Example**: How many positive values can we represent using one byte of digital information?

- **Example**: In unsigned binary, what is the range of decimal positive integers that can be represented using one byte?

---

### Core Concepts:

1. **Bit and Byte**:
   - A bit is the most basic unit of digital data represented by a binary digit, which can be either 0 or 1.
   - A byte is composed of 8 bits and is a common measure for data storage.

2. **Binary System**:
   - It is a base-2 numeral system using two symbols: 0 and 1.
   - It's fundamental to computer systems where data is processed and stored digitally.

### Example Explanation:

- **Representing Values with One Byte**:
  - A byte contains 8 bits, so the number of different values it can represent is \(2^8 = 256\).
  - In the context of representing positive integers using unsigned binary:
    - The values range from 0 to 255.
    - Therefore, the range of decimal positive integers is from 1 to 255.

- **Unsigned Binary**:
  - Unsigned means only non-negative integers are represented.
  - This method is typically used when the possibility of negative numbers is not needed.
```

---

```markdown
## Converting from Binary to Decimal

### 1. Expand Using Positional Notation

\[ 
\ldots d_2 d_1 d_0 d_{-1} d_{-2} \ldots = \ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots
\]

### 2. Evaluate the Value from Its Decomposition

\[ 
\ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots = \sum_i (d_i b^i)
\]

- **Where**: 
  - \( d_i \) are the digits in position \( i \)
  - \( b \) is the base of the system

### Examples

- \( 10110_2 = \) 
- \( 111_2 = \) 
- \( 1100_2 = \) 
- \( 10_2 = \) 

### Base 2 Powers

| Base 2 Powers | Decimal |
|---------------|---------|
| \( 2^0 \)     | 1       |
| \( 2^1 \)     | 2       |
| \( 2^2 \)     | 4       |
| \( 2^3 \)     | 8       |
| \( 2^4 \)     | 16      |
| \( 2^5 \)     | 32      |
| \( 2^6 \)     | 64      |
| \( 2^7 \)     | 128     |
```

---

```markdown
# Converting from a number in base \( b \) to decimal

## Steps for Conversion

1. **Expand using positional notation**
   - Represent the number in base \( b \) as:
     \[
     \ldots d_2d_1d_0d_{-1}d_{-2} \ldots = \ldots + d_2b^2 + d_1b^1 + d_0b^0 + d_{-1}b^{-1} + d_{-2}b^{-2} + \ldots
     \]

2. **Evaluate the value from its decomposition**
   - Calculate the decimal value by evaluating the expression:
     \[
     \ldots + d_2b^2 + d_1b^1 + d_0b^0 + d_{-1}b^{-1} + d_{-2}b^{-2} + \ldots = \sum_i (d_i \cdot b^i)
     \]

### Explanation

- \( d_i \) are the digits in position \( i \).
- \( b \) is the base of the numerical system.

### Notes

- The conversion involves expanding the number using powers of the base and then calculating the sum.
- Each digit \( d_i \) is multiplied by the base \( b \) raised to the power of its position \( i \).

```

---

```markdown
# Converting from a Number in Base \( b \) to Decimal

## Process:

1. **Expand** using positional notation
   \[
   \ldots d_2 d_1 d_0 d_{-1} d_{-2} \ldots = \ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots
   \]

2. **Evaluate** the value from its decomposition
   \[
   \ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots = \sum_i (d_i b^i)
   \]
   - where \( d_i \) are the digits in position \( i \) and \( b \) is the base of the system

## Example:
- Convert \( 345_8 \) to decimal

## Base 8 Powers (for Reference)

| Base 8 powers | Decimal |
|---------------|---------|
| \( 8^0 \)     | 1       |
| \( 8^1 \)     | 8       |
| \( 8^2 \)     | 64      |
| \( 8^3 \)     | 512     |
| \( 8^4 \)     | 4096    |
| \( 8^5 \)     | 32768   |
| \( 8^6 \)     | 262144  |
| \( 8^7 \)     | 2097152 |
```

---

```markdown
# Converting from a Number in Base `b` to Decimal

## Core Concepts and Steps

1. **Expand using positional notation**

   \[
   \ldots d_2 d_1 d_0 d_{-1} d_{-2} \ldots = \ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots
   \]

2. **Evaluate the value from its decomposition**

   \[
   \ldots + d_2 b^2 + d_1 b^1 + d_0 b^0 + d_{-1} b^{-1} + d_{-2} b^{-2} + \ldots = \sum_i (d_i b^i)
   \]

   - Where `d_i` are the digits in position `i` and `b` is the base of the system.

## Example

- Convert \(1212_3\) to Decimal:

   - Use the base 3 powers from the table:
     - \(3^0 = 1\)
     - \(3^1 = 3\)
     - \(3^2 = 9\)
     - \(3^3 = 27\)

## Diagram: Base 3 Powers Table

| Base 3 Powers | Decimal |
|---------------|---------|
| \(3^0\)       | 1       |
| \(3^1\)       | 3       |
| \(3^2\)       | 9       |
| \(3^3\)       | 27      |
| \(3^4\)       | 81      |
| \(3^5\)       | 243     |
| \(3^6\)       | 729     |
| \(3^7\)       | 2187    |
```

---

```markdown
# Converting from Decimal to Binary

## Process

### Do the Reverse

1. **Factorise using positional notation**

   The formula for converting a number from decimal to binary involves positional notation:

   \[
   \ldots + d_2b^2 + d_1b^1 + d_0b^0 + d_{-1}b^{-1} + d_{-2}b^{-2} + \ldots = \ldots d_2d_1d_0d_{-1}d_{-2} \ldots 
   \]

   - Where \(d_i\) are the digits in position \(i\) and \(b\) is the base of the system (binary base = 2).

### Example

   Converting \(37_{10}\) (decimal) to binary:

   \[
   37_{10} = (1 \times 2^5) + (0 \times 2^4) + (0 \times 2^3) + (1 \times 2^2) + (0 \times 2^1) + (1 \times 2^0)
   \]

   Calculation Steps:
   - Subtract \(32\) from \(37\) (i.e., \(1 \times 2^5\)): Resulting in \(5\)
   - Subtract \(4\) from \(5\) (i.e., \(1 \times 2^2\)): Resulting in \(1\)
   - Subtract \(1\) from \(1\) (i.e., \(1 \times 2^0\)): Resulting in \(0\)

   Thus, \(37_{10} = 100101_2\).

## Base 2 Powers Table

| Base 2 Powers | Decimal |
|---------------|---------|
| \(2^0\)       | 1       |
| \(2^1\)       | 2       |
| \(2^2\)       | 4       |
| \(2^3\)       | 8       |
| \(2^4\)       | 16      |
| \(2^5\)       | 32      |
| \(2^6\)       | 64      |
| \(2^7\)       | 128     |

This table lists the powers of 2 and their equivalent decimal values, used in the conversion process.
```

---

```markdown
# Converting from Decimal to Binary

## Better Procedure!

- **Successively dividing** the number **by the base 2** until the **quotient** of the division is **0**.
- The **remainders** of the divisions represent the digits of the binary number **in inverse order**.

### Example:
| Number | Quotient | Remainder |
|--------|----------|-----------|
| 37     | 18       | 1         |
| 18     | 9        | 0         |
| 9      | 4        | 1         |
| 4      | 2        | 0         |
| 2      | 1        | 0         |
| 1      | 0        | 1         |

The remainders read in reverse order give the binary representation:
- \(37_{10} = 100101_{2}\)
```

---

```markdown
## Can we do math in binary?

### Core Concepts and Explanations

- **Binary System**: A numeral system that uses only two digits, 0 and 1. It is the foundation of all binary code, which is used in computer systems and digital electronics.

- **Importance in Computing**: Computers use the binary system to process data. Each binary digit reflects an on or off state that can be easily translated into electronic signals.

### Definitions

- **Bit**: The smallest unit of data in a computer, represented by a 0 or a 1.

- **Binary Number**: A number expressed in the binary numeral system.

### Formulas and Their Meaning

- **Binary Addition**: Similar to decimal addition but only involves the digits 0 and 1.

  - **Example**: 
    - 101 (which is 5 in decimal)
    - + 11 (which is 3 in decimal)
    - ------ 
    - 1000 (which is 8 in decimal)

- **Binary Subtraction, Multiplication, Division**: Follow similar principles to their decimal counterparts but respect binary numeral rules.

### Examples

- **Binary Addition Example**:
  
  | Binary   | Decimal |
  |----------|---------|
  | 0001     | 1       |
  | + 0010   | + 2     |
  | ------   | ------- |
  | 0011     | 3       |

### Key Arguments or Reasoning

- **Efficiency**: Binary arithmetic and logic are used in digital circuits, making processing efficient and error-free compared to human manual calculations.
  
- **Simplicity**: Its simple two-state system allows for easy implementation in hardware and software.

### Detailed Descriptions of Graphs, Charts, or Diagrams

- **None**: There are no graphical elements on this page related to the text content.
  
### Additional Insights

- **Real-World Usage**: All modern computers and digital systems operate using binary code due to its efficiency and ability to be implemented on electronic systems at a fundamental level.
```

---

```markdown
# Binary Maths: Addition of Binary Numbers

## 4 Rules
Understanding binary addition involves a few fundamental rules:

- **Rule 1**
  - 0 + 0 = 0
  
- **Rule 2**
  - 0 + 1 = 1
  
- **Rule 3**
  - 1 + 0 = 1
  
- **Rule 4**
  - 1 + 1 = 10
    - Result is 0, carry 1 to the next higher bit

## Note
- (*) Carry 1 indicates that when both bits are 1, a carry is generated and moved to the next significant bit.

## Example
To demonstrate binary addition, consider the following:

- **Addition**
  ```
    00110101
  + 10101100
  ```
  
- **Result**
  ```
    11100001
  ```

In the example above, individual bits are added following the rules outlined. Carries are moved to the next higher bit as necessary, ensuring correct addition of binary numbers.

## Practice Problem
Try adding the following binary numbers using the rules provided:

- **Problem**
  ```
    10011110
  + 0111110
  ```

Apply the rules and carry out the addition to find the result.
```

---

```markdown
# The Hexadecimal System

## Core Concepts and Explanations

The hexadecimal (or hex) system is a base-16 numeral system. It utilizes sixteen distinct symbols:

- The numbers 0 to 9 represent values zero to nine.
- The letters A to F represent values ten to fifteen.

### Conversion to Decimal

To convert a hexadecimal number to decimal, multiply each digit by 16 raised to the power of its position index, counting from right to left starting at zero.

**Example**: Convert `2F` from hexadecimal to decimal:

- 2F = (2 * 16^1) + (F * 16^0)
- F in hexadecimal is equivalent to 15 in decimal.
- Therefore, 2F = (2 * 16) + (15 * 1) = 32 + 15 = 47

### Conversion from Decimal

To convert a decimal number to hexadecimal, divide the decimal number by 16 and note the remainder as the least significant digit. Repeat the process with the quotient until it equals zero.

**Example**: Convert `47` from decimal to hexadecimal:

1. 47 ÷ 16 = 2 remainder 15
2. 2 ÷ 16 = 0 remainder 2
3. Therefore, 47 in decimal is 2F in hexadecimal.

### Key Uses

Hexadecimal is commonly used in computing and digital electronics because it can represent byte values (0 to 255) in shorthand. Each byte can be easily divided into two hexadecimal digits.

### Summary

The hexadecimal system is efficient for representing binary data in a more human-readable form, important in computer science for memory addresses, color codes in graphics, and data encoding.

```

---

```markdown
# Hexadecimal System

- **Positional System with Base 16**  
  - Consists of 10 digits + 6 letters as symbols:  
    **0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F**

  - **A, B, C, D, E, and F Represent**  
    - Values in the decimal numbering system as follows:  
      A = 10  
      B = 11  
      C = 12  
      D = 13  
      E = 14  
      F = 15

- **Compact Representation of the Binary System**  
  - Each hexadecimal digit corresponds to a group of four binary digits (bits).

### Examples

- **Binary to Hexadecimal Conversion**  
  - Ex: 10101110₂ = ?  
    - Split into groups of four bits: 1010 (A) and 1110 (E)  
    - Result: AE
  
  - Ex: 1100010₂ = ?  
    - Padding the left: 0110 (6) and 0010 (2)  
    - Result: 62

### Chart

| Hex | Decimal | Binary |
|-----|---------|--------|
| 0   | 0       | 0000   |
| 1   | 1       | 0001   |
| 2   | 2       | 0010   |
| 3   | 3       | 0011   |
| 4   | 4       | 0100   |
| 5   | 5       | 0101   |
| 6   | 6       | 0110   |
| 7   | 7       | 0111   |
| 8   | 8       | 1000   |
| 9   | 9       | 1001   |
| A   | 10      | 1010   |
| B   | 11      | 1011   |
| C   | 12      | 1100   |
| D   | 13      | 1101   |
| E   | 14      | 1110   |
| F   | 15      | 1111   |

```

---

```markdown
# Practice Exercises

## Option 1

**Task**: Choose two decimal numbers, convert them into **binary** representation, and add them. Then, convert the final result into a decimal number and verify the operation.

### Steps

1. **Select Decimal Numbers**: Begin by selecting any two decimal numbers, for example, 5 and 7.
   
2. **Convert to Binary**:
   - Convert each decimal number to binary:
     - 5 in binary is `101`.
     - 7 in binary is `111`.

3. **Addition in Binary**:
   - Add the binary numbers together:
     ```
         101
       + 111
       ------
        1100
     ```

4. **Convert Result Back to Decimal**:
   - Convert `1100` back to decimal to verify:
     - `1100` in binary equals `12` in decimal.

5. **Verify**: Check original decimal addition.
   - 5 + 7 = 12.

---

## Option 2

**Task**: Choose two binary numbers, convert them into **hexadecimal** representation, and add them. Then, convert the final result into a decimal number and verify the operation.

### Steps

1. **Select Binary Numbers**: Start by selecting any two binary numbers, for example, `1101` and `1011`.

2. **Convert to Hexadecimal**:
   - Group each binary number into groups of four:
     - `1101` into `D`
     - `1011` into `B`

3. **Addition in Hexadecimal**:
   - Add the hexadecimal numbers:
     ```
       D + B = 18 (in decimal)
     ```

4. **Convert Result Back to Decimal**:
   - The hexadecimal result must be verified by converting the whole binary addition to decimal and comparing:
     - `1101` is `13` and `1011` is `11`.
     - 13 + 11 gives 24, therefore in hexadecimal `18` equals this.

5. **Verify**: Ensure the operation is correct through both methods, confirming consistency.
```

---

```markdown
# What's Next?

## How is the information representation in digital computers?

- **How negative numbers are represented?**  
  - **Two's Complement Representation**: A method for encoding negative numbers in binary. It simplifies the design of computer arithmetic units and solves the issues of signed overflow.

- **How fractional numbers are represented?**  
  - **Floating-point form**: Used to represent real numbers that cannot be accurately represented as integers. Follows the IEEE standard and is composed of a sign bit, exponent, and significand (or mantissa).

- **How text is represented?**  
  - **ASCII code**: A character encoding standard for electronic communication. ASCII codes represent text in computers and other devices that use text.

- **And colors? Images? Videos?**  
  - Information about color and multimedia representation in computers involves various models and formats, such as RGB for colors, JPEG and PNG for images, and MPEG and AVI for videos.

## How the internal representation is converted to the external representation?

- The transformation process involves converting data stored within computer systems (internal representation) to formats that are understandable by humans (external representation). This can include the rendering of images, text decoding, and format conversion.

## What are the sizes and the limits of data representation?

- **Sizes**: Refers to the amount of storage required to represent data, with different data types having different sizes (e.g., 32-bit integers, 64-bit floating-point numbers).
- **Limits**: Highlight the maximum and minimum values that can be stored within a given data type. Understanding these helps in handling overflow and underflow conditions, ensuring data integrity.

```

---

```markdown
# Study Notes: Questions

## Key Concepts

- **Inquiry and Curiosity**
  - Engage actively by asking relevant questions.
  - Use questioning to deepen understanding of the subject matter.

## Core Principles

- **Effective Questioning Techniques:**
  - Open-ended questions to provoke thought and discussion.
  - Specific questions to clarify doubts.

## Guidelines for Asking Questions

- **Clarity:**
  - Ensure that your question is clear and concise.
  - Avoid ambiguity to get precise answers.

- **Relevance:**
  - Relate your questions to the topic or content being discussed.
  - Questions should aim to expand understanding, not divert the focus.

## Reflection

- **Intentional Inquiry:**
  - Reflect on the purpose of the question.
  - Consider how the answers will contribute to your learning goals.

## Application

- Practice asking questions in various scenarios:
  - During class discussions
  - In study groups
  - In practical applications or case studies

## Encouragement

- Remember the motto: **Do Good. Do Better.**
  - Strive for continuous improvement in your questioning technique and overall learning.
```
