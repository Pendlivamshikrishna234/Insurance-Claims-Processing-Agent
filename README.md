# Autonomous Insurance Claims Processing Agent

## Overview

This project is a lightweight system that processes FNOL (First Notice of Loss) documents.

It extracts structured information from PDF and TXT files, validates required fields, and routes claims based on predefined business rules.

---

## Features

* Extracts key fields from FNOL documents
* Identifies missing mandatory fields
* Applies rule-based claim routing
* Provides reasoning for decisions
* Includes a simple UI using Streamlit
* Exposes a FastAPI backend for API access

---

## Architecture

```
Input Document (PDF/TXT)
        ↓
Text Extraction (pdfplumber)
        ↓
Field Extraction (Regex + Parsing)
        ↓
Validation Layer (Missing Fields)
        ↓
Routing Engine (Business Rules)
        ↓
JSON Output / UI Display
```

---

## Project Structure

```
insurance-claims-agent/
│
├── app/
│   ├── main.py
│   ├── extractor.py
│   ├── validator.py
│   ├── router.py
│
├── samples/
│   └── sample1.txt
│
├── ui.py
├── requirements.txt
├── README.md
└── Dockerfile
```

---

## Installation and Setup

### 1. Clone Repository

```
git clone <your-repo-link>
cd insurance-claims-agent
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

---

## Running the Application

### Run Backend API

```
python -m uvicorn app.main:app --reload
```

Access API documentation:
http://127.0.0.1:8000/docs

---

### Run UI

```
python -m streamlit run ui.py
```

Open in browser:
http://localhost:8501

---

## Usage

1. Upload FNOL document (PDF or TXT)
2. Click "Process Claim"
3. View:

   * Extracted fields
   * Missing fields
   * Recommended route
   * Reasoning

---

## Routing Rules

* If estimated damage < 25,000 → Fast Track
* If mandatory fields are missing → Manual Review
* If description contains "fraud", "staged", or "inconsistent" → Investigation
* If claim type is injury → Specialist Queue

---

## Sample Test Cases

* Complete claim → Fast Track
* Missing fields → Manual Review
* Injury case → Specialist Queue
* Fraud-related keywords → Investigation

---

## Approach

* Implemented a hybrid extraction strategy:

  * Key-value parsing for structured text inputs
  * Regex-based extraction for semi-structured PDF forms (ACORD)
* Built a validation layer to detect missing required fields
* Designed a rule-based routing engine aligned with business rules
* Developed a Streamlit UI for end-to-end demonstration

---

## Future Improvements

* Improve extraction accuracy using ML/LLM models
* Add database integration for storing claims
* Implement authentication and role-based access
* Deploy using Docker and cloud services

---

## Tech Stack

* Python
* FastAPI
* Streamlit
* pdfplumber
* Regex-based parsing

---

## Notes

This project is a prototype designed to demonstrate document processing, validation, and decision-making workflows in an insurance claims context.

---

## Author

Vamshi
