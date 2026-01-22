# PrettyTable None Format Width Fix

## Overview

This repository contains a fix for a bug in PrettyTable where `None` values with a custom `none_format` were causing incorrect column widths and unexpected line wrapping. After the fix, `None` values with `none_format` are displayed identically to inserting the same string directly into the table.

## The Issue

When using PrettyTable with `none_format` set, `None` values would not respect the column width calculation properly:

```python
from prettytable import PrettyTable

t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print(t)  # String was split across multiple lines!
```

**Before the fix:**
```
+---------+
| Field 1 |
+---------+
| 0123456 |
|   789   |
+---------+
```

**After the fix:**
```
+------------+
|  Field 1   |
+------------+
| 0123456789 |
+------------+
```

## Root Cause Analysis

The bug was caused by a timing issue in how `none_format` was applied:

1. **Before the fix**: The `_format_value()` method would convert `None` to the string `"None"` (4 characters). The `_compute_widths()` function would calculate column widths based on this 4-character string.

2. **Later in rendering**: The `_stringify_row()` method would replace `"None"` with the `none_format` string, but this happened AFTER width calculations were complete. The string would then be wrapped to fit the pre-calculated narrow column width.

The key problem was that the string used for width calculation (`"None"`) was different from the string used for rendering (`none_format` value).

## The Fix

The fix relocates where `none_format` is applied:

- **Before**: Applied in `_stringify_row()` during rendering (too late)
- **After**: Applied in `_format_value()` during value formatting (correct time)

This ensures that:
1. The actual display string is known at width calculation time
2. Column widths are calculated correctly
3. No unnecessary line wrapping occurs

### Code Changes

**File**: `prettytable/prettytable.py`

**Change 1**: Modified `_format_value()` method (lines ~1485-1497)
```python
def _format_value(self, field, value):
    if isinstance(value, int) and field in self._int_format:
        return ("%%%sd" % self._int_format[field]) % value
    elif isinstance(value, float) and field in self._float_format:
        return ("%%%sf" % self._float_format[field]) % value

    formatter = self._custom_format.get(field, (lambda f, v: str(v)))
    formatted = formatter(field, value)
    
    # Apply none_format if the formatted value is "None"
    if formatted == "None" and self.none_format.get(field) is not None:
        formatted = self.none_format[field]
    
    return formatted
```

**Change 2**: Removed the redundant `none_format` check from `_stringify_row()` (lines ~1836-1838)
- Removed: `if line == "None" and self.none_format.get(field) is not None: line = self.none_format[field]`

## How to Run

### Run the Reproduction Script

```bash
python repro.py
```

This script demonstrates:
- `None` with `none_format="0123456789"` and `header=True`
- `None` with `none_format="0123456789"` and `header=False`
- Direct string `"0123456789"` with `header=True` (for comparison)
- Direct string `"0123456789"` with `header=False` (for comparison)

### Run the Tests

```bash
python run_tests
```

Or run directly with pytest:
```bash
pytest test_none_format.py -v
```

## Test Coverage

The `test_none_format.py` file includes 10 comprehensive test cases:

1. **Regression Tests**: Verify that `None` with `none_format` doesn't wrap
   - `test_none_format_no_wrapping_with_header` - Tests with header
   - `test_none_format_no_wrapping_without_header` - Tests without header

2. **Comparison Tests**: Verify behavior matches direct strings
   - `test_direct_string_no_wrapping_with_header` - Direct string with header
   - `test_direct_string_no_wrapping_without_header` - Direct string without header
   - `test_none_format_matches_direct_string_behavior` - Comparison test

3. **Extended Tests**: Edge cases and variations
   - `test_none_format_multiple_rows` - Multiple None values
   - `test_none_format_with_longer_string` - Longer format strings
   - `test_none_format_empty_string` - Empty format string
   - `test_none_format_special_characters` - Special characters
   - `test_column_width_consistency` - Width consistency verification

All tests are designed to be stable and not dependent on exact table formatting, focusing instead on the presence and line structure of content.

## Files Modified/Added

- **Modified**: `prettytable/prettytable.py` - Fixed `_format_value()` and `_stringify_row()`
- **Added**: `repro.py` - Reproduction script
- **Added**: `test_none_format.py` - Comprehensive test suite
- **Added**: `run_tests` - Test runner script with dependency installation
- **Added**: `README.md` - This documentation

## Verification

To verify the fix:

```python
from prettytable import PrettyTable

# Test 1: Regression case
t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
output = str(t)
# "0123456789" should appear on a single line (no wrapping)
assert "0123456789" in output
assert output.count("0123456789") == 1

# Test 2: Behavior matches direct string
t1 = PrettyTable()
t1.add_row([None])
t1.none_format = "0123456789"
output1 = str(t1)

t2 = PrettyTable()
t2.add_row(["0123456789"])
output2 = str(t2)

# Both should have similar column widths
assert len(output1.split('\n')) == len(output2.split('\n'))
```

## Summary

This fix ensures that PrettyTable correctly handles `None` values with custom `none_format` strings. The column width is now calculated based on the actual displayed text, eliminating unexpected line wrapping and providing consistent behavior across all table configurations.
