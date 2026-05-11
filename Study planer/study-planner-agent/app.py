import os
import json
from datetime import datetime
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from agent.input_handler import load_topics, get_all_assignments
from agent.scheduler import get_upcoming_deadlines, get_overdue_assignments
from agent.researcher import research_topic, save_research_data
from agent.pdf_generator import generate_all_weekly_pdfs

app = Flask(__name__, static_folder='static')
CORS(app)

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/dashboard')
def get_dashboard_data():
    try:
        topics_data = load_topics("inputs/topics.json")
        topics = topics_data.get("topics", [])
    except FileNotFoundError:
        topics = []
        
    assignments = get_all_assignments("data/assignments")
    upcoming = get_upcoming_deadlines(assignments)
    overdue = get_overdue_assignments(assignments)
    
    return jsonify({
        "topics": topics,
        "assignments": {
            "all": assignments,
            "upcoming": upcoming,
            "overdue": overdue
        }
    })

@app.route('/api/run', methods=['POST'])
def run_agent():
    try:
        topics_data = load_topics("inputs/topics.json")
        topics = topics_data.get("topics", [])
        
        topics_by_subject = {}
        results = []
        
        for topic_entry in topics:
            subject = topic_entry.get("subject", "")
            topic = topic_entry.get("topic", "")
            data = research_topic(subject, topic)
            save_research_data(data)
            
            if subject not in topics_by_subject:
                topics_by_subject[subject] = []
            topics_by_subject[subject].append(data)
            results.append(data)
            
        pdfs = generate_all_weekly_pdfs(1, topics_by_subject)
        
        return jsonify({
            "success": True,
            "researched": results,
            "pdfs": pdfs
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/topics', methods=['POST'])
def add_topic():
    try:
        new_topic = request.json
        filepath = "inputs/topics.json"
        
        # Load existing
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = {"date": datetime.now().strftime("%Y-%m-%d"), "topics": []}
            
        data.setdefault("topics", []).append(new_topic)
        
        # Save back
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
            
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/pdfs', methods=['GET'])
def list_pdfs():
    pdf_dir = "outputs/pdfs"
    if not os.path.exists(pdf_dir):
        return jsonify({"pdfs": []})
        
    pdfs = [f for f in os.listdir(pdf_dir) if f.endswith('.pdf')]
    return jsonify({"pdfs": pdfs})

@app.route('/pdfs/<path:filename>')
def serve_pdf(filename):
    return send_from_directory(os.path.abspath("outputs/pdfs"), filename)

if __name__ == '__main__':
    print("Starting server at http://127.0.0.1:5000")
    app.run(debug=True, port=5000)

    # .\run_all.ps1
