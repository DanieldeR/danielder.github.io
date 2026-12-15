"""Render resume.json to a one-page PDF. Usage: python3 render_resume.py resume.json out.pdf
Text is plain; only two markups are allowed inside strings: **bold** and [text](url).
The script tries font sizes from 11pt down to 10pt and keeps the LARGEST that fits on one page.
If nothing fits at 10pt it exits with an error: then you must CUT WORDS (never shrink below 10pt)."""
import sys, json, re, os, tempfile
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem, HRFlowable, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from pypdf import PdfReader

# Trailing "(2019 – 2022)" / "(2017)" / "(2025 – present)": pulled out and right-aligned (Dan, 2026-12-12: dates always right-aligned).
DATE_TAIL = re.compile(r"\s*\((\d{4}(?:\s*[–-]\s*(?:\d{4}|[Pp]resent))?)\)\s*$")
DATE_W = 1.0 * inch
NO_PAD = TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                     ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                     ("VALIGN", (0, 0), (-1, -1), "TOP")])

def markup(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r'<link href="\2" color="#1a4fa0">\1</link>', s)
    return s

def build(data, out, body_pt):
    lead = body_pt * 1.25
    doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.6*inch, rightMargin=0.6*inch,
                            topMargin=0.4*inch, bottomMargin=0.25*inch, title=data["name"] + " - Resume", author=data["name"])
    st = {
        "name": ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=18, leading=21, spaceAfter=2),
        "contact": ParagraphStyle("c", fontName="Helvetica", fontSize=body_pt, leading=lead, textColor=colors.HexColor("#333333")),
        "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=body_pt+1.5, leading=(body_pt+1.5)*1.2, spaceBefore=7, spaceAfter=1),
        "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=body_pt, leading=lead, spaceBefore=4, spaceAfter=1),
        "body": ParagraphStyle("b", fontName="Helvetica", fontSize=body_pt, leading=lead),
    }
    st["sub"] = ParagraphStyle("sub", parent=st["h3"], spaceBefore=2)
    story = []
    def h2(t):
        story.append(Paragraph(markup(t).upper(), st["h2"]))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#999999"), spaceAfter=3))
    st["date"] = ParagraphStyle("d", parent=st["body"], alignment=2, textColor=colors.HexColor("#555555"))
    st["date_h"] = ParagraphStyle("dh", parent=st["h3"], fontName="Helvetica", alignment=2, textColor=colors.HexColor("#555555"))
    width = doc.width - 12  # the frame pads 6pt on each side
    def dated(text, style, date_style, w, date=None):
        """Text on the left, date flush right. Returns a flowable."""
        if date is None:
            m = DATE_TAIL.search(text)
            if not m:
                return Paragraph(markup(text), style)
            text, date = text[:m.start()], m.group(1)
        date = date.replace("present", "Present")
        t = Table([[Paragraph(markup(text), style), Paragraph(markup(date), date_style)]], colWidths=[w - DATE_W, DATE_W])
        t.setStyle(NO_PAD); t.hAlign = "LEFT"
        if style.spaceBefore:
            t.spaceBefore = style.spaceBefore
        return t
    def bullets(items):
        story.append(ListFlowable([ListItem(dated(i, st["body"], st["date"], width - 11), leftIndent=11, value="•") for i in items],
                                  bulletType="bullet", start="•", leftIndent=11, bulletFontSize=body_pt-1))
    story.append(Paragraph(markup(data["name"]), st["name"]))
    story.append(Paragraph(markup(data["contact"]), st["contact"]))
    h2("Summary"); story.append(Paragraph(markup(data["summary"]), st["body"]))
    h2("Work Experience")
    for job in data["experience"]:
        story.append(dated(f'{job["title"]} | {job["org"]}', st["h3"], st["date_h"], width, date=job["dates"]))
        bullets(job["bullets"])
    for sec in data.get("extra_sections", []):
        h2(sec["heading"])
        for g in sec["groups"]:
            if g.get("label"): story.append(Paragraph(markup(g["label"]), st["sub"]))
            bullets(g["bullets"])
    h2("Education")
    for part in data["education"].split(" · "):
        story.append(dated(part, st["body"], st["date"], width))
    doc.build(story)
    return len(PdfReader(out).pages)

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    data = json.load(open(src, encoding="utf-8"))
    for pt in (11, 10.75, 10.5, 10.25, 10):
        tmp = tempfile.mktemp(suffix=".pdf")
        if build(data, tmp, pt) == 1:
            os.replace(tmp, out)
            print(f"OK: 1 page at {pt}pt -> {out}")
            sys.exit(0)
        os.remove(tmp)
    print("FAIL: does not fit on one page at 10pt. Cut words (shorten or remove the weakest bullet) and re-run.")
    sys.exit(1)
