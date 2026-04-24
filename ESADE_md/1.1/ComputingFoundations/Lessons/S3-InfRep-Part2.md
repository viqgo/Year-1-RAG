# S3-InfRep-Part2

```markdown
# Computing Foundations

## Information Representation - Part 2

**Bachelor in Business and Artificial Intelligence**  
Academic Year: 2025/2026

### Core Concepts

#### Information Representation
- Understanding how information is represented in computing systems.
- Focus on binary representation and other data formats.

### Definitions

- **Binary Representation**: The process of representing information using the binary (base-2) numeral system. This is crucial for computing since all digital systems depend on binary data.

### Key Concepts

#### Data Types
- Numeric (integers, floating-point)
- Characters and strings
- Booleans

#### Encoding Techniques
- ASCII and Unicode for characters.
- Efficient data storage and retrieval.
  
### Formulas and Their Meaning

- **Binary to Decimal Conversion**:
  \[
  \text{Decimal} = \sum_{i=0}^{n} b_i \times 2^i
  \]
  - Where \( b_i \) is the binary digit (0 or 1) and \( i \) is the position of the digit.

- **Floating-Point Representation**:
  - Consists of a sign bit, exponent, and mantissa.

### Examples

- **Binary Numbers**: `101` represents \( 1 \times 2^2 + 0 \times 2^1 + 1 \times 2^0 = 5 \).

### Key Arguments or Reasoning

- Importance of efficient data representation for processing speed and storage.
- The role of information theory in designing algorithms and data structures.

### Detailed Descriptions

#### Graphs, Charts, and Diagrams

- **Binary Tree Representation**: Used to efficiently store binary data, optimize search operations, and manage hierarchical data.

    - **Structure**:
      - Root Node: Starting point.
      - Leaf Nodes: Ending points with no children.
      - Internal Nodes: Nodes with at least one child.

- Visual depiction of a binary tree showing various operations like insertion, searching, and deletion of nodes.
```

---

```markdown
# Principles of Computing

**Computing** is fundamentally about **information processes**.   
**Information processes** can be carried out mechanically via **symbol manipulation**.

- **Information** needs to be **represented** for its use.

- Represented information is called **data**.

  - **Types of data**: numbers, texts, colors, images, audios, videos, ...

- **Any data type** can be represented with a **combination of 2 distinct symbols**.

  - A **bit** is the **smallest unit of information**.
```

---

```markdown
# Number Systems for Data Representation

Computing systems use different **number systems** for data representation, with the most fundamental being the **binary system**.

### Binary System

- **Definition**: A **positional number system** with base 2.
- **Symbols**: `{0, 1}`
- **Units**:
  - A **bit** can be 0 or 1.
  - A **byte** is a sequence of 8 bits.

- **Representation**:
  - `n` bits in unsigned binary can represent `2^n` positive integers, in the range `[0, 2^n-1]`.

- **Binary Addition Rules**:
  - `0 + 0 = 0`
  - `0 + 1 = 1`
  - `1 + 0 = 1`
  - `1 + 1 = 10`

### Hexadecimal System

- **Definition**: A **positional number system** with base 16.
- **Symbols**: `{0, ..., 9} ∪ {A, B, C, D, E, F}`

- **Relationship to Binary**:
  - A **compact form** of the binary system.
  - A hexadecimal symbol corresponds to a group of 4 binary digits (right to left).

### Information Representation Levels in Computers

- **Internal Information Representation**:
  - Data is represented using **forms** within the binary system.

- **External Information Representation**:
  - Data takes various **human readable forms**.
```

---

```markdown
## How is Information Represented in Computers?

### Let's continue with ...

---

### How are numbers represented internally in computers?

#### Integers

- **Concept**: Integers in computers are typically represented using binary numeral systems.
  
  - **Binary System**: Uses only two digits, 0 and 1, to represent all numbers.

- **Representation**:
  
  - **Unsigned Integers**: Only positive numbers including zero.
  
    - Example: `0001` in binary represents `1` in decimal.
    
  - **Signed Integers**: Allows representation of both positive and negative numbers.
    
    - Two’s complement is the most common method used for this representation.
    
- **Two's Complement**:

  - **Concept**: In a fixed number of bits, it’s a way to encode negative numbers seamlessly with unsigned numbers.
    
  - **Formula**:
    
    - In an N-bit system, a negative number `-x` is represented as `2^N - x`.
      
      - Example: In a 4-bit system, `-3` is represented as `16 - 3 = 13`; `0000` to `1111` represents `0` to `15`.
      
  - **Advantage**: Simplifies arithmetic operations like addition and subtraction by handling both positive and negative numbers uniformly.
    
---

```

---

```markdown
# Computers Integers Internal Representation

- **Integers** are positive and negative non-fractional numbers.

## Unsigned Binary

- Represents **non-negative integers** using forms like the simple binary form
  - **Binary**: the system
  - **Simple binary form**: a possible encoding
  - **Unsigned binary**: the interpretation

### Formula

With `n` bits, unsigned binary represents integers in the range \([0, 2^n - 1]\) using the simple binary form within the binary system.

## Example: What about Negative Numbers?

How would you represent positive *and* negative integers within the binary system?

- How do common mathematical forms represent negative numbers?
- How many distinct signs can an integer have?
- How many symbols are needed to encode the sign of an integer?
- How many symbols are there in the binary system?

```

---

```markdown
# Computers Integers Internal Representation

- **Integers** are positive and negative non-fractional numbers

### Unsigned Binary

- Represents **non-negative integers** using forms like the **simple binary form**.
  - **Binary**: the system
  - **Simple binary form**: a possible encoding
  - **Unsigned binary**: the interpretation

- With `n` bits, unsigned binary represents integers in the range `[0, 2^n – 1]` using the simple binary form within the binary system.

### Signed Binary

- Represents both, **positive and negative integers** using forms like the **two’s complement form**.
  - **Binary**: the system
  - **Two’s complement form**: a possible encoding
  - **Signed binary**: the interpretation

- With `n` bits, signed binary represents integers in the range `[?, ?]` using the two's complement form within the binary system.
```

---

```markdown
# The Two’s Complement Form

- The **most significant bit (MSB)** is used as a **sign bit**. It indicates whether the binary number is positive or negative:
  - **MSB = 1** for negative integers
  - **MSB = 0** for positive integers

  ![Important Note:](#)
  It is essential to fix the number of bits to represent signed integers consistently.

- A **positive integer** in the two’s complement form:
  - Has its MSB equal to **0**
  - Its form/encoding is the same as the **simple binary form** with a fixed number of bits

- A **negative integer** in the two’s complement form:
  - Has its MSB equal to **1**
  - Its form/encoding is done by:
    1. First representing the **absolute value** of the integer in simple binary form using as many bits as fixed 
    2. Then **applying the procedure for sign inversion**
```

---

```markdown
# Sign Inversion Procedure in Two’s Complement Form

## Procedure to Invert the Sign of a Number

To invert the sign of a number represented in two’s complement form:

1. **Flip all bits**: Change every `0` to `1` and every `1` to `0`.
2. **Add 1** to the flipped number, ignoring any extra bits to the left.

## Example: Representing -45 in Two's Complement Form Using 8 Bits (1 Byte)

### Step a: Represent the Absolute Value in Simple Binary Using 1 Byte

- **45** is represented as **0010 1101** in binary using 8 bits.

### Step b: Apply the Procedure for Sign Inversion

1. **Flip the bits**:
   - Original: `0010 1101`
   - Flipped: `1101 0010`

2. **Add 1** to the flipped number:
   - Flipped: `1101 0010`
   - Plus 1: 

     ```
     1101 0010
   +        1
   ---------
     1101 0011
     ```

- Therefore, **-45** is represented as **1101 0011** in two’s complement form.
```

---

```markdown
# The Two’s Complement Form

## Core Concepts

- **Two's Complement** is a method for representing signed integers in binary.

## Formulas and Definitions

- **Range of Representability** (using `n` bits in signed binary):
  - There are \(2^n\) possible values, including zero.
  - \(2^n - 1\) are non-null values.

- **Negative Range**: 
  - \([2^{n-1}, -1]\)
  - Represents numbers from `1111...1` (n bits) to `1000...0` (n bits).

- **Positive Range**:
  - \([0, 2^{n-1} - 1]\)
  - Represents numbers from `0000...0` (n bits) to `0111...1` (n bits).

- **Important Note**: There is one more negative value than positive value.

## Examples

| n   | Min value (-2<sup>n-1</sup>) | Max value (2<sup>n-1</sup> - 1) |
|-----|-------------------------------|----------------------------------|
| 4   | -8                           | 7                                |
| 8   | -128                         | 127                              |
| 16  | -32,768                      | 32,767                           |
```

---

```markdown
# Overflow Using a Form with Fixed Number of Bits

- **Overflow** occurs when the result of an operation exceeds the representable range, causing incorrect values due to the limitation of bits.

## Examples

- **Example 1:** Using two’s complement form and \( n = 4 \) bits, add 1 to number 7.

- **Example 2:** Using two’s complement form and \( n=4 \) bits, invert \( 1000_2 \).

```

---

```markdown
# Truncation Using a Form with Fixed Number of Bits

- **Truncation** occurs when the result of an operation exceeds the available bit-width, causing the higher-order bits to be discarded due to the limitation of bits.

## Example: Using Two's Complement Form

- **n=4 bits**, invert `0000₂`

  1. `0000₂ = 1111₂`  
     - The numerical inversion of `0000₂` yields `1111₂`.

  2. Addition:
     ```
     1111
   + 0001
   ------
    10000₂
     ```
     - **Result:** When adding `1111₂` and `0001₂`, the result is `10000₂`.
     
     - **Truncation:** Discard the extra bits and keep the first 4 bits.
       - **We discard:** extra bits (`10000₂` → `0000₂`)
       - **We keep:** the first 4 bits (`0000`)
     
     - **Interpretation:** Truncation allows to regularly represent the number 0 in two's complement form.

## Summary
- Truncation is essential in computing to manage operations that exceed bit-width limitations by discarding unnecessary higher-order bits.
- Maintaining a fixed bit-width ensures the accurate representation of numbers, especially in systems using two's complement to handle signed numbers.
```

---

```markdown
# Extension Using a Form with Fixed Number of Bits

**Extension** occurs when a represented value is adjusted to fit within a fixed number of bits by adding extra bits, while preserving its encoded value.

### Two Main Methods:

- **In Simple Binary Form:**
  - Extend by adding `0s` to the left.

- **In Two’s Complement Form:**
  - Extend by replicating the sign bit to the left.

### Binary and Value Representation Tables:

| Bits  | Unsigned Value | Signed Value |
|-------|----------------|--------------|
| 0000  | 0              | 0            |
| 0001  | 1              | 1            |
| 0010  | 2              | 2            |
| 0011  | 3              | 3            |
| 0100  | 4              | 4            |
| 0101  | 5              | 5            |
| 0110  | 6              | 6            |
| 0111  | 7              | 7            |
| 1000  | 8              | -8           |
| 1001  | 9              | -7           |
| 1010  | 10             | -6           |
| 1011  | 11             | -5           |

### Table Explanation:

- **Orange Box:**
  - Bits like `0000` to `0111` when interpreted as both unsigned and signed values show the same numbers for the unsigned values and positive numbers.

- **Green Box:**
  - Bits like `1100` to `1111` show higher unsigned values, but negative signed values, demonstrating the two's complement interpretation.
```

---

```markdown
### Practice Exercises

- **Objective**: 
  - Represent the given decimal values in signed binary using two’s complement with n = 8 bits.
  - Convert the resulting binary representations into the hexadecimal system.

#### Table of Values

| Decimal | Binary | Hexadecimal |
|---------|--------|-------------|
| 36      |        |             |
| -97     |        |             |
| 127     |        |             |
| 132     |        |             |
| -128    |        |             |
| 43      |        |             |
| -34     |        |             |
| -131    |        |             |
| -1      |        |             |

#### Key Concepts

- **Two's Complement**: A binary numbering system used to represent signed integers. The most significant bit determines the sign (0 for positive, 1 for negative).

- **8-bit Two's Complement**:
  - Can represent integers from -128 to +127.
  - Process for negative numbers:
    1. Write the positive version in binary.
    2. Invert all bits (0 to 1 and 1 to 0).
    3. Add 1 to the least significant bit.

- **Hexadecimal System**: Base-16 number system using digits 0-9 and letters A-F.

#### Examples:

1. **Decimal 36**:
   - **Binary**: 
     - Convert: 36 in binary is `00100100`.
   - **Hexadecimal**:
     - Group into 4-bits: `0010 0100`
     - Convert to Hex: `24`

2. **Decimal -97**:
   - **Binary**:
     - Convert +97 in binary: `01100001`
     - Invert: `10011110`
     - Add 1: `10011111`
   - **Hexadecimal**:
     - Convert to Hex: `9F`

3. **Decimal 127**:
   - **Binary**:
     - Convert: 127 in binary is `01111111`.
   - **Hexadecimal**:
     - Group into 4-bits: `0111 1111`
     - Convert to Hex: `7F`

4. **Decimal 132 (Out of Range)**:
   - Note that 132 cannot be represented in 8-bit two's complement. The range is from -128 to +127.

#### Additional Notes

- **Overflow**:
  Handling numbers outside the -128 to +127 range requires a larger bit count.

- **Conversion Methodology**:
  Consistently use bit manipulation and conversion techniques for accurate results in both binary and hexadecimal formats.

Use these exercises to practice converting between number systems, understanding two’s complement, and sharpening binary and hexadecimal conversion skills!
```

---

```markdown
# Practice Exercises

- First, represent the given decimal values in signed binary using two’s complement with n = 8 bits. Then, convert the resulting binary representations into the hexadecimal system.

## Representable Range of Integers
- The range is \([-2^{n-1}, 2^{n-1}-1]\) which corresponds to \([-128, 127]\) for n = 8 bits.

  - **Negative Range \([-128, -1]\):** from `1000 0000` to `1111 1111`
  - **Positive Range \([0, 127]\):** from `0000 0000` to `0111 1111`

| Decimal | Binary     | Hexadecimal |
|---------|------------|-------------|
| 36      | 0010 0100  | 0x24        |
| -97     | 1001 1111  | 0x9F        |
| 127     | 0111 1111  | 0x7F        |
| 132     | OVERFLOW   | -           |
| -128    | 1000 0000  | 0x80        |
| 43      | 0010 1011  | 0x2B        |
| -34     | 1101 1110  | 0xDE        |
| -131    | OVERFLOW   | -           |
| -1      | 1111 1111  | 0xFF        |
```

---

```markdown
# Binary Maths: Subtraction of Binary Integers

- **Concept**: 
  - In decimal, subtracting x1 and x2 is equivalent to adding x1 and -x2.
  - In binary using the two’s complement form, this is also true.

- **Key Points**:
  - We know how to perform **binary addition**.
  - We know how to perform **sign inversion**.
  - Therefore, we know how to **subtract**.

## Example

**Task**: Perform the following operations in binary using the two’s complement form with n = 8 bits:

1. \(17 - 12 = ?\)

2. \(33 - 45 = ?\)
```

---

```markdown
## How is information represented in computers?

- **How are numbers represented internally in computers?**
  - **Integers**
  - **Real numbers**

```

---

```markdown
# Computers Real Numbers Internal Representation

## Core Concepts

- Real numbers have **integer** and **fractional part**.

### Integer Part Representation

- The integer part can be represented using **binary forms**.

### Fractional Part Representation

- The fractional part can also be represented using **binary forms**.

### Fractional Point Challenge

- The **fractional point** cannot be represented using binary forms.

### Establishing a Convention

- We need to establish an **unambiguous convention** for the placement of the fractional point.
  
  - **Solution**: We use the **normalized scientific notation**.

## Summary

To handle real numbers in computing, both parts of a real number (integer and fractional) can utilize binary representation. However, representing the fractional point itself requires a specific convention to ensure consistency across computations. Normalized scientific notation is typically used to achieve this unambiguity.
```

---

```markdown
# The Normalized Scientific Notation

- **Most Significant Digit**:
  - Only the **most significant non-zero digit** is before the fractional point.

- **Placement of Digits**:
  - The rest of digits are **after the fractional point**.

- **Resultant Number**:
  - The resultant number is **multiplied** by the base of the numerical system, raised to the **power of the number of positions** the point must be shifted to restore the original value.

- **Formula**: 
  - ![Normalized Scientific Notation Formula](image)
  - `±d_MSD`, `d_f`, `d_f`, `d_f` … `d_f` × `b^E`

## Examples

- **Decimal Example**:
  - `2315 = 2.315 × 10^3`

- **Binary Example**:
  - `1001_2 = 1.001_2 × 2^3`

## Floating Point Representation

- **Format**: 
  - `±1, fff…f × 2^eee.e`

- **Components**:
  - **Sign (S)**: 
    - Represents the sign of the number.
  - **Mantissa**: 
    - Consists of the **fraction (F)** part.
  - **Exponent (E)**:
    - Indicates the power to which the base (`2` for binary) is raised.
```

---

```markdown
# Floating Point Representation

## Core Concepts

- **Floating Point Representation**: A way to represent real numbers in computers using a format similar to scientific notation.

## Definitions and Explanations

- **Sign Bit**: 
  - Determines the sign of the number.
  - `0` for positive, `1` for negative.

- **Fraction/Mantissa Bits**: 
  - Determine the precision of the number.
  - In a simple binary form: \( F_{\text{min}} \leq F \leq F_{\text{max}} \)
  - Where \( F_{\text{min}} = 0 \) and \( F_{\text{max}} = 2^n - 1 \).

- **Exponent Bits**: 
  - Determine the range of representation.
  - In binary using `n` bits with excess bias form, bias = \( 2^{n-1} - 1 \).
  - \( E_{\text{min}} \leq E \leq E_{\text{max}} \)
  - Two exponents reserved for special cases: \( E = 0...0 \) for zero, and \( E = 1...1 \) for infinite.
  - \( E_{\text{min}} = -2^{n-1} + 1 \) and \( E_{\text{max}} = 2^{n-1} - 1 \).

## Formula and Meaning

- **Floating Point Format**: 
  \[
  \pm 1.ff...f \times 2^{eee...e}
  \]
  - **Sign (S)**: Indicates the sign of the number.
  - **Fraction (F)**: Also known as mantissa.
  - **Exponent (E)**: Determines the scale of the number.

## Graph/Chart Explanation

- **Representation Range**:
  - A horizontal range showing representable values from negative infinity to positive infinity.
  - Outlined using markers:
    - **Overflow**: Beyond representable positive or negative range (\(-\infty, \infty\)).
    - **Underflow**: Values too small to be represented distinctly from zero.
  - Example:
    - \( -1,111...1 \times 2^{E_{\text{max}}} \) and \( 1,111...1 \times 2^{E_{\text{max}}} \).

## Key Arguments or Reasoning

- Floating-point numbers allow for a wide range of values by representing numbers as a combination of a mantissa and an exponent.
- Precision is controlled by the number of bits in the fraction/mantissa.
- The range is determined by the exponent and its corresponding bias configuration.

This model efficiently balances between range and precision, crucial for floating-point arithmetic in computing systems.
```

---

```markdown
# Floating Point Forms

## Single Precision

- **Bits**: 32 bits
- **Range**: \( (\pm)1.18 \times 10^{-38} \leq x \leq 3.4 \times 10^{38} \)
- **Precision**: Approx. 7 decimal digits

### Structure:

- **S (Sign bit)**: 1 bit
- **E (Exponent)**: 8 bits
- **F (Fraction/Mantissa)**: 23 bits

---

## Double Precision

- **Bits**: 64 bits
- **Range**: \( (\pm)2.23 \times 10^{-308} \leq x \leq 1.8 \times 10^{308} \)
- **Precision**: Approx. 15 decimal digits

### Structure:

- **S (Sign bit)**: 1 bit
- **E (Exponent)**: 11 bits
- **F (Fraction/Mantissa)**: 52 bits
```

---

```markdown
# Converting from Floating Point to Decimal

1. **Identify the different fields**:  
   - Sign (S), Exponent (E), Fraction (F)

2. **Convert the exponent to decimal**:  
   - Subtract the bias `(2^n-1 - 1)`

3. **Combine the number**:  
   - Combine sign, hidden bit, fraction, and exponent

4. **Apply the exponent shifts**:  
   - Move the decimal point `E` bits and remove zeros

5. **Convert the integer part to decimal**

6. **Convert the fractional part to decimal**

7. **Combine the integer and fractional parts**

## Example

**Problem**: Represent `r = 0100 0101 1000 0001 0100 0001 0100 0000` from floating point single precision to decimal.

- **S = 0**, **E = 1000 1011**, **F = 000 0001 0100 0001 0100 0000**

1. **Sign (S)**: `0`
2. **Exponent (E)**:  
   - Binary: `1000 1011`  
   - Decimal: `128 + 8 + 2 + 1 = 139`  
   - Calculate `E`: `139 - 127 = 12`
3. **Number Represents**:  
   - `r = +1.000 0001 0100 0001 0100 0000 × 2^12`
4. **Shift Decimal**:  
   - `r = 1000000101000.001010000000`
5. **Integer Part to Decimal**:  
   - `1 0000 0010 1000 = 1×2^12 + 1×2^5 + 1×2^3 = 4096 + 32 + 8 = 4136`
6. **Fractional Part to Decimal**:  
   - `.001010 = 1×2^-3 + 1×2^-5 = 0.125 + 0.03125 = 0.1563`
7. **Combine Parts**:  
   - `r = 4136.1563`

## Diagram

- Binary representation split into fields:  
  - `S | E | F` (1, 8, 23 bits respectively)  
  - Bias calculation: `(2^8-1 - 1) = 127`
```

---

```markdown
## How is Information Represented in Computers?

### How are Texts Represented Internally in Computers?

- Texts in computers are primarily represented using character encoding schemes.
- **Character Encoding**: A system that assigns a unique number (code point) to each character in a set, allowing computers to store and manipulate text.

#### Core Concepts:

1. **Binary Representation**:
   - All information in computers, including text, is ultimately stored in binary (0s and 1s).
   - Each character is converted into a binary sequence through character encoding.

2. **Common Character Encoding Schemes**:
   - **ASCII (American Standard Code for Information Interchange)**:
     - Uses 7 bits to represent characters.
     - Can encode 128 unique characters, including basic Latin letters, numerals, and control characters.

   - **Unicode**:
     - Designed to support many writing systems globally by adding more characters beyond ASCII's limitations.
     - UTF-8, UTF-16, and UTF-32 are different encoding forms of Unicode, using variable bit lengths.
     - **UTF-8** is backward compatible with ASCII and is widely used due to its efficiency in representing ASCII characters.

#### Detailed Explanation:

- ASCII Example:
  - Character 'A' in ASCII is represented by the binary sequence `01000001`.
  
- Unicode Example:
  - Character 'A' in Unicode (UTF-8) retains the same representation `01000001` as ASCII for efficiency.
  - Non-Latin characters require multiple bytes in UTF-8 for representation, e.g., the character 'é' is represented by `11000011 10101001`.

### Key Arguments:

- **Efficiency and Compatibility**: UTF-8 is preferred for web and text processing due to its compatibility with ASCII and efficient representation of diverse characters worldwide.
- **Global Standardization**: Unicode has become the standard for character representation to handle various languages and symbols effectively, accommodating evolving technological needs for global communication.

### Examples:

- Handling different languages and symbols (e.g., emojis, mathematical symbols) is achieved through the vast character set of Unicode.
- UTF-16 and UTF-32 can be more suitable for applications requiring a fixed-length representation of characters.

---

Understanding the fundamental principles of text representation in computers enhances programming, data management, and effective global communication technologies.
```

---

```markdown
# Computers Texts Internal Representation

- **Text as a sequence of symbols**
  - Each symbol can be represented as a sequence of bits (0s and 1s), resulting in an **encoded stream of bits**.

- **Two Common Encoding Schemes**

  - **American Standard Code for Information Interchange (ASCII)**
    - Uses 1 byte to represent each symbol: \(2^8 = 256\) different symbols.
    - Includes English alphabet (both lower and upper cases) and other commonly used symbols.
    - ASCII values associated with characters can be represented in decimal or hexadecimal form for simplicity.
```

---

```markdown
# Computers Texts Internal Representation

- **A text is a sequence of symbols**
  - Each can be represented as a sequence of bits (0s and 1s), resulting in an **encoded stream of bits**.

- **Two Common Encoding Schemes**

  - **American Standard Code for Information Interchange (ASCII)**
    - **1 byte to represent each symbol**: \( 2^8 = 256 \) different symbols
    - Includes English alphabet (both lower and upper cases) and other commonly used symbols
    - ASCII values associated with ASCII characters are in decimal or hexadecimal form for simplicity

  - **Example:**
    - Bit sequence: `01001000 01100101 01101100 01101100 01101111 00100001`
    - Decimal values: `72 101 108 108 111 33`
    - Characters: `H e l l o !`
```

---

```markdown
# Computers Texts Internal Representation

- **A text is a sequence of symbols**
  - Each can be represented as a sequence of bits (0s and 1s), resulting in an **encoded stream of bits**

- **Two common encoding schemes**

  - **American Standard Code for Information Interchange code (ASCII)**
    - 1 byte to represent each symbol: \(2^8 = 256\) different symbols
    - Includes English alphabet (both lower and upper cases) and other commonly used symbols
    - ASCII values associated with characters are in decimal or hexadecimal form for simplicity

  - **Universal Code (Unicode)**
    - The two most used schemes are **UTF-8** and **UTF-16** (Unicode Transformation Format)
    - Both UTF-8 and UTF-16 have **variable length encoding**
    - They use 1 to 4 bytes and 2 to 4 bytes respectively to represent characters
    - Includes universal encoding of the alphabets of most human languages (almost as many alphabets in Unicode as there are useful symbols in ASCII)
```

---

```markdown
# Computers Texts Internal Representation

## Universal Code Variable-Length

- **Efficient for Common Text:**
  - English and basic punctuation stay small.

- **Flexible:**
  - Supports every language + symbols + emojis.

- **Backward Compatible with ASCII:**
  - First 128 characters are identical.

## Example in UTF-8

- **"A"**
  - Encoding: `0x41`
  - Length: 1 byte

- **"€"**
  - Encoding: `0xE2 0x82 0xAC`
  - Length: 3 bytes

- **"💡"**
  - Encoding: `0xF0 0x9F 0x92 0xA1`
  - Length: 4 bytes
```

---

```markdown
# Computers Texts Internal Representation

## Universal Code Variable-Length

- **Efficient for Common Text:**
  - English and basic punctuation stay small.

- **Flexible:**
  - Supports every language plus symbols and emojis.

- **Backward Compatible with ASCII:**
  - First 128 characters are identical to ASCII.

### Examples:

#### Alphabets in Unicode:

- **Latin**
- **Greek**
- **Cyrillic**
- **Armenian**
- **Hebrew**
- **Arabic**
- **Syriac**
- **Thaana**
- **Devanagari**
- **Bengali**
- **Gurmukhi**
- **Gujarati**
- **Oriya**
- **Tamil**
- **Telugu**
- **Kannada**
- **Malayalam**
- **Sinhala**
- **Thai**
- **Lao**
- **Tibetan**
- **Myanmar**
- **Georgian**
- **Hangul Jamo**
- **Ethiopic**
- **Cherokee**
- **Unified Canadian Aboriginal Syllabic**
- **Ogham**
- **Runic**
- **Tagalog**
- **Hanunoo**
- **Buhid**
- **Tagbanwa**

#### General Punctuation and Symbols:

- **General Punctuation**
- **Spacing Modifier Letters**
- **Currency Symbols**
- **Combining Diacritical Marks**
- **Combining Marks for Symbols**
- **Superscripts and Subscripts**
- **Number Forms**
- **Mathematical Operators**
- **Mathematical Alphanumeric Symbols**
- **Braille Patterns**
- **Optical Character Recognition**
- **Byzantine Musical Symbols**
- **Musical Symbols**
- **Tai Xuan Jing Symbols**
- **Arrows**
- **Yijing Hexagram Symbols**
- **Box Drawing**
- **Geometric Shapes**
```

---

```markdown
## How is information represented in computers?

### How are **colors** represented internally in computers?

- **Core Concepts and Explanation:**
  - Computers use binary codes to represent information, including colors.
  - Colors are typically represented using different models and formats in computer systems.

- **Definitions and Models:**
  - **RGB Model:** 
    - Colors are represented by three primary colors: Red, Green, and Blue.
    - Each primary color can have an intensity value ranging from 0 to 255 in an 8-bit system.
    - A combination of these intensities gives a composite color.
    - Example: `(255, 0, 0)` represents pure red, `(0, 255, 0)` represents pure green, and `(0, 0, 255)` represents pure blue.

  - **Hexadecimal Representation:**
    - Uses a six-digit hexadecimal number to represent RGB values.
    - Each pair of digits represents the intensity of red, green, and blue respectively.
    - Example: `#FF0000` for red, `#00FF00` for green, and `#0000FF` for blue.

- **Key Arguments or Reasoning:**
  - The RGB model is preferred for screens because it aligns with how monitors emit light.
  - Different devices and applications may use other models, such as CMYK for printing, which is better suited for material inks.

- **Detailed Description (if applicable):**
  - Understanding how colors are represented helps in designing graphics, processing images, and developing user interfaces.
```

---

```markdown
# Computers Colors Internal Representation

## Core Concepts and Explanations

- **Color Composition**: A color on computer displays is formed by the addition of three primary lights: red, green, and blue.

- **Additive Color Model**: This model is based on Red, Green, and Blue light (RGB):
  - Computer displays use this additive color model.
  - Each light component is encoded using 8 bits in RGB.

## Definitions and Formulas

- **RGB Encoding**:
  - A color is encoded in RGB as a sequence of 3 bytes or 24 bits.
  - Each color channel (per light) has 256 levels of intensity.
  - Combinatory possibilities are calculated as:
    - \(2^8 = 256\) levels of intensity per color channel.
    - \(2^{8x3} = 16,777,216\) different colors.

## Examples and Key Arguments

- **Encoding Example**:
  - Example: How is the color red encoded in RGB, in binary and hexadecimal?
  - **Binary Representation**:
    - `11111111` (Red light intensity)
    - `00000000` (Green light intensity)
    - `00000000` (Blue light intensity)
  - **Hexadecimal Representation**:
    - `0xFF0000`

## Detailed Descriptions of Diagrams

- **RGB Model Color Codes Chart**:
  - This chart provides binary and hexadecimal representations for various colors:
    - **White**: 
      - Byte binary: `255, 255, 255`
      - Hexadecimal: `FF, FF, FF`
    - **Gray**:
      - Byte binary: `127, 127, 127`
      - Hexadecimal: `99, 99, 99`
    - **Black**:
      - Byte binary: `0, 0, 0`
      - Hexadecimal: `0, 0, 0`
    - **Red**:
      - Byte binary: `255, 0, 0`
      - Hexadecimal: `FF, 0, 0`
    - **Green**:
      - Byte binary: `0, 255, 0`
      - Hexadecimal: `0, FF, 0`
    - **Blue**:
      - Byte binary: `0, 0, 255`
      - Hexadecimal: `0, 0, FF`

- Additional color codes in the chart include Yellow, Cyan, Magenta, Orange, Pink, Purple, Teal, Brown, and Tan, each with specific byte binary and hexadecimal representations.

The diagram neatly illustrates how colors are composed in RGB through both binary and hexadecimal forms, demonstrating the vast variety of colors that can be represented.
```

---

```markdown
## How is Information Represented in Computers?

- **How are images, videos and audios represented internally in computers?**

### Core Concepts and Explanations

1. **Digital Representation:**
   - Computers represent all data digitally, using a binary system of 0s and 1s.
   - Each type of digital content (e.g., images, videos, audio) is represented using specific formats and structures.

2. **Images:**
   - **Bitmap (Raster Graphics):**
     - Images are made up of pixels, each with its own color value.
     - Common formats: JPEG, PNG, BMP.
     - Example: An image with dimensions 1920x1080 has 2,073,600 pixels.
   - **Vector Graphics:**
     - Defined using mathematical formulas rather than pixels.
     - Suitable for logos and illustrations.
     - Example format: SVG.

3. **Videos:**
   - Composed of a sequence of frames (images) displayed in quick succession.
   - Frame Rate: Number of frames shown per second (fps).
   - Compression used to reduce file size (e.g., H.264, MPEG-4).
   - Audio and video data are often synchronized.

4. **Audio:**
   - Represented as waveforms digitally stored using sampling techniques.
   - Sample Rate: Number of samples per second (e.g., 44.1 kHz for CD quality).
   - Bit Depth: Number of bits used to represent each sample.
   - Common formats: MP3, WAV, AAC.

### Examples

- **Image Representation Example:**
  - A JPEG file stores pixel data, using compression to minimize file size while retaining quality.
  
- **Video Representation Example:**
  - A 60 fps video means 60 separate frames (images) are displayed per second.

- **Audio Representation Example:**
  - A WAV file at 16-bit/44.1 kHz means each sample is represented by 16 bits, with 44,100 samples per second.

### Key Arguments or Reasoning

- The efficiency of data representation impacts storage requirements and processing speed.
- Choosing the right format depends on the requirements for quality, file size, and compatibility.

```

---

```markdown
## Computers Images Internal Representation

- **An image** is a visual representation created by **arranging colors in a two-dimensional space**.

  - Computers encode images using a **grid of dots** → pixels (picture elements), each having a specific color.
  - The grid forms a **pattern** that conveys visual information.
  - The **resolution** is the number of pixels in this grid, and determines how detailed and clear the image appears.

- An image can be encoded in **Bitmap**, a portable direct format (.bmp).

  - Maps any image to a grid, **pixel-by-pixel** with 24-bits color.
  - The encoding includes **metadata**, such as the size of the image, the encoding standard, and the date and time when it was created.

- **Example**: Suppose we have an image that is 1500 pixels wide and 1000 pixels high. How many bits/bytes do we need to encode the image using bitmap?

  - \( 1500 \times 1000 \times 24 = 36,000,000 \) bits
  - \( 36,000,000 / 8 = 4,500,000 \) bytes

- **Note**: Usually, an image does not need this amount of bits! Computers use **compression techniques** (JPEG, PNG, ...).

![Pixels in a computer image representation](#)
```

---

```markdown
# Computers Audios Internal Representation

- **Audio Signal**: A representation of sound created by capturing changes in air pressure over time.

### Key Concepts

- **Encoding Audio**:
  - **Samples**: Series of samples taken at regular intervals.
  - Each sample represents the sound's amplitude at that moment.
  - The collection of these samples forms a pattern that conveys auditory information.
  - **Sample Rate**: Number of samples per second; determines audio's clarity and detail.

### Technical Details

- **CD Music**:
  - Sampled at 44,100 times per second.
  - Each sample usually encoded using 16 bits.
  - **Stereo Audio**: Requires samples from two separate channels to create the perception of spatial sound.

### Example Calculation

- **4-Minute Stereo Audio Encoding**:
  - Example: If we have a 4-minute audio with stereo effects, how many bytes do we need to encode it?
  
  \[
  (4 \text{ min} \times 60 \text{ s/min} \times 44,100 \text{ samples/s} \times 16 \text{ bits/sample} \times 2 \text{ channels}) / 8 \text{ bits/byte} \approx 42 \text{ million bytes}
  \]
  
  - **Compression Techniques**: Computers use compression techniques like MP3 to reduce file size.

### Diagram

- **Sound Wave Characteristics**:
  - Illustrates periodic nature with amplitude (A) and period (T) indicating displacement over time (t).
```

---

```markdown
# Computers Videos Internal Representation

- **Video Definition**: A video is a **sequence of image frames** shown in quick succession to create motion.

  - Computers encode each frame as a **grid of pixels** and **synchronize** it with an **audio track**.

- **Example**: Calculating the bytes needed to encode a 10-minute video.

  - **Specifications**:
    - Video resolution: 256 × 256 pixels
    - Color depth: 24 bits per pixel
    - Frame rate: 30 frames per second

  - **Encoding Calculation**:
    - Formula for Video:
      - \( 256 \times 256 \, \text{pixels} \times 24 \, \text{bits/pixel} \times 10 \, \text{min} \times 60 \, \text{s/min} \times 30 \, \text{frames/s} / 8 \, \text{bits/byte} \)
    - Formula for Audio:
      - \( 44100 \, \text{samples/s} \times 16 \, \text{bits/sample} \times 2 \, \text{channels} \times 10 \, \text{min} \times 60 \, \text{s/min} / 8 \, \text{bits/byte} \)

    - **Total Bytes**: \( \geq 3600 \text{ million bytes} \)

- **Compression Techniques**:
  - Computers use **compression techniques** (e.g., MPEG).
  - These techniques take advantage of the fact that a scene in one frame is usually similar to the scene in the next frame.
```

---

```markdown
# From Internal to External Representation and the Other Way Around

## Core Concepts

- **Internal Representation**: Refers to the way information and knowledge are stored and structured within an organism or a system.
  
- **External Representation**: Refers to the way information is represented outside an organism or system, visible and interactable in the environment.

## Key Arguments

1. **Transformation Processes**:
   - It's crucial to understand how information transitions between internal and external forms.
   - This transformation is important for effective communication, learning, and interaction with the environment.

2. **Cognitive Implications**:
   - The representation change impacts cognitive processes such as memory, perception, and problem-solving.
   - External representations can aid or hinder the cognitive load during these processes.

3. **Effect on Communication**:
   - Effective translation from internal to external representation can enhance clarity and understanding in communication.
   - Misalignment between these representations can lead to misunderstandings.

4. **Technological Interfaces**:
   - In human-computer interaction, understanding these transformations helps design better interfaces.
   - It focuses on making external representations intuitive for users, aligning them with internal cognitive structures.

## Examples

- **Mathematical Formulas**:
  - Internally, we might understand a problem abstractly, but converting it to mathematical notation is an external representation task.
  
- **Diagrams and Charts**:
  - Diagrams can simplify complex data into understandable structures, serving as effective external representations.
  
- **Language and Speech**:
  - Thoughts need to be converted from internal, non-verbal understanding to verbal, external speech for communication.

## Conclusion

Understanding the dynamics of internal and external representation transforms is crucial for effective learning, technological interface design, and communication processes. Identifying ways to streamline these transformations can lead to increased efficiency both in personal understanding and in shared communication contexts.
```

---

```markdown
# Encoding and Decoding Data

- **Transformation of Data**: 
  - Data can be transformed from an internal form to an external form and vice versa, *depending on the context*.

- **Encoders and Decoders**:
  - These are **specific software applications** that transform data based on predefined human rules or decisions.
  
  - **Characteristics**:
    - Encoding and decoding decisions are pre-established so they can be performed automatically by software.
    - The context of the transformations is interpreted by humans.
    - Through programming (or configuration), humans define how encoding and decoding should occur.

- **Examples**:
  - Text editors rely on encodings like ASCII to render text as intended.
  - Python software uses type annotations or conversions to define how data is interpreted.
```

---

```markdown
# Sizes and Limits of Representations

## Core Concepts and Explanations

Understanding the sizes and limits of different representations is crucial in various fields, such as computer science, data processing, and mathematics. This knowledge helps in optimizing storage, ensuring accuracy, and preventing overflow errors.

## Definitions

- **Representation**: In computing, it refers to how information is symbolically expressed in a way that a machine can understand and manipulate.

## Key Arguments or Reasoning

1. **Finite Representation**: 
   - Every system has limits on the size of data it can represent.
   - It's important to select the appropriate representation to minimize errors and inefficiencies.

2. **Overflow and Underflow**:
   - Numerical computations can run into overflow or underflow if the values exceed the representation limits.

## Formulas and Their Meaning

- **Bit Representation**:
  - The number of possible values in a binary representation is `2^n`, where `n` is the number of bits.
  - Example: A 3-bit binary number can represent `2^3 = 8` different values (from 0 to 7).

- **Floating Point Representation**:
  - The precision and range are governed by the number of bits allocated for the mantissa and exponent.
  - Example: IEEE 754 standard for floating-point arithmetic specifies the formats.

## Examples

- **Integer Representation**:
  - Signed 8-bit integers can represent values from -128 to 127.
  - Unsigned 8-bit integers represent values from 0 to 255.

- **Floating Point Representation**:
  - IEEE 754 single precision (32 bits) uses 1 bit for sign, 8 bits for exponent, and 23 bits for fraction.

## Diagrams and Charts

Although this text does not include diagrams or charts, understanding visual representations of data limits such as graphs detailing overflow and underflow scenarios, or diagrams showing binary trees of value representation, can provide additional clarity.
```

---

```markdown
# Sizes of Information/Data Representation

- Computer science has special terminology and notation for large numbers of bytes.
- The 2ⁿ vs. 10ⁿ bytes ambiguity was resolved by adding a binary notation for all the common size terms.

## Decimal and Binary Terminology

| Decimal Term | Abbreviation | Value   | Binary Term | Abbreviation | Value    |
|--------------|--------------|---------|-------------|--------------|----------|
| kilobyte     | KB           | 10³     | kibibyte    | KiB          | 2¹⁰      |
| megabyte     | MB           | 10⁶     | mebibyte    | MiB          | 2²⁰      |
| gigabyte     | GB           | 10⁹     | gibibyte    | GiB          | 2³⁰      |
| terabyte     | TB           | 10¹²    | tebibyte    | TiB          | 2⁴⁰      |
| petabyte     | PB           | 10¹⁵    | pebibyte    | PiB          | 2⁵⁰      |
| exabyte      | EB           | 10¹⁸    | exbibyte    | EiB          | 2⁶⁰      |
| zettabyte    | ZB           | 10²¹    | zebibyte    | ZiB          | 2⁷⁰      |
| yottabyte    | YB           | 10²⁴    | yobibyte    | YiB          | 2⁸⁰      |

- The conversions:
  - Kilobyte vs. Kibibyte: 1024 bytes → 2% larger
  - Megabyte vs. Mebibyte: 5% larger
  - Gigabyte vs. Gibibyte: 7% larger
  - Terabyte vs. Tebibyte: 10% larger
  - Petabyte vs. Pebibyte: 13% larger
  - Exabyte vs. Exbibyte: 15% larger
  - Zettabyte vs. Zebibyte: 18% larger
  - Yottabyte vs. Yobibyte: 21% larger

**Note**: These prefixes work for bits as well as bytes, so gigabit (Gb) is 10⁹ bits while gibibits (Gib) is 2³⁰ bits.
```

---

```markdown
# Limitations of Information/Data Representation

All representations have inherent **limitations**.

- **Binary System Constraints**
  - Some values (e.g., 1/3) **can't be exactly represented** in binary.

- **Encoding Limitations**
  - Encoding schemes define **fixed byte sizes** (e.g., ASCII = max 256 characters).

- **Hardware Restrictions**
  - **Memory limits** affect how much data can be stored or processed.

And many more... Precision, accuracy, encoding standards, data formats, human perception, ...
```

---

```markdown
# What's next?

## Hardware Basics

- **Understand how 0s and 1s drive digital decisions:**
  - **Boolean algebra**
    - Core concept for digital decision making.
    - Utilized in logic gates and conditions in programming.

- **The building blocks of digital devices:**
  - **Transistors**
    - Crucial components where the physical representation of 0s and 1s occurs.
    - Act as switches or amplifiers in circuits.

- **The foundations of hardware and electronics:**
  - **Logic gates and digital circuits**
    - Fundamental to constructing complex electronic systems.
    - Use Boolean algebra to control the flow of electricity.
```

---

```markdown
# Assignment 2 Study Notes

## Core Concepts

- **Understanding Assignment Requirements:**
  - Carefully review the assignment objectives to ensure adherence to guidelines.
  - Identify key deliverables and outcomes expected.

- **Effective Research Strategies:**
  - Use credible academic sources for supporting arguments and evidence.
  - Apply critical thinking to assess the validity and reliability of sources.

## Definitions

- **Critical Thinking:**
  - The objective analysis and evaluation of an issue in order to form a judgment.

## Key Arguments or Reasoning

- Emphasize the importance of detailed planning and organization.
- Break down the assignment into manageable parts to enhance focus and clarity.

## Writing and Presentation

- **Structure:**
  - Introduction: Clearly articulate the purpose and main argument.
  - Body: Systematic development of ideas with supporting evidence.
  - Conclusion: Summarize key points and reaffirm the main thesis.

## Examples

- Refer to exemplary past assignments to understand successful strategies and presentation formats.

```

---

```markdown
# Questions?

## Core Concepts and Explanations

- **Inquiry and Clarification**: The concept of asking questions is crucial in deepening understanding and satisfying curiosity. Questions can drive discussions, learning, and development by prompting further exploration and consideration of various perspectives.

- **Importance of Questions in Learning**: Questions help identify gaps in knowledge and understanding. They encourage critical thinking and can lead to innovative solutions and improved decision-making. 

## Key Arguments or Reasoning

- **Value of Questioning**: Through questioning, individuals can challenge assumptions, uncover underlying issues, and explore multiple angles of a given topic. It promotes a proactive approach to learning and problem-solving.

## Quote or Message

- **"Do Good. Do Better."**: This phrase suggests a continuous improvement mindset, emphasizing the importance of acting positively and striving for excellence. It encourages individuals to not only perform well but to exceed expectations and contribute constructively to their environment or field.

---

Note: Focus on how questions can be used effectively across different contexts to enhance understanding and performance.
```
