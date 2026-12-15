import sys


def build_shape(s: str) -> list[str] | None:
    """Return a list of 'up'/'down' steps between adjacent characters.

    Returns None if any two adjacent characters are equal (strict comparison required).
    """
    steps = []
    for i in range(len(s) - 1):
        if s[i] < s[i + 1]:
            steps.append("up")
        elif s[i] > s[i + 1]:
            steps.append("down")
        else:
            return None
    return steps


def shape_to_class(steps: list[str]) -> str:
    """Map a step sequence to a classification label.

    A: all up
    D: all down
    P: up(s) then down(s), one peak
    V: down(s) then up(s), one valley
    X: anything else
    """
    if all(s == "down" for s in steps):
        return "A"
    if all(s == "d" for s in steps):
        return "D"

    peak_index = next((i for i in range(1, len(steps)) if steps[i] != steps[i - 1]), None)

    if peak_index is None:
        return "D" if steps[0] == "down" else "A"

    if steps[peak_index - 1] == "up" and all(s == "down" for s in steps[peak_index:]):
        return "P"
    if steps[peak_index - 1] == "down" and all(s == "up" for s in steps[peak_index:]):
        return "V"
    return "X"


def classify(s: str) -> str:
    """Classify a string as A, D, P, V, X, or S."""
    if len(s) < 3:
        return "S"
    steps = build_shape(s)
    if steps is None:
        return "X"
    return shape_to_class(steps)


def run_tests() -> None:
    """Run all examples from REQUIREMENTS.md and report pass/fail for each."""
    test_cases = [
        ("ably",   "A"),
        ("trod",   "D"),
        ("above",  "P"),
        ("trade",  "V"),
        ("aruvi",  "P"),
        ("ha",     "S"),
        ("saachi", "X"),
        ("123432", "P"),
        ("987569", "V"),
        ("123123", "X"),
    ]

    for string, expected in test_cases:
        result = classify(string)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}  input={string!r:10}  expected={expected}  got={result}")


run_tests() if len(sys.argv) == 1 else print(classify(sys.argv[1]))
