# Sequence-handling
DNA sequence analysis using python and bio python
# DNA Sequence Analyzer

A Python-based bioinformatics project that reads DNA sequences from FASTA files and calculates basic sequence properties using Biopython.

## Project Overview

This project automates the analysis of DNA sequences from a FASTA file. It extracts individual sequences and calculates their length, nucleotide composition, and GC content.

## Features

- Reads DNA sequences from FASTA files.
- Parses sequences automatically using Biopython.
- Calculates sequence length.
- Counts A, T, G, and C nucleotides.
- Calculates GC content (%).
- Identifies ambiguous or non-ATGC characters.
- Exports results into a CSV report.
- Supports different FASTA input files.

## Technologies Used

- Python
- Biopython
- CSV
- Google Colab

## Dataset

- Source: NCBI Nucleotide Database
- Organism: *Escherichia coli*
- Sequence type: 16S ribosomal RNA
- Format: FASTA
- Number of sequences: 5

## Project Structure

```text
sequence-handling/
│
├── sequence_analyzer.py
├── ecoli_sequences.fasta
├── final_report.csv
└── README.md
```

## Installation

Install Biopython:

```bash
pip install biopython
```

## How to Run

Run the analyzer using:

```bash
python sequence_analyzer.py ecoli_sequences.fasta final_report.csv
```

You can replace the input FASTA filename with another compatible FASTA file.

## Output

The program generates a CSV report containing:

| Parameter | Description |
|---|---|
| Sequence_ID | Sequence identifier |
| Length | Total sequence length |
| A, T, G, C | Nucleotide counts |
| Other | Non-ATGC character count |
| GC_Content (%) | GC percentage among valid A, T, G and C bases |

## GC Content Formula

GC content is calculated using:

```text
GC Content = (G + C) / (A + T + G + C) × 100
```

Ambiguous bases are excluded from the GC content denominator.

## Testing

The analyzer was tested using:
- A public *E. coli* FASTA dataset.
- A separate test FASTA file containing three DNA sequences.

Both tests completed successfully.

## Author

Bioinformatics Intern – UpStartInterns

## License

This project is intended for educational and academic purposes.
