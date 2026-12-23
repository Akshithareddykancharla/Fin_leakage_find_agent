tools = [
    {
        "type": "function",
        "name": "get_invoice",
        "description": "Retrieve invoice details by invoice ID.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "invoice_id": {"type": "string"}
            },
            "required": ["invoice_id"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "search_contract",
        "description": "Search carrier contracts in Qdrant.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "carrier": {"type": "string"}
            },
            "required": ["query", "carrier"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "calculate_expected_amount",
        "description": "Calculate the expected contractual charge.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "number_of_lines": {"type": "integer"},
                "contract_rate": {"type": "number"}
            },
            "required": ["number_of_lines", "contract_rate"],
            "additionalProperties": False
        }
    },
    {
        "type": "function",
        "name": "compare_invoice",
        "description": "Compare expected and actual invoice amounts.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "expected_amount": {"type": "number"},
                "actual_amount": {"type": "number"}
            },
            "required": ["expected_amount", "actual_amount"],
            "additionalProperties": False
        }
    }
]

if __name__ == "__main__":
    for tool in tools:
        print("Registered tool:", tool["name"])

    print("Total tools:", len(tools))