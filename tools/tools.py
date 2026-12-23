import json
from pathlib import Path


def get_invoice(invoice_id: str):
    """Retrieve invoice details using an invoice ID."""

    with open(Path("data") / "invoices.json", "r") as file:
        invoices = json.load(file)

    for invoice in invoices:

        if invoice["invoice_id"] == invoice_id:
            return invoice

    return {"error": "Invoice not found"}
def search_contract(query: str, carrier: str):
    """Search contract sections for a specified carrier."""

    from .search_contracts import search

    results = search(query, carrier)

    return [
        {
            "carrier": result.payload["carrier"],
            "section": result.payload["section_number"],
            "title": result.payload["section_title"],
            "text": result.payload["text"],
            "score": float(result.score)
        }
        for result in results
    ]

def calculate_expected_amount(
    number_of_lines: int,
    contract_rate: float
):
    """Calculate the expected monthly service charge."""

    if number_of_lines < 0 or contract_rate < 0:
        return {"error": "Invalid quantity or rate"}

    expected_amount = number_of_lines * contract_rate

    return {
        "number_of_lines": number_of_lines,
        "contract_rate": contract_rate,
        "expected_amount": round(expected_amount, 2)
    }
def compare_invoice(expected_amount: float, actual_amount: float):
    """Compare expected and actual invoice amounts."""

    difference = round(actual_amount - expected_amount, 2)

    if difference > 0:
        status = "Overcharged"
    elif difference < 0:
        status = "Undercharged"
    else:
        status = "Matched"

    return {
        "expected_amount": expected_amount,
        "actual_amount": actual_amount,
        "difference": difference,
        "financial_leakage": max(difference, 0),
        "status": status
    }

if __name__ == "__main__":

    result = compare_invoice(400, 450)

    print(json.dumps(result, indent=4))