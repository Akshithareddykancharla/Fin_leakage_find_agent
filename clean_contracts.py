from pypdf import PdfReader

reader = PdfReader("data/Nimbus_Wireless_Acme_Agreement.pdf")

cleaned_lines = []

for page_number, page in enumerate(reader.pages, start=1):

    text = page.extract_text()

    for line in text.splitlines():

        if line.startswith("Fictional sample contract"):
            continue

        if "| Page" in line:
            continue

        if not line.strip():
            continue

        cleaned_lines.append((page_number, line))

for page_number, line in cleaned_lines:

    print(f"Page {page_number}: {line}")