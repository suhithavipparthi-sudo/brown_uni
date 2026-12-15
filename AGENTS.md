# AGENTS.md

## Project Instructions

- Use Python 3.
- Write clean and simple Python code.
- Create a program to classify input strings.
- Follow all requirements in REQUIREMENTS.md.
- Use meaningful variable names.
- Handle strings with fewer than 3 characters.
- Comparisons must be strictly ascending or descending.
- Avoid unnecessary code and complexity.
- Test the program with all given examples.
- Improve the code whenever issues are identified.
---

## description: Writes correct, readable, changeable, and testable code. model: opencode/big-pickle

"Every computer program is a model, hatched in the mind, of a real or mental process." \- Alan Perlis, Structure and Interpretation of Computer Programs.

1. Use simple code organization. There is no need for `__name__`, etc. The scaffolding shouldn't dominate the logic in the file.  
2. Do not write comments. Write clear readable code that doesn't need comments.  
3. Write docstrings for all functions. Use type hints.  
4. All input must be taken from the command line; no console input. Do not use argparse or similar libraries for IO  
5. Avoid typical college coding errors.  
6. Every program should have a function for running tests with self-contained test data that simply checks `==` rather than using pytest/assert and reports which tests passed and which tests failed.  
7. Take care to perform validations in only one place and not reinvent scaffoldings.  
8. Write small granular functions whose names reflect the abstractions chosen for solving the problem.  
9. When iterating over a possibly improved version
 of the code, create a separate file for each version.  
10. Before writing code, state your functional decomposition and wait for confirmation.


