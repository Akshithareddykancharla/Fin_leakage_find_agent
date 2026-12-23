import json
from pathlib import Path

invoices = [
    {
        "invoice_id": "INV001",
        "carrier": "Nimbus",
        "invoice_date": "2027-02-01",
        "number_of_lines": 10,
        "billed_rate": 45,
        "total_amount": 450
    },
    {
        "invoice_id": "INV002",
        "carrier": "Harborline",
        "invoice_date": "2027-02-01",
        "number_of_lines": 20,
        "billed_rate": 40,
        "total_amount": 800
    },
    {
        "invoice_id": "INV003",
        "carrier": "Quillon",
        "invoice_date": "2027-02-01",
        "number_of_lines": 15,
        "billed_rate": 50,
        "total_amount": 750
    },
    {
        "invoice_id": "INV004",
        "carrier": "Vertex",
        "invoice_date": "2027-02-01",
        "number_of_lines": 25,
        "billed_rate": 40,
        "total_amount": 1000
    }
]

with open(Path("data") / "invoices.json", "w") as file:
    json.dump(invoices, file, indent=4)

print(f"Successfully generated {len(invoices)} invoices")