from running import parse_time, convert_to_hours
import pytest

def test_parse_time_minutes_and_seconds():
    assert parse_time("45:30") == 2730

def test_hour_minutes_seconds():
    assert parse_time("1:05:30") == 3930

def test_seconds_only():
    assert parse_time("45") == 45

def test_convert_to_hours():
    assert convert_to_hours(3930) == "1:05:30"

def test_convert_to_minutes():
    assert convert_to_hours(330) == "05:30"

def test_parse_time_too_many_colons():
    with pytest.raises(ValueError):
        parse_time("1:2:3:4")


def test_parse_time_text_only():
    with pytest.raises(ValueError):
        parse_time("abc")

def test_run_around_parse_time_convert_to_hours():
    original = "1:05:30"
    assert convert_to_hours(parse_time("1:05:30")) == original