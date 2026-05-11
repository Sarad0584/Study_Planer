"""
PDF Generator Module
Builds weekly study PDFs from collected materials.
"""

import os


def generate_weekly_pdf(week_number, subject, topics_data, output_dir="outputs/pdfs"):
    """
    Generate a weekly study PDF.
    
    Args:
        week_number: Week number for the PDF
        subject: Subject code (e.g., 'CN')
        topics_data: List of topic data dicts to include
        output_dir: Directory to save the PDF
    
    Returns:
        str: Path to the generated PDF
    """
    os.makedirs(output_dir, exist_ok=True)

    # Build filename
    topic_names = "_".join(
        t.get("topic", "unknown").replace(" ", "_") for t in topics_data
    )
    filename = f"week_{week_number}_{subject}_{topic_names}.pdf"
    filepath = os.path.join(output_dir, filename)

    try:
        from fpdf import FPDF
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=16, style="B")
        pdf.cell(200, 10, txt=f"Week {week_number} - {subject} Study Materials", ln=True, align="C")
        pdf.ln(10)
        
        for t in topics_data:
            topic = t.get("topic", "Unknown")
            summary = t.get("summary", "No summary provided.")
            concepts = ", ".join(t.get("key_concepts", []))
            sources = ", ".join(t.get("sources", []))
            
            # Topic title
            pdf.set_font("Arial", size=14, style="B")
            pdf.cell(200, 10, txt=f"Topic: {topic}", ln=True)
            
            # Summary
            pdf.set_font("Arial", size=12)
            pdf.multi_cell(0, 8, txt=f"Summary:\n{summary}")
            pdf.ln(5)
            
            # Concepts
            if concepts:
                pdf.set_font("Arial", size=11, style="I")
                pdf.multi_cell(0, 8, txt=f"Key Concepts: {concepts}")
                
            # Sources
            if sources:
                pdf.set_font("Arial", size=10, style="U")
                pdf.multi_cell(0, 8, txt=f"Sources: {sources}")
                
            pdf.ln(10)
            
        pdf.output(filepath)
        print(f"[PDF Generator] Generated PDF: {filepath}")
    except Exception as e:
        print(f"[PDF Generator] Error generating PDF: {e}")
        
    return filepath


def generate_all_weekly_pdfs(week_number, topics_by_subject, output_dir="outputs/pdfs"):
    """Generate PDFs for all subjects for a given week."""
    generated = []
    for subject, topics_data in topics_by_subject.items():
        path = generate_weekly_pdf(week_number, subject, topics_data, output_dir)
        generated.append(path)
    return generated
