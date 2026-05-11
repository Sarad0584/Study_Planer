"""
Study Planner Agent - Entry Point
"""

from agent.input_handler import load_topics, get_all_assignments
from agent.researcher import research_topic, save_research_data
from agent.scheduler import get_upcoming_deadlines, get_overdue_assignments
from agent.notifier import check_and_notify
from agent.pdf_generator import generate_all_weekly_pdfs
import sys

def main():
    """Main entry point for the study planner agent."""
    print("=" * 50)
    print("  Study Planner Agent")
    print("=" * 50)

    # 1. Load daily topic inputs
    print("\n📚 Loading topics...")
    try:
        topics_data = load_topics("inputs/topics.json")
        topics = topics_data.get("topics", [])
        print(f"   Found {len(topics)} topic(s) for {topics_data.get('date', 'today')}")
    except FileNotFoundError:
        print("   No topics file found. Please create inputs/topics.json")
        topics = []

    # 2. Research each topic
    print("\n🔍 Researching topics...")
    topics_by_subject = {}
    for topic_entry in topics:
        subject = topic_entry.get("subject", "")
        topic = topic_entry.get("topic", "")
        print(f"   Researching: {subject} - {topic}")
        data = research_topic(subject, topic)
        save_research_data(data)
        
        if subject not in topics_by_subject:
            topics_by_subject[subject] = []
        topics_by_subject[subject].append(data)

    # 3. Check assignments and deadlines
    print("\n📋 Checking assignments...")
    assignments = get_all_assignments("data/assignments")
    print(f"   Found {len(assignments)} assignment(s)")

    upcoming = get_upcoming_deadlines(assignments)
    overdue = get_overdue_assignments(assignments)

    if overdue:
        print(f"   ⚠️  {len(overdue)} overdue assignment(s)!")
    if upcoming:
        print(f"   📅 {len(upcoming)} upcoming deadline(s)")

    # 4. Send notifications
    print("\n🔔 Notifications:")
    check_and_notify(upcoming + overdue)

    # 5. Generate weekly PDF
    print("\n📄 PDF Generation:")
    generate_pdf = "--generate-pdf" in sys.argv
    if generate_pdf or topics_by_subject:
        print("   Generating weekly PDFs from collected materials...")
        generated_files = generate_all_weekly_pdfs(1, topics_by_subject)
        for f in generated_files:
            print(f"   -> Created: {f}")
    else:
        print("   No new topics to generate PDF for. Run with --generate-pdf to force.")

    print("\n" + "=" * 50)
    print("  Done!")
    print("=" * 50)


if __name__ == "__main__":
    main()
