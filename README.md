# Bio Next Genomics — Demo Project

This repository contains a small **Full-Stack bioinformatics demo project**, designed to illustrate a typical modern web application structure with both a **FastAPI backend** and a **vanilla HTML/CSS/JavaScript frontend**.

---

## Overview

**Bio Next Genomics** simulates a simple bioinformatics service that allows users to:

- **Search for genes** from a mock dataset (e.g., BRCA1, TP53, EGFR)
- **Analyze DNA sequences**, including:
  - GC content percentage
  - Reverse complement
  - Naive longest ORF (Open Reading Frame) detection
- **Manage analysis jobs**, stored in memory

The project is fully documented and easy to extend.

---

## Project Structure

```
bio-next-genomics-demo/
├─ backend/
│  ├─ app.py                # FastAPI backend with detailed docstrings
│  ├─ requirements.txt
│  ├─ data/
│  │  └─ mock_genes.json    # Sample gene metadata
│  └─ tests/
│     └─ test_app.py        # Example unit tests (pytest)
└─ frontend/
   ├─ index.html
   ├─ style.css
   └─ script.js
```

---

## Backend Setup (FastAPI)

### Requirements
- Python 3.9+
- No database or external dependencies are required.

### Installation

```bash
cd backend
python -m venv .venv
# Activate virtual environment:
#   Windows: .venv\Scripts\activate
#   macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
```

### Run the API

```bash
uvicorn app:app --reload --port 8000
```

The API will be available at:  
➡️ http://localhost:8000  
Interactive API documentation:  
➡️ http://localhost:8000/docs

---

## Frontend Setup (Static HTML/JS)

The frontend is a lightweight static web page that communicates with the API.

### Run locally

```bash
cd frontend
python -m http.server 5173
```

Open your browser at:  
➡️ http://localhost:5173

> The frontend expects the API to run on `http://localhost:8000`.  
> To change it, open the browser console and set:
> ```js
> localStorage.setItem("api_base", "http://localhost:8000");
> ```

---

## Unit Tests

Run backend tests using **pytest**:

```bash
cd backend
pytest
```

---

## Example API Endpoints

| Endpoint | Method | Description |
|-----------|--------|-------------|
| `/api/genes?q=brca` | GET | Search genes by symbol or description |
| `/api/analyze` | POST | Analyze a DNA sequence (GC%, ORF, reverse complement) |
| `/api/jobs` | GET | List existing analysis jobs |
| `/api/jobs` | POST | Create a new analysis job |

---

## Ideas for Extension

- Add database support (SQLite or PostgreSQL)
- Implement background job processing
- Support FASTA file uploads
- Visualize ORFs or GC content graphs in the frontend
- Containerize with Docker and use GitHub Actions for CI

---

## License

MIT License © 2025 Bio Next Genomics

---

**Author:** Bio Next Genomics Team  
**Technologies:** FastAPI, HTML, CSS, JavaScript  
**Purpose:** Demonstrate clean and documented full-stack code for bioinformatics use cases.
