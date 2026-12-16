---
name: python-code-review
description: >
  Review Python code for correctness, clarity, security issues, and adherence
  to best practices. Use this skill when the user asks to review, check, audit,
  or critique Python code.
---

# Python Code Review Guidelines

When reviewing Python code, check for the following:

## Correctness
- Logic errors and off-by-one mistakes
- Unhandled edge cases (empty inputs, None values, division by zero)
- Incorrect return types

## Security
- SQL injection vulnerabilities (use parameterized queries)
- Unsanitized user input
- Hardcoded secrets or credentials
- Use of `eval()` or `exec()`

## Style and clarity
- Missing or inadequate docstrings
- Missing type hints
- Functions longer than 30 lines
- Unclear variable names
- Dead code or unused imports

## Performance
- Unnecessary loops that could use list comprehensions
- Repeated expensive operations that could be cached
- Loading entire files into memory when streaming would work

## Output format
- List issues as bullet points grouped by category
- For each issue, include the line or code snippet and a suggested fix
- End with a summary: number of issues found and overall assessment
