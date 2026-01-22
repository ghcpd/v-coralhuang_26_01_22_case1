"""
Test suite for PrettyTable none_format fix

This module contains tests to ensure that None values with none_format set
behave consistently with direct string values, without incorrect line wrapping.
"""

import unittest
from prettytable import PrettyTable


class TestNoneFormatWidth(unittest.TestCase):
    """Test cases for none_format width and line-wrapping behavior"""

    def test_none_format_with_header_no_wrapping(self):
        """Test that None + none_format doesn't wrap with header=True"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        
        output = t.get_string()
        
        # The string "0123456789" should appear on a single line
        # Check that the full string is present in the output
        self.assertIn("0123456789", output)
        
        # Check that the string is NOT split across multiple lines
        # by verifying that it appears as a complete substring
        lines = output.split('\n')
        found_complete = any("0123456789" in line for line in lines)
        self.assertTrue(found_complete, 
                       "The none_format string should appear on a single line")
        
        # Verify it's not wrapped by checking that fragments like "0123456" + "789"
        # don't appear on separate lines
        data_lines = [line for line in lines if '|' in line and '-' not in line]
        # Filter to just data rows (not header)
        data_only = [line for line in data_lines if 'Field' not in line]
        self.assertEqual(len(data_only), 1, 
                        "Should have exactly one data line, not wrapped")

    def test_none_format_without_header_no_wrapping(self):
        """Test that None + none_format doesn't wrap with header=False"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        t.header = False
        
        output = t.get_string()
        
        # The string "0123456789" should appear on a single line
        self.assertIn("0123456789", output)
        
        # Check that the string appears complete on one line
        lines = output.split('\n')
        found_complete = any("0123456789" in line for line in lines)
        self.assertTrue(found_complete,
                       "The none_format string should appear on a single line")
        
        # Count data lines (lines with | but not -)
        data_lines = [line for line in lines if '|' in line and '-' not in line]
        self.assertEqual(len(data_lines), 1,
                        "Should have exactly one data line, not wrapped")

    def test_direct_string_with_header(self):
        """Test that direct string value is not wrapped with header=True"""
        t = PrettyTable()
        t.add_row(["0123456789"])
        
        output = t.get_string()
        
        # String should appear complete
        self.assertIn("0123456789", output)
        
        # Should be on a single line
        lines = output.split('\n')
        data_lines = [line for line in lines if '|' in line and '-' not in line]
        data_only = [line for line in data_lines if 'Field' not in line]
        self.assertEqual(len(data_only), 1,
                        "Should have exactly one data line, not wrapped")

    def test_direct_string_without_header(self):
        """Test that direct string value is not wrapped with header=False"""
        t = PrettyTable()
        t.add_row(["0123456789"])
        t.header = False
        
        output = t.get_string()
        
        # String should appear complete
        self.assertIn("0123456789", output)
        
        # Should be on a single line
        lines = output.split('\n')
        data_lines = [line for line in lines if '|' in line and '-' not in line]
        self.assertEqual(len(data_lines), 1,
                        "Should have exactly one data line, not wrapped")

    def test_none_format_matches_direct_string_with_header(self):
        """Test that None + none_format matches direct string behavior with header=True"""
        # Table with None + none_format
        t1 = PrettyTable()
        t1.add_row([None])
        t1.none_format = "0123456789"
        output1 = t1.get_string()
        
        # Table with direct string
        t2 = PrettyTable()
        t2.add_row(["0123456789"])
        output2 = t2.get_string()
        
        # Both should have the same structure
        lines1 = output1.split('\n')
        lines2 = output2.split('\n')
        
        # Same number of lines
        self.assertEqual(len(lines1), len(lines2),
                        "Both tables should have the same number of lines")
        
        # Both should have "0123456789" as a complete string
        self.assertIn("0123456789", output1)
        self.assertIn("0123456789", output2)

    def test_none_format_matches_direct_string_without_header(self):
        """Test that None + none_format matches direct string behavior with header=False"""
        # Table with None + none_format
        t1 = PrettyTable()
        t1.add_row([None])
        t1.none_format = "0123456789"
        t1.header = False
        output1 = t1.get_string()
        
        # Table with direct string
        t2 = PrettyTable()
        t2.add_row(["0123456789"])
        t2.header = False
        output2 = t2.get_string()
        
        # Both should have the same structure
        lines1 = output1.split('\n')
        lines2 = output2.split('\n')
        
        # Same number of lines
        self.assertEqual(len(lines1), len(lines2),
                        "Both tables should have the same number of lines")
        
        # Both should have "0123456789" as a complete string
        self.assertIn("0123456789", output1)
        self.assertIn("0123456789", output2)

    def test_none_format_with_multiple_columns(self):
        """Test none_format with multiple columns"""
        t = PrettyTable(["Col1", "Col2", "Col3"])
        t.add_row([None, "regular", None])
        t.none_format = "REPLACEMENT"
        
        output = t.get_string()
        
        # Should have two REPLACEMENT values
        self.assertEqual(output.count("REPLACEMENT"), 2)
        # Should have one regular value
        self.assertIn("regular", output)
        
        # Neither REPLACEMENT should be wrapped
        lines = output.split('\n')
        replacement_lines = [line for line in lines if "REPLACEMENT" in line]
        # Should appear once per data row
        self.assertEqual(len(replacement_lines), 1,
                        "REPLACEMENT should appear in a single row")

    def test_none_format_longer_than_header(self):
        """Test none_format string longer than header"""
        t = PrettyTable(["A"])
        t.add_row([None])
        t.none_format = "VeryLongReplacementString"
        
        output = t.get_string()
        
        # The long string should appear complete, not wrapped
        self.assertIn("VeryLongReplacementString", output)
        
        lines = output.split('\n')
        # Should find the complete string in one line
        found = any("VeryLongReplacementString" in line for line in lines)
        self.assertTrue(found, "Long replacement should be on a single line")


class TestNoneFormatEdgeCases(unittest.TestCase):
    """Test edge cases for none_format"""

    def test_none_format_with_newlines_in_string(self):
        """Test none_format with newlines in the replacement string"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "Line1\nLine2"
        
        output = t.get_string()
        
        # Both lines should appear
        self.assertIn("Line1", output)
        self.assertIn("Line2", output)

    def test_none_format_empty_string(self):
        """Test none_format with empty string"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = ""
        
        output = t.get_string()
        
        # Should render successfully (empty cell)
        self.assertIsInstance(output, str)


if __name__ == "__main__":
    unittest.main()
