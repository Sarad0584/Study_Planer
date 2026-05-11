"""Tests for input_handler module."""

import pytest
from agent.input_handler import load_topics, load_assignment


def test_load_topics_file_not_found():
    """Test that loading a non-existent file raises FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_topics("nonexistent.json")


def test_load_assignment_file_not_found():
    """Test that loading a non-existent assignment raises FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_assignment("nonexistent.json")
