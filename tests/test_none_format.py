import pytest
from prettytable import PrettyTable

FULL = "0123456789"

@pytest.mark.parametrize("header", [True, False])
def test_none_format_shows_full_string_in_single_line(header):
    t = PrettyTable()
    t.add_row([None])
    t.none_format = FULL
    t.header = header

    out = str(t)
    # Assert that the full string appears in at least one single output line
    assert any(FULL in line for line in out.splitlines())


@pytest.mark.parametrize("header", [True, False])
def test_none_format_matches_direct_string_behavior(header):
    t_none = PrettyTable()
    t_none.add_row([None])
    t_none.none_format = FULL
    t_none.header = header
    out_none = str(t_none)

    t_str = PrettyTable()
    t_str.add_row([FULL])
    t_str.header = header
    out_str = str(t_str)

    # Both should contain the full string on a single line
    assert any(FULL in line for line in out_none.splitlines())
    assert any(FULL in line for line in out_str.splitlines())

    # The number of lines that contain the full string should be the same
    count_none = sum(1 for line in out_none.splitlines() if FULL in line)
    count_str = sum(1 for line in out_str.splitlines() if FULL in line)
    assert count_none == count_str
