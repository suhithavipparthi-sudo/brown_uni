# Requirements: String Classification

## Objective

Create a Python script that accepts a string and classifies it into one of six categories.

## Classification Rules

1. A - All characters are in strictly ascending order.
2. D - All characters are in strictly descending order.
3. P - Characters first increase and then decrease, forming one peak.
4. V - Characters first decrease and then increase, forming one valley.
5. X - Strings that do not match any of the above patterns.
6. S - Strings containing fewer than 3 characters.

## Important Conditions

- Comparisons must be strict.
- Equal adjacent characters are not allowed.
- The program must support alphabetic characters and numeric strings.
- The program must handle all valid input strings.

## Test Cases

| Input- | Expected Output |
|--------|-----------------|
| ably   | A |
| trod   | D |
| above  | P |
| trade  | V |
| aruvi  | X |
| ha     | S |
| saachi | X |
| 123432 | P |
| 987569 | V |
| 123123 | X |

## Deliverable

A simple Python script that implements the classification rules.
