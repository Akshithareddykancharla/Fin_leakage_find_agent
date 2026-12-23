
# Fin_leakage_find_agent

## Project Overview

A contract intelligence and vector retrieval system designed to support a financial leakage detection agent. The system extracts, processes, embeds and retrieves relevant sections from carrier contracts using a local Qdrant vector database.

## Technologies Used

- Python
- ReportLab
- PyPDF
- Qdrant
- FastEmbed
- BAAI/bge-small-en-v1.5
- Regular Expressions
- UUID

## Architecture

Contract PDFs
    → Text Extraction
    → Boilerplate Removal
    → Section-based Chunking
    → Metadata Enrichment
    → Embedding Generation
    → Qdrant Vector Storage
    → Semantic Search and Carrier Filtering

## Dataset

Four self-generated fictional, two-page carrier agreements:

- Harborline
- Nimbus
- Quillon
- Vertex

These are synthetic training contracts, not the original assignment files.

## Features

- Section-based chunking instead of fixed-length chunking.
- Cross-page section handling.
- Page boilerplate removal.
- Agreement and section-level metadata.
- Deterministic UUID generation.
- Local vector storage without an API key.
- Semantic search with optional carrier filtering.
- Repeatable ingestion without duplicate records.

## Project Structure

    Fin_leakage_find_agent/
    ├── data/
    ├── generate_contracts.py
    ├── read_contracts.py
    ├── clean_contracts.py
    ├── chunk_contracts.py
    ├── test_embeddings.py
    ├── ingest_contracts.py
    ├── search_contracts.py
    ├── validate_search.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Installation

    python -m venv .venv

Activate the virtual environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

## Execution

Generate the fictional contracts:

    python generate_contracts.py

Generate and store embeddings:

    python ingest_contracts.py

Search the vector database:

    python search_contracts.py

Run automated retrieval validation:

    python validate_search.py

## Test Results

| Validation | Result |
|---|---|
| Number of contracts | 4 |
| Total chunks | 40 |
| Embedding dimensions | 384 |
| Early termination retrieval | Passed |
| Service level retrieval | Passed |
| Governing law retrieval | Passed |
| Late payment interest retrieval | Passed |
| Retrieval validation | 4/4 passed |
| Repeated ingestion | 40 to 40 records |
| Duplicate records added | 0 |

## Future Enhancements

- Invoice and billing data integration.
- Financial leakage identification.
- LLM-based reasoning and answer generation.
- Agentic workflow orchestration.
- Automated contract compliance reports.


---

## Week 2 - Tool Development

### Objective

Develop reusable Python tools for identifying financial
leakage by comparing carrier invoices against contractual
service rates stored in Qdrant.

### Implemented Tools

| Tool | Description |
|---|---|
| get_invoice | Retrieves invoice details by invoice ID |
| search_contract | Searches contracts with carrier filtering |
| calculate_expected_amount | Calculates expected charges using contract rates |
| compare_invoice | Identifies overcharges and billing discrepancies |

### New Files

- generate_invoices.py - Generates synthetic test invoices
- tools.py - Contains reusable Python functions
- tool_definitions.py - Defines function-calling JSON schemas
- test_tools.py - Validates the financial leakage tools
- data/invoices.json - Contains four sample invoices

### Execution

```bash
python generate_invoices.py
python ingest_contracts.py
python test_tools.py
python tool_definitions.py
```

### Test Results

| Invoice | Carrier | Expected | Actual | Leakage |
|---|---|---:|---:|---:|
| INV001 | Nimbus | $400 | $450 | $50 |
| INV002 | Harborline | $800 | $800 | $0 |
| INV003 | Quillon | $600 | $750 | $150 |
| INV004 | Vertex | $1000 | $1000 | $0 |
| Total | | $2800 | $3000 | $200 |

- Total tools implemented: 4
- Tests passed: 4/4
- Total financial leakage detected: $200

### Scope

This implementation uses synthetic contracts and invoices
for educational purposes. The current phase focuses on
tool development and standalone testing.

LLM integration and agent orchestration are intentionally
excluded from this phase.
## Current Organized Project Commands

```powershell
python ingestion\generate_contracts.py
python ingestion\ingest_contracts.py
python tools\generate_invoices.py
python -m tests.validate_search
python -m tests.test_tools
python -m tests.test_embeddings
python tools\tool_definitions.py
---

## Updated Project Organization

The project is organized as follows:

```text
data/
ingestion/
tools/
tests/
qdrant_data/
README.md
requirements.txt