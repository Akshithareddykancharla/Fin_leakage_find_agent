
from pathlib import Path
from datetime import datetime
import uuid
import re
from pypdf import PdfReader


def chunk_contract(file_path):

    reader = PdfReader(file_path)

    filename = Path(file_path).name
    carrier = filename.split("_")[0]

    first_page = reader.pages[0].extract_text()

    agreement_no = re.search(
        r"([\w-]+) \| Page", first_page
    ).group(1)

    date_text = re.search(
        r"Effective Date: (.+)", first_page
    ).group(1).strip()

    effective_date = datetime.strptime(
        date_text, "%B %d, %Y"
    ).strftime("%Y-%m-%d")

    chunks = []

    current_number = 0
    current_title = "Parties"
    current_lines = []
    current_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        for line in page.extract_text().splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("Fictional sample contract"):
                continue

            if "| Page" in line:
                continue

            match = re.match(r"^(\d{1,2})\. ([A-Z].*)$", line)

            if match:

                if current_lines:
                    chunks.append({
                        "section_number": current_number,
                        "section_title": current_title,
                        "page_start": min(current_pages),
                        "page_end": max(current_pages),
                        "text": "\n".join(current_lines)
                    })

                current_number = int(match.group(1))
                current_title = match.group(2)

                current_lines = []
                current_pages = []

            current_lines.append(line)
            current_pages.append(page_number)

    if current_lines:
        chunks.append({
            "section_number": current_number,
            "section_title": current_title,
            "page_start": min(current_pages),
            "page_end": max(current_pages),
            "text": "\n".join(current_lines)
        })

    final_chunks = []

    for chunk in chunks:

        if chunk["section_number"] == 10:
            continue

        chunk["carrier"] = carrier
        chunk["agreement_no"] = agreement_no
        chunk["effective_date"] = effective_date
        chunk["file"] = filename

        chunk["id"] = (
            f"{carrier.lower()}-s{chunk['section_number']:02d}"
        )

        chunk["point_id"] = str(
            uuid.uuid5(uuid.NAMESPACE_DNS, chunk["id"])
        )

        chunk["text"] = (
            f"{carrier} Wireless - Section "
            f"{chunk['section_number']}. "
            f"{chunk['section_title']}\n"
            + chunk["text"]
        )

        final_chunks.append(chunk)

    return final_chunks


if __name__ == "__main__":

    all_chunks = []

    for pdf_file in Path("data").glob("*.pdf"):

        chunks = chunk_contract(pdf_file)

        all_chunks.extend(chunks)

        print(f"{pdf_file.name}: {len(chunks)} chunks")

    print("\nTotal chunks:", len(all_chunks))