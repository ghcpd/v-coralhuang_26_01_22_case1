#!/usr/bin/env python
"""Automated tests for the None format width / line-wrapping fix in PrettyTable"""

import unittest
from prettytable import PrettyTable


class TestNoneFormatWidth(unittest.TestCase):
    """Test cases for None format width handling."""

    def test_none_format_no_wrapping_with_header(self):
        """Test that none_format string doesn't wrap with header=True."""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        output = str(t)
        
        # Check that the full string appears on a single line
        lines = output.split('\n')
        # The data line should contain the full string without wrapping
        found_full_string = False
        for line in lines:
            if "0123456789" in line:
                found_full_string = True
                # Verify the string is not split (i.e., line contains it as a unit)
                self.assertIn("0123456789", line)
        
        self.assertTrue(found_full_string, "Full string should appear in output")
        # Count lines - should not have excessive wrapping
        # A simple table with one row should have: hrule, header, hrule, data, hrule = 5 lines
        self.assertLessEqual(len([l for l in lines if l.strip()]), 6, 
                            "Table should not have excessive line wrapping")

    def test_none_format_no_wrapping_without_header(self):
        """Test that none_format string doesn't wrap with header=False."""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        t.header = False
        output = str(t)
        
        # Check that the full string appears on a single line
        lines = output.split('\n')
        found_full_string = False
        for line in lines:
            if "0123456789" in line:
                found_full_string = True
                self.assertIn("0123456789", line)
        
        self.assertTrue(found_full_string, "Full string should appear in output")
        # Count lines - should not have excessive wrapping
        # A simple table with one row should have: hrule, data, hrule = 3 lines
        self.assertLessEqual(len([l for l in lines if l.strip()]), 4, 
                            "Table should not have excessive line wrapping")

    def test_direct_string_no_wrapping_with_header(self):
        """Test that direct string doesn't wrap with header=True."""
        t = PrettyTable()
        t.add_row(["0123456789"])
        output = str(t)
        
        lines = output.split('\n')
        found_full_string = False
        for line in lines:
            if "0123456789" in line:
                found_full_string = True
                self.assertIn("0123456789", line)
        
        self.assertTrue(found_full_string, "Full string should appear in output")
        self.assertLessEqual(len([l for l in lines if l.strip()]), 6)

    def test_direct_string_no_wrapping_without_header(self):
        """Test that direct string doesn't wrap with header=False."""
        t = PrettyTable()
        t.add_row(["0123456789"])
        t.header = False
        output = str(t)
        
        lines = output.split('\n')
        found_full_string = False
        for line in lines:
            if "0123456789" in line:
                found_full_string = True
                self.assertIn("0123456789", line)
        
        self.assertTrue(found_full_string, "Full string should appear in output")
        self.assertLessEqual(len([l for l in lines if l.strip()]), 4)

    def test_none_format_matches_direct_string_behavior(self):
        """Test that None + none_format behaves like direct string."""
        # Create table with None and none_format
        t1 = PrettyTable()
        t1.add_row([None])
        t1.none_format = "0123456789"
        output1 = str(t1)
        
        # Create table with direct string
        t2 = PrettyTable()
        t2.add_row(["0123456789"])
        output2 = str(t2)
        
        # Both should have the same width (same content should fit in same width)
        lines1 = output1.split('\n')
        lines2 = output2.split('\n')
        
        # Check that both have similar line counts
        self.assertAlmostEqual(len(lines1), len(lines2), delta=1,
                              msg="None + none_format should have similar line count as direct string")
        
        # Check that both contain the full string
        self.assertTrue(any("0123456789" in line for line in lines1))
        self.assertTrue(any("0123456789" in line for line in lines2))

    def test_none_format_multiple_rows(self):
        """Test that none_format works correctly with multiple rows."""
        t = PrettyTable()
        t.field_names = ["Column1", "Column2"]
        t.add_row([None, "data"])
        t.add_row(["data", None])
        t.none_format = "0123456789"
        output = str(t)
        
        lines = output.split('\n')
        # Count how many times the full string appears
        full_string_count = sum(1 for line in lines if "0123456789" in line)
        self.assertEqual(full_string_count, 2, "Both None values should be formatted as full string")

    def test_none_format_with_longer_string(self):
        """Test with a longer none_format string."""
        t = PrettyTable()
        t.add_row([None])
        long_string = "This is a longer none format string"
        t.none_format = long_string
        output = str(t)
        
        # The string might wrap due to max_width, but it should be present
        self.assertIn(long_string, output, "Long string should appear in output")

    def test_none_format_empty_string(self):
        """Test with empty none_format string."""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = ""
        output = str(t)
        
        # Should not contain "None" string
        # But might have empty cells
        self.assertNotIn("None", output, "Should not show 'None' string when none_format is empty")

    def test_none_format_special_characters(self):
        """Test with special characters in none_format."""
        t = PrettyTable()
        t.add_row([None])
        special_string = "!@#$%^&*()"
        t.none_format = special_string
        output = str(t)
        
        self.assertIn(special_string, output, "Special characters should be preserved")

    def test_column_width_consistency(self):
        """Test that column width is calculated based on none_format value."""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "12345678901234567890"  # 20 characters
        output = str(t)
        
        # Find the data line (should have the formatted string)
        lines = output.split('\n')
        data_lines = [l for l in lines if "12345678901234567890" in l]
        self.assertTrue(len(data_lines) > 0, "Formatted string should appear")
        
        # The column should be wide enough to fit the string without wrapping
        # Check that we don't have multiple data lines wrapping the same cell
        self.assertEqual(len(data_lines), 1, "String should not be wrapped across multiple lines")


if __name__ == '__main__':
    unittest.main()
