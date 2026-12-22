"""Put your screenshots (.png/.jpg) in screenshots/ then run: python make_report.py"""
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.utils import ImageReader
from detector import ACCURACY

s = getSampleStyleSheet()
story = [Paragraph("ScamShield AI: Scam URL Detection System", s["Title"])]
for head, body in [
    ("Problem", "Students are often tricked by fake and lookalike websites."),
    ("Solution", "A Chrome extension and website that show a safe/risk percentage for a URL."),
    ("Method", "Random Forest on 9 URL features, combined with rules for official and lookalike domains."),
    ("Technology", "Python, Pandas, Scikit-learn, Flask, HTML, CSS, JavaScript."),
    ("Result", f"Test accuracy on the synthetic demo dataset: {ACCURACY:.0%}. This does not measure real-world accuracy."),
    ("Limitations", "Synthetic training data, short brand list, URL-only analysis. It cannot guarantee safety."),
    ("Screenshots", "UI and output:")]:
    story += [Paragraph(head, s["Heading2"]), Paragraph(body, s["BodyText"])]
shots = sorted(p for p in Path("screenshots").glob("*") if p.suffix.lower() in {".png", ".jpg", ".jpeg"})
if not shots:
    raise SystemExit("screenshots/ folder ma pehla screenshot muko.")
for p in shots:
    w, h = ImageReader(str(p)).getSize()
    k = min(450 / w, 500 / h)
    story += [Spacer(1, 12), Image(str(p), w * k, h * k)]
SimpleDocTemplate("Project_Report.pdf").build(story)
print("Project_Report.pdf ready")
