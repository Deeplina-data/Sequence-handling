
from Bio import SeqIO
from collections import Counter
import csv
import argparse


def analyze_fasta(input_file, output_file):

    results = []

    for record in SeqIO.parse(input_file, "fasta"):

        sequence = str(record.seq).upper()
        counts = Counter(sequence)

        A = counts["A"]
        T = counts["T"]
        G = counts["G"]
        C = counts["C"]

        length = len(sequence)
        valid_bases = A + T + G + C

        gc_content = (
            ((G + C) / valid_bases) * 100
            if valid_bases > 0 else 0
        )

        results.append({
            "Sequence_ID": record.id,
            "Length": length,
            "A": A,
            "T": T,
            "G": G,
            "C": C,
            "Other": length - valid_bases,
            "GC_Content(%)": round(gc_content, 2)
        })

    if not results:
        raise ValueError("No sequences found in FASTA file.")

    fieldnames = [
        "Sequence_ID", "Length",
        "A", "T", "G", "C",
        "Other", "GC_Content(%)"
    ]

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("Analysis completed successfully!")
    print("Total sequences:", len(results))
    print("Report saved:", output_file)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Analyze DNA sequences from FASTA files."
    )

    parser.add_argument("input", help="Input FASTA file")
    parser.add_argument("output", help="Output CSV file")

    args = parser.parse_args()

    analyze_fasta(args.input, args.output)
