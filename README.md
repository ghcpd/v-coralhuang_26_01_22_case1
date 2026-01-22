# PrettyTable none_format fix & tests ✅

This repository contains a fix for a width / line-wrapping issue when using `none_format` in `PrettyTable`.

Quick start:

- Run the reproduction script:

  ./repro.py

- Run tests (installs pytest if necessary):

  ./run_tests

What was fixed:

- When a `None` value has a per-field `none_format` replacement, the replacement string is now used during column width calculation so that the value is not wrapped unexpectedly.

Tests added in `tests/test_none_format.py` cover header on/off cases and compare `None + none_format` behavior to inserting the equivalent string directly.
