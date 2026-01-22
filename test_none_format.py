import unittest
from prettytable import PrettyTable

class TestNoneFormat(unittest.TestCase):

    def test_none_format_no_wrapping_header_true(self):
        """Test that none_format string is not wrapped when header=True"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        output = str(t)
        lines = output.split('\n')
        data_lines = [line for line in lines if '0123456789' in line]
        self.assertEqual(len(data_lines), 1)
        self.assertIn('0123456789', data_lines[0])

    def test_none_format_no_wrapping_header_false(self):
        """Test that none_format string is not wrapped when header=False"""
        t = PrettyTable()
        t.add_row([None])
        t.none_format = "0123456789"
        t.header = False
        output = str(t)
        lines = output.split('\n')
        data_lines = [line for line in lines if '0123456789' in line]
        self.assertEqual(len(data_lines), 1)
        self.assertIn('0123456789', data_lines[0])

    def test_direct_string_no_wrapping_header_true(self):
        """Test that direct string behaves the same when header=True"""
        t = PrettyTable()
        t.add_row(["0123456789"])
        output = str(t)
        lines = output.split('\n')
        data_lines = [line for line in lines if '0123456789' in line]
        self.assertEqual(len(data_lines), 1)
        self.assertIn('0123456789', data_lines[0])

    def test_direct_string_no_wrapping_header_false(self):
        """Test that direct string behaves the same when header=False"""
        t = PrettyTable()
        t.add_row(["0123456789"])
        t.header = False
        output = str(t)
        lines = output.split('\n')
        data_lines = [line for line in lines if '0123456789' in line]
        self.assertEqual(len(data_lines), 1)
        self.assertIn('0123456789', data_lines[0])

if __name__ == '__main__':
    unittest.main()