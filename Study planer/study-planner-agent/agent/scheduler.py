"""
Scheduler Module
Tracks hours remaining and assignment deadlines.
"""

from datetime import datetime, timedelta


def hours_until_deadline(deadline_str):
    """
    Calculate hours remaining until a deadline.
    
    Args:
        deadline_str: Deadline date string in 'YYYY-MM-DD' format
    
    Returns:
        float: Hours remaining (negative if past due)
    """
    deadline = datetime.strptime(deadline_str, "%Y-%m-%d")
    now = datetime.now()
    delta = deadline - now
    return delta.total_seconds() / 3600


def get_upcoming_deadlines(assignments, days_ahead=7):
    """
    Filter assignments with deadlines within the specified number of days.
    
    Args:
        assignments: List of assignment dicts
        days_ahead: Number of days to look ahead
    
    Returns:
        list: Assignments due within the time window
    """
    now = datetime.now()
    cutoff = now + timedelta(days=days_ahead)
    upcoming = []

    for assignment in assignments:
        deadline = datetime.strptime(assignment["deadline"], "%Y-%m-%d")
        if now <= deadline <= cutoff:
            assignment["hours_remaining"] = hours_until_deadline(assignment["deadline"])
            upcoming.append(assignment)

    return sorted(upcoming, key=lambda a: a["deadline"])


def get_overdue_assignments(assignments):
    """Get all assignments that are past their deadline and still pending."""
    now = datetime.now()
    overdue = []

    for assignment in assignments:
        deadline = datetime.strptime(assignment["deadline"], "%Y-%m-%d")
        if deadline < now and assignment.get("status") == "pending":
            overdue.append(assignment)

    return overdue
