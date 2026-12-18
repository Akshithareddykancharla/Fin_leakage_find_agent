from reportlab.pdfgen import canvas
from pathlib import Path

carriers = {
    "Harborline": "HL",
    "Nimbus": "NW",
    "Quillon": "QL",
    "Vertex": "VX"
}

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)

for carrier, prefix in carriers.items():

    agreement_no = f"{prefix}-BSA-2027-0418"

    filename = data_folder / f"{carrier}_Wireless_Acme_Agreement.pdf"

    pdf = canvas.Canvas(str(filename))

    # Page 1
    lines = [
        "Fictional sample contract for training use only.",
        f"{agreement_no} | Page 1",
        "",
        f"Agreement between {carrier} Wireless and Acme.",
        "Effective Date: January 1, 2027",
        "",
        "1. Term and Renewal",
        "1.1 The agreement remains valid for 12 months.",
        "",
        "2. Services and Pricing",
        "2.1 Wireless service costs $40 per line per month.",
        "",
        "3. Service Orders",
        "3.1 Acme may request additional wireless lines.",
        "",
        "4. Service Levels and Support",
        "4.1 Network availability target is 99.9%.",
        "4.2 Service credits apply when targets are not met.",
        "",
        "5. Billing and Payment",
        "5.1 Invoices are issued monthly.",
        "5.2 Payment is due within 30 days."
    ]

    text = pdf.beginText(50, 780)

    for line in lines:
        text.textLine(line)

    pdf.drawText(text)
    pdf.showPage()

    # Page 2
    lines = [
        "Fictional sample contract for training use only.",
        f"{agreement_no} | Page 2",
        "",
        "5.3 Late payment interest is 1.5% per month.",
        "",
        "6. Early Termination",
        "6.1 The early termination fee is $150 per line.",
        "",
        "7. Confidentiality",
        "7.1 Both parties must protect confidential data.",
        "",
        "8. Limitation of Liability",
        "8.1 Liability is limited to agreed service fees.",
        "",
        "9. General Terms",
        "9.1 The laws of Florida govern this agreement.",
        "",
        "10. Signatures",
        "Authorized representatives of both parties."
    ]

    text = pdf.beginText(50, 780)

    for line in lines:
        text.textLine(line)

    pdf.drawText(text)
    pdf.showPage()
    pdf.save()

    print(f"Created: {filename}")