from tools.search_contracts import search, client


test_cases = [
    ("early termination fee per line", "Nimbus", 6, 1 + 1, 2),
    ("network availability target and service credits", "Vertex", 4, 1, 1),
    ("which state's law governs the agreement", None, 9, None, None),
    ("late payment interest", "Quillon", 5, 1, 2)
]

passed = 0

for query, carrier, section, page_start, page_end in test_cases:

    results = search(query, carrier)

    print("\nQuery:", query)
    print("Carrier Filter:", carrier)

    if not results:
        print("Result: FAILED - No results found")
        continue

    data = results[0].payload

    print("Retrieved Carrier:", data["carrier"])
    print("Retrieved Section:", data["section_number"])
    print("Section Title:", data["section_title"])
    print("Pages:", data["page_start"], "-", data["page_end"])

    correct_section = data["section_number"] == section

    correct_carrier = (
        carrier is None or data["carrier"] == carrier
    )

    correct_pages = (
        page_start is None or
        (
            data["page_start"] == page_start
            and data["page_end"] == page_end
        )
    )

    if correct_section and correct_carrier and correct_pages:
        print("Result: PASSED")
        passed += 1
    else:
        print("Result: FAILED")


print("\nFinal Result:", passed, "/", len(test_cases), "passed")

client.close()