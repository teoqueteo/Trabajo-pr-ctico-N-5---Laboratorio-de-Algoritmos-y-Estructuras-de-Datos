## PEP 8 – Style Guide for Python Code

*(Complete Enumerated Version)*

### 1. Introduction

1.1. Code style matters for readability and consistency.
1.2. PEP 8 is the convention used for Python’s standard library.
1.3. Follow local style if it conflicts with PEP 8 in a given project.
1.4. Code consistency within a project is more important than strict compliance.
1.5. When in doubt, use your best judgment.

---

### 2. A Foolish Consistency is the Hobgoblin of Little Minds

2.1. Follow style guidelines sensibly — readability trumps strictness.
2.2. Inconsistent style may be acceptable if it improves clarity.
2.3. Don’t break backward compatibility for style alone.
2.4. Be consistent with surrounding code.
2.5. Consistency with this style guide is important. Consistency within a project is more important. Consistency within one module or function is the most important.
---

### 3. Code Lay-out

#### 3.1. Indentation

3.1.1. Use **4 spaces per indentation level**.
3.1.2. Continuation lines should align wrapped elements either vertically using Python’s implicit line joining inside parentheses, brackets and braces, or using a hanging indent.
3.1.3. Hanging indents should be indented **at least one level**, and there should be no arguments on the first line.
3.1.4. The closing brace/bracket/parenthesis on multiline constructs may either line up under the first non-whitespace character of the last line of list.
3.1.5. Never mix **tabs and spaces**.
3.1.6. Python 3 disallows tabs and spaces mixed in indentation.
3.1.7. Use spaces only (preferred).
3.1.8. For backward compatibility, convert tabs to spaces.

#### 3.2. Tabs or Spaces

3.2.1. Spaces are the preferred indentation method.
3.2.2. Tabs should only be used to remain consistent with code already using tabs.

#### 3.3. Maximum Line Length

3.3.1. Limit all lines to **79 characters**.
3.3.2. For docstrings/comments, limit to **72 characters**.
3.3.3. Line breaks can occur inside parentheses, brackets, or braces.
3.3.4. Use implied line continuation inside brackets instead of backslashes.
3.3.5. When backslashes are necessary, ensure they’re not followed by spaces.
3.3.6. Wrapping long strings is discouraged; use implicit concatenation if needed.
3.3.7. Although formulas within a paragraph always break after binary operations and relations, displayed formulas always break before binary operations.

#### 3.4. Blank Lines

3.4.1. Surround top-level function and class definitions with **two blank lines**.
3.4.2. Method definitions inside a class are surrounded by **one blank line**.
3.4.3. Use extra blank lines sparingly to separate groups of related functions.
3.4.4. Blank lines may be omitted between logically related one-liners.

#### 3.5. Source File Encoding

3.5.1. In Python 3, source files are UTF-8 by default.
3.5.2. Do not add encoding declarations unless needed for non-ASCII.
3.5.3. Example of encoding line if required:

```python
# -*- coding: utf-8 -*-
```
3.5.4. If using non-ASCII characters as data, avoid noisy Unicode characters.
3.5.5. All identifiers in the Python standard library MUST use ASCII-only identifiers, and SHOULD use English words wherever feasible (in many cases, abbreviations and technical terms are used which aren’t English).

#### 3.6. Imports

3.6.1. Imports should usually be **on separate lines**:

```python
import os
import sys
```

—not—

```python
import sys, os
```

It’s okay to say this though:
```python
from subprocess import Popen, PIPE
```

3.6.2. Always put imports at the **top of the file**, just after comments and docstrings, and before module globals and constants.
3.6.3. Order of imports:
* Standard library imports
* Related third-party imports
* Local application/library imports
  -> Separate each group with a blank line.
3.6.4. Use absolute imports whenever possible.
3.6.5. Relative imports are acceptable for intra-package references.
3.6.6. When importing a class from a class-containing module, it’s usually okay to spell this:
  
```python
from myclass import MyClass
from foo.bar.yourclass import YourClass
```

If this spelling causes local name clashes, then spell them explicitly:

```python
import myclass
import foo.bar.yourclass
```

3.6.7. Avoid wildcard imports (`from module import *`). There is one defensible use case for a wildcard import, which is to republish an internal interface as part of a public API.

#### 3.7. Module Level Dunder Names

3.7.1. Place module-level “dunder” names (e.g., `__all__`, `__version__`) after the module docstring but before any import statements except `from __future__` imports. Python mandates that future-imports must appear in the module before any other code except docstrings.

```python
"""This is the example module.

This module does stuff.
"""

from __future__ import barry_as_FLUFL

__all__ = ['a', 'b', 'c']
__version__ = '0.1'
__author__ = 'Cardinal Biggles'

import os
import sys
```

---

### 4. String Quotes

4.1. In Python, use single `'` or double `"` quotes consistently.
4.2. Choose one style per project or module.
4.3. When a string contains single or double quote characters, however, use the other one to avoid backslashes in the string. It improves readability.
4.4. Triple quotes are for docstrings.
4.5. For triple-quoted strings, always use double quote characters to be consistent with the docstring convention.

---

### 5. Whitespace in Expressions and Statements

#### 5.1. Pet Peeves

5.1.1. Avoid extraneous whitespace in the following situations:

* Immediately inside parentheses, brackets, or braces.
* Between a trailing comma and a closing parenthesis.
* Immediately before a comma, semicolon, or colon.
* However, in a slice the colon acts like a binary operator, and should have equal amounts on either side (treating it as the operator with the lowest priority). In an extended slice, both colons must have the same amount of spacing applied. Exception: when a slice parameter is omitted, the space is omitted.
* Immediately before the open parenthesis that starts an argument list.
* Immediately before an open bracket for indexing or slicing.
* More than one space around an assignment (or other operator) to align with another.

#### 5.2. Other Recommendations

5.2.1. Use a single space on either side of binary operators (assignment, comparison, etc.).
5.2.2. Don’t align assignments with spaces — use one space each side.
5.2.3. If operators with different priorities are used, add whitespace around the operators with the lowest priority(ies). However, never use more than one space, and always have the same amount of whitespace on both sides of a binary operator.
5.2.4. Function annotations should use the normal rules for colons and always have spaces around the -> arrow if present.
5.2.3. Don’t use spaces around the `=` sign when used to indicate a keyword argument, or when used to indicate a default value for an unannotated function parameter.
5.2.4. When combining an argument annotation with a default value, however, do use spaces around the `=` sign.
5.2.5. Don’t use compound statements on one line (e.g., `if x: do_something()`).
5.2.6. Place each statement on its own line.
5.2.7. While sometimes it’s okay to put an if/for/while with a small body on the same line, never do this for multi-clause statements. Also avoid folding long lines.

---

### 6. When to Use Trailing Commas

6.1. Trailing commas are usually optional, except they are mandatory when making a tuple of one element.
6.2. For clarity, it is recommended to surround the latter in (technically redundant) parentheses.
6.3. When trailing commas are redundant, they are often helpful when a version control system is used, when a list of values, arguments or imported items is expected to be extended over time.
6.4. The pattern is to put each value (etc.) on a line by itself, always adding a trailing comma, and add the close parenthesis/bracket/brace on the next line. However it does not make sense to have a trailing comma on the same line as the closing delimiter (except in the above case of singleton tuples).

---

### 7. Comments

#### 7.1. General

7.1.1. Comments should be complete sentences.
7.1.2. The first word should be capitalized, unless it is an identifier that begins with a lower case letter (never alter the case of identifiers).
7.1.3. Use English (unless a different language is standard in your context).
7.1.4. Update comments when code changes.
7.1.5. Do not state the obvious — focus on *why*, not *what*.
7.1.6. You should use one or two spaces after a sentence-ending period in multi-sentence comments, except after the final sentence.

#### 7.2. Block Comments

7.2.1. Block comments generally consist of one or more paragraphs built out of complete sentences, with each sentence ending in a period.
7.2.2. Apply to some or all code that follows.
7.2.3. Indent to the same level as the code.
7.2.4. Start with `#` and a single space (unless it is indented text inside the comment).
7.2.5. Paragraphs inside a block comment are separated by a line containing a single `#`.

#### 7.3. Inline Comments

7.3.1. Use sparingly.
7.3.2. Place at least two spaces from the statement.
7.3.3. An inline comment is a comment on the same line as a statement.
7.3.4. Begin with `#` and one space.
7.3.5. Inline comments are unnecessary and in fact distracting if they state the obvious. Don’t do this:

```python
x = x + 1                 # Increment x
```

But sometimes, this is useful:

```python
x = x + 1                 # Compensate for border
```

#### 7.4. Documentation Strings

7.4.1. Use docstrings for all public modules, functions, classes, and methods.
7.4.2. Triple double quotes are the standard format.
7.4.3. Docstrings should describe the method’s purpose and calling conventions.
7.4.4. One-line docstrings fit on one line: `"""Return the pathname of foo."""`
7.4.5. Multi-line docstrings: first line is a summary, followed by a blank line, then detailed description.

---

### 8. Naming Conventions

#### 8.1. Descriptive Naming Styles

8.1.1. Avoid single-character names, except for counters (`i`, `j`, `k`) and temporary vars (`x`, `y`, etc.).
8.1.2. Names should be descriptive and readable.

#### 8.2. Naming Styles

| Style                        | Example                              |
| ---------------------------- | ------------------------------------ |
| lowercase                    | `variable`                           |
| lowercase_with_underscores   | `function_name`                      |
| CapitalizedWords (CamelCase) | `ClassName`                          |
| mixedCase                    | `methodName` (discouraged in Python) |
| CAPITALIZED_WITH_UNDERSCORES | `CONSTANT_NAME` (discouraged in Python) |

#### 8.3. Prescriptive Naming Conventions

8.3.1. Modules: short, lowercase names; underscores if needed.
8.3.2. Packages: short, lowercase names (no underscores preferred).
8.3.3. Classes: `CapWords` convention.
8.3.4. Exceptions: class naming, ending with “Error” if applicable.
8.3.5. Functions: lowercase, words separated by underscores.
8.3.6. Global variables: follow function naming rules.
8.3.7. Instance variables: lowercase_with_underscores.
8.3.8. Non-public methods/vars: prefix with `_`.
8.3.9. “Magic” methods: use double underscores only for standard names like `__init__`, `__str__`.
8.3.10. Constants: all uppercase with underscores.

---

### 9. Programming Recommendations

9.1. Code for readability and simplicity.
9.2. Avoid complex expressions; use parentheses for clarity.
9.3. Don’t compare Boolean values to `True` or `False`.
9.4. Use `is` or `is not` to compare with `None`.
9.5. Don’t rely on equality for None comparison.
9.6. Use `if seq:` or `if not seq:` instead of comparing length to zero.
9.7. Don’t use mutable default arguments in function definitions.
9.8. Use `startswith()` and `endswith()` instead of slicing for string prefixes/suffixes.
9.9. Use `isinstance()` for type checks instead of direct type comparisons.
9.10. For sequences, prefer list comprehensions or generator expressions.
9.11. Use `.join()` for string concatenation instead of `+`.
9.12. Always close files — preferably with `with open(...) as f:` context managers.
9.13. Use explicit imports and avoid polluting namespaces.
9.14. Use function annotations and type hints where appropriate.
9.15. Keep function signatures simple and explicit.
9.16. Don’t shadow built-in names.
9.17. Follow the principle: *“Readability counts.”*

---

### 10. Programming Recommendations – Continuations from the Appendix

9.1. Prefer explicit over implicit.
9.2. Avoid “magic numbers.”
9.3. Use enumerations or named constants for clarity.
9.4. Keep lines and functions short.
9.5. Break large code blocks into logical sections.

---

### 11. Design for Inheritance

10.1. Use clear public and internal interfaces.
10.2. Document public methods.
10.3. Use one leading underscore for non-public names.
10.4. Avoid name clashes with subclasses by not using double underscores unnecessarily.

---