import os
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def build_pdf(output_pdf="week10_screenshots.pdf"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    pw, ph = A4

    imgs = [
        ("edge_gateway.py output", os.path.join("week10_edge_storage", "1_gateway.png")),
        ("mqtt_sensor.py output", os.path.join("week10_edge_storage", "2_sensor.png")),
        ("mqtt_actuator.py output", os.path.join("week10_edge_storage", "3_actuator.png")),
        ("SQLite view of stored data (edge_data.db)", os.path.join("week10_edge_storage", "4_sqlite.png")),
        ("query_database.py output", os.path.join("week10_edge_storage", "5_query.png")),
    ]

    names = [
        "Zarylbek Attokurov",
        "Umarov Azamzhan",
        "Rysbekov Alaman",
    ]

    cv = canvas.Canvas(output_pdf, pagesize=A4)

    # Page 1: Replace former titles with student names
    cv.setFont("Helvetica-Bold", 14)
    y = ph - 55
    for name in names:
        cv.drawString(50, y, name)
        y -= 18

    top = ph - 120
    for n, (cap, f) in enumerate(imgs, 1):
        im = Image.open(f)
        iw, ih = im.size
        s = min((pw - 100) / iw, (top - 60) / ih)
        cv.setFont("Helvetica-Bold", 13)
        cv.drawString(50, top, f"{n}. {cap}")
        cv.drawImage(f, 50, top - 12 - ih * s, iw * s, ih * s)
        cv.showPage()
        top = ph - 60

    cv.save()
    print(f"Generated {output_pdf} successfully.")

if __name__ == "__main__":
    build_pdf()

