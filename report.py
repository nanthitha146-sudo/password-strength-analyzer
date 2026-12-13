from datetime import datetime
from fpdf import FPDF


def build_report(result):
    """Build a PDF report from an analysis result. Returns bytes.
    The password itself is never included."""
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Password Strength Report", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 10)
    stamp = datetime.now().strftime("%d %b %Y, %H:%M")
    pdf.cell(0, 8, "Generated on " + stamp, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "Summary", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, "Strength: " + str(result["label"]) + " (" + str(result["score"]) + "/100)", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Length: " + str(result["length"]) + " characters", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Entropy: " + str(result["entropy"]) + " bits", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 7, "Estimated time to crack: " + str(result["crack_time"]), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "Checklist", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    for name, passed in result["checks"].items():
        mark = "[PASS] " if passed else "[FAIL] "
        pdf.cell(0, 7, mark + name, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 9, "Recommendations", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    for tip in result["tips"]:
        pdf.multi_cell(0, 7, "- " + tip, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(0, 6, "Note: your password is not stored or included in this report.")

    return bytes(pdf.output())