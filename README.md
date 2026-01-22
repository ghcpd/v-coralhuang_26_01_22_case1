# PrettyTable None Format Fix

This repository contains a fix for the none_format width/line-wrapping issue in PrettyTable.

## Problem

PrettyTable had an issue where None values with a long none_format string would cause incorrect column width calculation or unexpected line wrapping. The behavior was inconsistent between header=True and header=False.

## Fix

The fix ensures that None values are formatted to their none_format string during the formatting phase, so that width calculations use the correct string length.

## Running the Reproduction Script

To see the issue (before fix) or verify the fix:

```bash
python repro.py
```

This will show the table with None formatted as "0123456789" in both header=True and header=False modes, and compare with direct string insertion.

## Running the Tests

To run the automated tests:

```bash
./run_tests.bat
```

The tests verify that the none_format string is not split across lines in both header modes, and that it behaves identically to inserting the string directly.