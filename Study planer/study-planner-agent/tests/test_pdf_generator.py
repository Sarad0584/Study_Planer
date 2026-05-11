"""Tests for pdf_generator module."""

import os
from agent.pdf_generator import generate_weekly_pdf


def test_generate_weekly_pdf_returns_path():
    """Test that PDF generator returns a file path."""
    topics_data = [{"topic": "Test Topic", "summary": "Test summary"}]
    path = generate_weekly_pdf(1, "TEST", topics_data, output_dir="outputs/pdfs")
    assert path.endswith(".pdf")
    assert "week_1" in path
