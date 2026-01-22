# PrettyTable none_format Width Fix

This repository contains a fix for the PrettyTable `none_format` width and line-wrapping issue, along with comprehensive tests and reproduction scripts.

## Problem Description

PrettyTable had a rendering issue when handling `None` values with `none_format` set. When the `none_format` string was relatively long, the table output showed incorrect column width and unexpected line wrapping. The behavior was inconsistent between `header=True` and `header=False`.

### Before the Fix

```python
t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print(t)
```

**Output (incorrect):**
```
+---------+
| Field 1 |
+---------+
| 0123456 |  # String incorrectly wrapped
|   789   |  # across multiple lines
+---------+
```

### After the Fix

**Output (correct):**
```
+------------+
|  Field 1   |
+------------+
| 0123456789 |  # String on single line
+------------+
```

## Root Cause Analysis

The issue occurred due to a mismatch in when the `none_format` replacement was applied:

1. **Width Calculation Phase** (`_compute_widths` function):
   - The `_format_value` function was called to format row values
   - When the value was `None`, it was converted to the string `"None"` (4 characters)
   - Column widths were calculated based on this `"None"` string

2. **Rendering Phase** (`_stringify_row` function):
   - The `none_format` replacement was applied, changing `"None"` to the actual replacement string (e.g., `"0123456789"` - 10 characters)
   - But the column width had already been set to 4 characters
   - This caused the longer string to be wrapped via `textwrap.fill`

The key insight: **The string used for width calculation must be the same as the string used for rendering.**

## The Fix

The fix moves the `none_format` replacement from the rendering phase to the formatting phase:

### Modified Functions

1. **`_format_value` (lines 1485-1498):**
   ```python
   def _format_value(self, field, value):
       if isinstance(value, int) and field in self._int_format:
           return ("%%%sd" % self._int_format[field]) % value
       elif isinstance(value, float) and field in self._float_format:
           return ("%%%sf" % self._float_format[field]) % value

       formatter = self._custom_format.get(field, (lambda f, v: str(v)))
       formatted = formatter(field, value)
       
       # Apply none_format replacement if value is None
       if formatted == "None" and self.none_format.get(field) is not None:
           formatted = self.none_format[field]
       
       return formatted
   ```

2. **`_stringify_row` (lines 1834-1846):**
   - Removed the duplicate `none_format` replacement logic
   - Now only handles width enforcement via textwrap

This ensures that:
- Width calculation uses the actual replacement string
- No duplicate replacement occurs
- Behavior is consistent regardless of header settings

## Running the Reproduction Script

To see the issue demonstration and verify the fix:

```bash
python repro.py
```

Or on Windows with the virtual environment:
```bash
C:/Bug_Bash/26_01_22/Claude-sonnet-4.5/.venv/Scripts/python.exe repro.py
```

The script will show:
1. The behavior of `None` with `none_format` (now fixed)
2. A comparison with direct string values (should match)

## Running the Tests

### Quick Test Run

Use the provided test runner script:

```bash
python run_tests
```

Or on Unix-like systems (after making it executable):
```bash
chmod +x run_tests
./run_tests
```

The `run_tests` script will:
- Check and install dependencies automatically (wcwidth)
- Run all tests with verbose output
- Return exit code 0 on success, non-zero on failure

### Manual Test Run

If you prefer to run tests manually:

```bash
python -m unittest test_none_format.py -v
```

## Test Coverage

The test suite (`test_none_format.py`) includes:

### Regression Tests
1. **`test_none_format_with_header_no_wrapping`**: Verifies `None` + `none_format` doesn't wrap with `header=True`
2. **`test_none_format_without_header_no_wrapping`**: Verifies `None` + `none_format` doesn't wrap with `header=False`

### Comparison Tests
3. **`test_direct_string_with_header`**: Direct string value behavior with `header=True`
4. **`test_direct_string_without_header`**: Direct string value behavior with `header=False`
5. **`test_none_format_matches_direct_string_with_header`**: Ensures None + none_format matches direct string
6. **`test_none_format_matches_direct_string_without_header`**: Same comparison with `header=False`

### Additional Coverage
7. **`test_none_format_with_multiple_columns`**: Multiple columns with some None values
8. **`test_none_format_longer_than_header`**: Replacement string longer than header text
9. **`test_none_format_with_newlines_in_string`**: Replacement string containing newlines
10. **`test_none_format_empty_string`**: Empty string as replacement

All test assertions are stable and based on:
- Presence of complete strings in output
- Line structure analysis
- No dependency on exact border formatting

## Files in This Repository

- **`prettytable/`**: The PrettyTable library with the fix applied
  - `__init__.py`: Package initialization
  - `prettytable.py`: Main library with the fix (lines 1485-1498, 1834-1846)
  - `colortable.py`: Color table support
  
- **`repro.py`**: Reproduction script demonstrating the issue and fix

- **`test_none_format.py`**: Comprehensive test suite (10 tests)

- **`run_tests`**: One-click test execution script

- **`README.md`**: This file

## Dependencies

- Python 3.7+
- wcwidth (automatically installed by `run_tests` if needed)

## Summary

This fix ensures that `None` values with `none_format` set behave identically to direct string values, with no unexpected line wrapping. The solution is minimal and surgical: move the replacement to happen before width calculation, not after.
