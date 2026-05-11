"""
Notifier Module
Alerts for upcoming assignment deadlines.
"""


def check_and_notify(assignments):
    """
    Check assignments and send notifications for upcoming deadlines.
    
    Args:
        assignments: List of assignment dicts with deadline info
    """
    for assignment in assignments:
        hours = assignment.get("hours_remaining", None)
        subject = assignment.get("subject", "Unknown")
        title = assignment.get("title", "Untitled")
        deadline = assignment.get("deadline", "N/A")

        if hours is not None:
            if hours <= 0:
                notify(f"⚠️ OVERDUE: {subject} - {title} (was due {deadline})")
            elif hours <= 24:
                notify(f"🔴 URGENT: {subject} - {title} due in {hours:.1f} hours!")
            elif hours <= 72:
                notify(f"🟡 SOON: {subject} - {title} due in {hours:.1f} hours")
            else:
                notify(f"🟢 UPCOMING: {subject} - {title} due on {deadline}")


def notify(message):
    """
    Send a notification to the user.
    
    Args:
        message: Notification message string
    """
    print(f"[NOTIFICATION] {message}")
    try:
        from plyer import notification
        
        notification.notify(
            title="Study Planner Alert",
            message=message,
            app_name="Study Planner Agent",
            timeout=10
        )
    except ImportError:
        pass
    except Exception as e:
        print(f"[Notification Error] {e}")
