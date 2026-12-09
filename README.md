# DNA Sequence Toolkit 🧬

A Python-based bioinformatics toolkit for analysing and manipulating DNA sequences. This project is being developed as a portfolio project to explore computational biology, Python programming, and software development.

## Features

- **Sequence validation:** Checks whether a DNA sequence contains valid nucleotide bases (A, T, G, C).
- **Sequence normalisation:** Removes whitespace and converts sequences to uppercase.
- **Sequence length:** Calculates the length of a DNA sequence.
- **Complement:** Generates the complementary DNA strand.
- **Reverse complement:** Generates the reverse complement of a DNA sequence.
- **GC count:** Counts the guanine (G) and cytosine (C) bases.
- **GC content:** Calculates the percentage of G and C bases in a sequence.
- **Transcription:** Converts a coding DNA strand into an RNA sequence by replacing thymine (T) with uracil (U).

## Technologies

- Python 3.11
- pytest

## Project Structure

```text
dna-sequence-toolkit/
├── data/
├── output/
├── src/
│   └── dna_toolkit/
│       ├── __init__.py
│       └── sequence.py
├── tests/
│   └── test_sequence.py
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/lerato-s/dna-sequence-toolkit.git
cd dna-sequence-toolkit
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project and its dependencies:

```bash
python -m pip install -e .
python -m pip install pytest
```

## Running Tests

Run the test suite using:

```bash
python -m pytest -v
```

## Future Development

Planned improvements include:

- Template-strand transcription.
- Additional DNA sequence analysis functionality.
- A REST API using FastAPI.
- An interactive frontend for DNA sequence analysis.
- Visualisations of sequence composition and GC content.

## Project Status

**Work in Progress** 🚧

This project is actively being developed. Features and functionality will be added incrementally.
