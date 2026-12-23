import re
from tools import (
    get_invoice,
    search_contract,
    calculate_expected_amount,
    compare_invoice
)
from tools.search_contracts import client

total_leakage = 0
passed = 0

test_cases = {
    "INV001": 50,
    "INV002": 0,
    "INV003": 150,
    "INV004": 0
}

try:

    for invoice_id, expected_leakage in test_cases.items():

        invoice = get_invoice(invoice_id)

        contracts = search_contract(
            "Wireless service cost per line per month",
            invoice["carrier"]
        )

        pricing_section = next(
            (item for item in contracts if item["section"] == 2),
            None
        )

        if pricing_section is None:
            raise ValueError("Pricing section not found")

        match = re.search(
            r"\$(\d+(?:\.\d+)?)\s+per line per month",
            pricing_section["text"]
        )

        if match is None:
            raise ValueError("Contract rate not found")

        contract_rate = float(match.group(1))

        expected = calculate_expected_amount(
            invoice["number_of_lines"],
            contract_rate
        )

        result = compare_invoice(
            expected["expected_amount"],
            invoice["total_amount"]
        )

        total_leakage += result["financial_leakage"]

        print("\nInvoice:", invoice_id)
        print("Carrier:", invoice["carrier"])
        print("Expected amount:", result["expected_amount"])
        print("Actual amount:", result["actual_amount"])
        print("Leakage:", result["financial_leakage"])
        print("Status:", result["status"])

        if result["financial_leakage"] == expected_leakage:
            print("TEST PASSED")
            passed += 1
        else:
            print("TEST FAILED")

    print("\nTotal financial leakage:", total_leakage)
    print(f"Final result: {passed}/{len(test_cases)} passed")

finally:
    client.close()