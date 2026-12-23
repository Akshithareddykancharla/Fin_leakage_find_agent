from pypdf import PdfReader

reader = PdfReader("data/Nimbus_Wireless_Acme_Agreement.pdf")

print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
    print(f"\n--- Page {page_number} ---\n")
    print(page.extract_text())