
"""
FastAPI backend for "Bio Next Genomics" demo project.

This API simulates a tiny bioinformatics service for teaching purposes.
It exposes endpoints to:
- Search mock gene metadata
- Analyze a DNA sequence (GC content, reverse-complement, simple ORF scan)
- Manage simple "analysis jobs" kept in memory

The code includes extensive inline documentation to make it easy for students
to modify and extend during your workshop.
"""
from __future__ import annotations

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
import json
import pathlib

app = FastAPI(
    title="Bio Next Genomics API",
    version="1.0.0",
    description="A teaching API for a bioinformatics mini-app."
)

# --- CORS (Cross-Origin Resource Sharing) ---
# Enables the frontend (served from http://localhost:5173 by default in this demo)
# to call the backend running on http://localhost:8000.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this!
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_PATH = pathlib.Path(__file__).parent / "data" / "mock_genes.json"

# In-memory "database" of submitted jobs (resets on server restart).
JOBS: Dict[str, Dict] = {}

class Gene(BaseModel):
    symbol: str
    species: str
    length_bp: int
    description: str

class SequenceAnalysisRequest(BaseModel):
    sequence: str = Field(..., description="DNA sequence containing only A/C/G/T (case-insensitive)")

class SequenceAnalysisResponse(BaseModel):
    length: int
    gc_content: float
    reverse_complement: str
    longest_orf_len: int
    warning: Optional[str] = None

class CreateJobRequest(BaseModel):
    name: str = Field(..., description="Friendly job name, e.g. 'EGFR exon GC analysis'")
    sequence: str = Field(..., description="DNA sequence to analyze")

class Job(BaseModel):
    job_id: str
    name: str
    sequence_len: int
    status: str
    result: Optional[SequenceAnalysisResponse] = None


def load_genes() -> List[Gene]:
    """Load the small mock dataset from disk."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Gene(**g) for g in data]


def validate_dna(seq: str) -> Optional[str]:
    """Return an error message if invalid, otherwise None."""
    seq = seq.strip().upper()
    if not seq:
        return "Sequence is empty."
    for ch in seq:
        if ch not in "ACGT":
            return f"Invalid character '{ch}' found. Only A/C/G/T are allowed."
    return None


def reverse_complement(seq: str) -> str:
    """Compute the reverse-complement of a DNA sequence."""
    trans_table = str.maketrans("ATCGatcg", "TAGCtagc")
    return seq.translate(trans_table)[::-1]
    
    


def gc_content(seq: str) -> float:
    """Compute GC content as a percentage [0..100]."""
    seq = seq.upper()
    if not seq:
        return 0.0
    gc = sum(1 for b in seq if b in "GC")
    return round(100.0 * gc / len(seq), 2)


def longest_orf(seq: str) -> int:
    """
    A very naive ORF (Open Reading Frame) finder:
    - scans three frames on the + strand only
    - start codon: 'ATG'
    - stop codons: 'TAA', 'TAG', 'TGA'
    - returns length of the longest ORF in nucleotides
    This is intentionally simple so students can extend it (e.g., - strand, coordinates).
    """
    seq = seq.upper()
    stops = {"TAA", "TAG", "TGA"}
    best = 0
    for frame in range(3):
        i = frame
        while i + 3 <= len(seq):
            codon = seq[i:i+3]
            if codon == "ATG":  # start
                j = i + 3
                while j + 3 <= len(seq):
                    stop = seq[j:j+3]
                    if stop in stops:
                        best = max(best, j + 3 - i)
                        break
                    j += 3
                i = j  # continue after this ORF scan
            else:
                i += 3
    return best


@app.get("/api/genes", response_model=List[Gene])
def search_genes(q: str = Query("", description="Case-insensitive substring against symbol/description")):
    """
    Search the mock gene catalog by symbol or description.
    Examples:
      - /api/genes?q=brca
      - /api/genes?q=tumor
    """
    genes = load_genes()
    if not q:
        return genes
    q_lower = q.lower()
    return [
        g for g in genes
        if q_lower in g.symbol.lower() or q_lower in g.description.lower()
    ]


@app.post("/api/analyze", response_model=SequenceAnalysisResponse)
def analyze_sequence(req: SequenceAnalysisRequest):
    """
    Analyze a DNA sequence:
    - Validates characters (A/C/G/T)
    - Returns GC%, reverse-complement, and a naive longest ORF length
    """
    seq = req.sequence.strip().upper()
    err = validate_dna(seq)
    if err:
        raise HTTPException(status_code=400, detail=err)
    rc = reverse_complement(seq)
    gc = gc_content(seq)
    orf = longest_orf(seq)
    warn = None
    if len(seq) < 30:
        warn = "Sequence is very short; analysis may be trivial."
    return SequenceAnalysisResponse(
        length=len(seq),
        gc_content=gc,
        reverse_complement=rc,
        longest_orf_len=orf,
        warning=warn
    )


@app.get("/api/jobs", response_model=List[Job])
def list_jobs():
    """List all in-memory jobs."""
    return [Job(**v) for v in JOBS.values()]


@app.post("/api/jobs", response_model=Job)
def create_job(req: CreateJobRequest):
    """Create a new analysis job and immediately compute results."""
    err = validate_dna(req.sequence)
    if err:
        raise HTTPException(status_code=400, detail=err)
    job_id = f"job_{len(JOBS)+1}"
    result = analyze_sequence(SequenceAnalysisRequest(sequence=req.sequence))
    job = Job(
        job_id=job_id,
        name=req.name,
        sequence_len=result.length,
        status="completed",
        result=result
    )
    JOBS[job_id] = job.model_dump()
    return job

