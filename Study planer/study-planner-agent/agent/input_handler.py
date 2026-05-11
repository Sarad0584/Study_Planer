"""
Input Handler Module
Parses topic and assignment input from JSON files.
"""

import json
import os


def load_topics(filepath="inputs/topics.json"):
    """Load and parse daily topic inputs from JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Topics file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


def load_assignment(filepath):
    """Load and parse assignment metadata from JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Assignment file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


def get_all_assignments(assignments_dir="data/assignments"):
    """Load all assignment files from the assignments directory."""
    assignments = []
    if not os.path.exists(assignments_dir):
        return assignments

    for filename in os.listdir(assignments_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(assignments_dir, filename)
            assignments.append(load_assignment(filepath))

    return assignments
