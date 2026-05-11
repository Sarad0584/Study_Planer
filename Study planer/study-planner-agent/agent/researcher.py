"""
Researcher Module
Collects information for study topics via web/APIs.
"""

import json
import os
from datetime import datetime


def research_topic(subject, topic):
    """
    Collect information for a given topic.
    
    Args:
        subject: Subject code (e.g., 'CN')
        topic: Topic name (e.g., 'Distance Vector Routing')
    
    Returns:
        dict: Collected research data
    """
    print(f"      [Wikipedia] Searching for: {topic}...")
    try:
        import wikipedia
        # Search for the best match
        search_results = wikipedia.search(topic)
        if search_results:
            best_match = search_results[0]
            # Fetch summary and page details
            summary = wikipedia.summary(best_match, sentences=5)
            page = wikipedia.page(best_match, auto_suggest=False)
            url = page.url
            key_concepts = [cat for cat in page.categories if not cat.startswith("Articles")][:5]
        else:
            summary = "No Wikipedia results found."
            url = ""
            key_concepts = []
    except Exception as e:
        print(f"      [Wikipedia Error] {e}")
        summary = f"Error fetching data: {str(e)}"
        url = ""
        key_concepts = []

    data = {
        "subject": subject,
        "topic": topic,
        "collected_at": datetime.now().isoformat(),
        "sources": [url] if url else [],
        "summary": summary,
        "key_concepts": key_concepts,
        "notes": ""
    }
    return data


def save_research_data(data, base_dir="data/topics"):
    """Save collected research data to a JSON file."""
    subject = data.get("subject", "unknown")
    topic = data.get("topic", "unknown").lower().replace(" ", "_")

    subject_dir = os.path.join(base_dir, subject)
    os.makedirs(subject_dir, exist_ok=True)

    filepath = os.path.join(subject_dir, f"{topic}.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return filepath
