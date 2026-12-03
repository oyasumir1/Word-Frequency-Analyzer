# Word-Frequency-Analyzer
Text Analysis

## 1. Introduction

### 1.1 Project Overview
Process text data from a file to determine how often each word appears.

### 1.2 Objective
Read a `.txt` file and produce the following results:
- Total words and unique words
- Top 10 most common words with their counts
- Longest word

### 1.3 Scope
Input data must follow these rules:
- The file must be plain text (`.txt`)
- Words are separated by spaces or new lines
- Capitalization and punctuation are ignored (`Hello, hello!` counts as 2 of the same word)
- Apostrophes and hyphens are removed (`don't` becomes `dont`)

## 2. Installation and Environment Setup

### 2.1 Prerequisites
Follow these steps to make sure the program works properly (Microsoft Windows 11).

1. Install Python 3.
2. Install Git for Windows.
3. Check the Python installation: open the terminal and type `python --version`. The expected output is your installed version, for example `Python 3.x.x`.
   If an error appears, restart your device and try again.

### 2.2 Source Code
Source code is provided at:
https://github.com/YourGitHubUsername/Word-Frequency-Analyzer

Follow these steps to get the source code:

1. Go to the link above.
2. Click `Fork`.
3. Click `Create fork`.
4. Open File Explorer and go to the folder where you want to keep the project.
5. Right-click an empty area inside that folder and click `Open in Terminal`.
6. Type:
   ```
   git clone https://github.com/YourGitHubUsername/Word-Frequency-Analyzer
   ```
   *Replace `YourGitHubUsername` with your GitHub username.*

### 2.3 Environment Configuration
The application can only read `.txt` files, and the content inside must follow the input rules in section 1.3.

The text file must be in the same folder as `word_freq.py`, or you must type its path when the program asks for the file name.

### 2.4 Initialize Application
1. Open File Explorer and go to the `Word-Frequency-Analyzer` folder (the one that contains `word_freq.py`).
2. Right-click an empty area inside the folder and click `Open in Terminal`.
3. Run:
   ```
   python word_freq.py
   ```
4. Type the file name when asked (for example `data1.txt`), or `q` to quit.
5. The output is shown in the terminal.

Example:
```
Enter file name (e.g. data.txt), or 'q' to quit: data1.txt
=== Word Frequency Report ===
Total words : 91
Unique words: 65
Longest word: cherries

Top words:
  the             9
  a               7
  is              4
  ...
```
See section 5 for the full output.

## 3. Folder and File Structure
```
Word-Frequency-Analyzer/
├── word_freq.py          Main program
├── data1.txt             Sample text files for testing
├── data2.txt             Sample text files for testing
├── data3.txt             Sample text files for testing
├── data4.txt             Sample text files for testing
├── data5.txt             Sample text files for testing
├── README.md
└── report.pdf            Project document
```

## 4. Testing
The program accepts a user-specified file name, so testing focuses on how it handles different input files. Each test file is run through the program and the output is compared with the expected result.

Five sample test files (`data1.txt` to `data5.txt`) are in the same folder as `word_freq.py`.

### Example: data1.txt
Run:
```
python word_freq.py
```
Input:
```
Enter file name (e.g. data1.txt), or 'q' to quit: data1.txt
```
Output:
```
=== Word Frequency Report ===
Total words : 91
Unique words: 65
Longest word: cherries

Top words:
  the             9
  a               7
  is              4
  coffee          3
  roast           3
  and             2
  are             2
  dark            2
  light           2
  of              2
```

### Error handling
- Typing a file name that does not exist shows an error message and asks again.
- Typing `q` quits the program.
- An empty file shows a message that there is nothing to analyze.

## 5. Limitations
- Apostrophes and hyphens are removed, so `don't` becomes `dont` and `pour-over` becomes `pourover`.
- Only standard punctuation is removed.
- Text without spaces between words (such as Thai) is not supported.

## 6. Author
Pitan Norrakarn
