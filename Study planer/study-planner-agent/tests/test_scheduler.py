"""Tests for scheduler module."""

from agent.scheduler import hours_until_deadline, get_upcoming_deadlines


def test_hours_until_deadline_future():
    """Test that future deadlines return positive hours."""
    hours = hours_until_deadline("2099-12-31")
    assert hours > 0


def test_hours_until_deadline_past():
    """Test that past deadlines return negative hours."""
    hours = hours_until_deadline("2020-01-01")
    assert hours < 0


def test_get_upcoming_deadlines_empty():
    """Test with empty assignment list."""
    result = get_upcoming_deadlines([], days_ahead=7)
    assert result == []
