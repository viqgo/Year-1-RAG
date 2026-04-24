# Assignment2

```markdown
# Assignment 2 Guidelines

## Computing Foundations

### Core Concepts and Explanations

1. **Introduction to Computing Foundations**
   - Brief overview of the fundamental principles of computing.
   - Understanding basic computational problems and solutions.

2. **Key Definitions**
   - Definitions of essential computing terms.
   - Explanation of common algorithms and their applications.

3. **Formulas and Their Meaning**
   - Introduction to basic equations used in computing.
   - Detailed explanation of each formula's purpose and application.

### Examples

- Practical examples illustrating computing principles.
- Step-by-step computational problem solving.

### Key Arguments or Reasoning

- Logical reasoning techniques used in computational thinking.
- Argumentation strategies for problem-solving in computing.

### Graphs, Charts, or Diagrams

- Description of any included visual aids.
- Explanation of how graphs or charts exemplify computing concepts.
```

---

```markdown
# Information Representation

### 1. Complete Missing Procedures
- From the graph in "Conversions.pdf", details in the **Assignment 2** tab in Moodle.

### 2. Unsigned Binary Operations
- Perform operations in **unsigned binary** using **simple binary form and 8 bits**.
  - Show results in **decimal**, **binary**, and **hexadecimal**.
  - Document all steps.
  - Note if result exceeds 255 in 8 bits, indicating it’s unrepresentable.

Operations:
- 13 + 15 = ?
- 7 + 1 = ?
- 122 + 12 = ?
- 246 + 57 = ?

### 3. Range of Positive Decimal Numbers
- Determine the range of positive decimals using 8 bits in **unsigned binary**.
- Provide the corresponding binary range.

### 4. Largest Number with 3 Bytes
- Using simple binary, find the largest number representable with 3 bytes in **unsigned binary**.
- Provide the value in **decimal**, **binary**, and **hexadecimal**.

### 5. Unique Values with 6 Bits
- In simple binary form, calculate how many unique values can be represented using 6 bits.
- Present the range of values in both **binary** and **decimal**.

### 6. Signed Binary Operations
- Perform operations in **signed binary** using **8 bits** and **two’s complement**.
  - Show results in **decimal**, **binary**, and **hexadecimal**.
  - Document necessary steps.

Operations:
- 11 - 15 = ?
- 37 + 52 = ?
- 7 + 1 = ?
- 120 + 14 = ?
- 12 - 15 = ?

### 7. ASCII Encoding
- Encode your name and surname in the **ASCII scheme**.
- Show results in **letters**, **decimal**, **binary**, and **hexadecimal** representations.
```

---

```markdown
### Study Notes

#### 8. ASCII Character Conversion

- **Question:** Which numerical operation in the ASCII scheme allows you to convert an uppercase English character to its corresponding lowercase? Test it with any English letter of your choice.
  
- **Core Concept:** 
  - In the ASCII table, uppercase letters 'A-Z' have lower numerical values than their corresponding lowercase letters 'a-z'.
  - To convert an uppercase letter to a lowercase letter, you can add `32` to its ASCII code (because lowercase codes are exactly 32 units higher).

- **Example:**
  - Take uppercase 'A' (ASCII 65) and add 32 to get 'a' (ASCII 97).

#### 9. RGB Color Encoding

- **Question:** Given two RGB pixels with hexadecimal representations, calculate the intermediate color encoding.

  - **p1:** 0x849EBF (Hexadecimal RGB value)
  - **p2:** 0x032486 (Hexadecimal RGB value)

- **Steps:**
  1. Convert each hexadecimal value to its RGB components.
  2. Find the average for each RGB component separately.
  3. Convert the averaged components back to a hex value to get p3.

- **Formula:**
  - For RGB values: `R = (R1 + R2) / 2`, `G = (G1 + G2) / 2`, `B = (B1 + B2) / 2`.

#### 10. Video Size Calculation and Download Time

- **Question:**
  - Calculate the size of a video (35 minutes, 1200x1200 resolution, 45 fps, stereo audio) without compression.
  - Determine how long it takes to download the video with a download speed of 200 MiB/s.

- **Core Concepts:**
  - **Video Data Calculation:**
    - Video size is dependent on resolution, frame rate, and duration.
    - Size per frame in bytes = width * height * color depth (assuming 24 bits or 3 bytes per pixel for RGB).

    - **Video Frames Calculation:**
      - Frames per second: 45
      - Total number of frames = duration in seconds * fps

    - **Stereo Audio Calculation:**
      - Stereo sound typically uses two channels.

- **Steps:**
  1. Calculate how many bytes per frame (1200 x 1200 x 3 bytes).
  2. Calculate total frames (35 minutes * 60 seconds * 45 fps).
  3. Multiply frames by bytes per frame for total video byte size.
  4. For audio, a common setting uses 16 bits/sample, two channels (stereo), and a sample rate of, say, 44.1 kHz. Calculate bytes per second.
  5. Combine video and audio data for total file size.

- **Download Time Calculation:**
  - Total size in MiB / download speed (200 MiB/s) for time in seconds.

- **Formula and Example:**
  - Example calculation steps and reasoning provided for clarity.
```
