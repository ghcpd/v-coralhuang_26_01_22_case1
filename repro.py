#!/usr/bin/env python
"""Reproduction script for the None format width / line-wrapping issue in PrettyTable"""

from prettytable import PrettyTable

print("=" * 60)
print("Test 1: None with none_format='0123456789' and header=True")
print("=" * 60)
t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print(t)

print()
print("=" * 60)
print("Test 2: None with none_format='0123456789' and header=False")
print("=" * 60)
t.header = False
print(t)

print()
print("=" * 60)
print("Test 3: Direct string '0123456789' with header=True (for comparison)")
print("=" * 60)
t2 = PrettyTable()
t2.add_row(["0123456789"])
print(t2)

print()
print("=" * 60)
print("Test 4: Direct string '0123456789' with header=False (for comparison)")
print("=" * 60)
t2.header = False
print(t2)
