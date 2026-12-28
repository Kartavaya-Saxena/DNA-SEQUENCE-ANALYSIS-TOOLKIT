# DNA Sequence Analysis Toolkit

A beginner-to-intermediate bioinformatics project developed using Python to analyse nucleotide sequences in FASTA format.

## About the Project

The DNA Sequence Analysis Toolkit processes biological nucleotide sequences and generates basic sequence statistics, nucleotide composition graphs, and downloadable analysis files.

The project uses EGFR and TP53 human RefSeq transcript sequences as example datasets.

## Features

- Reads nucleotide sequences from FASTA files using Biopython.
- Automatically detects `.fasta`, `.fa`, and `.fna` files.
- Validates nucleotide characters, including supported IUPAC ambiguity symbols.
- Calculates sequence length.
- Counts A, T, G, C and U nucleotides.
- Calculates GC percentage using canonical nucleotide counts.
- Generates nucleotide composition graphs using Matplotlib.
- Exports analysis results into a CSV file.
- Generates a text-based analysis report.

## Technologies Used

- Python
- Biopython
- Matplotlib
- CSV
- pathlib

## Project Structure

```text
DNA-Sequence-Analysis-Toolkit/
│
├── dna_analyzer.py
├── real_sequences/
│   ├── EGFR.fasta
│   └── TP53.fasta
├── results/
│   ├── sequence_results.csv
│   ├── analysis_report.txt
│   ├── EGFR_graph.png
│   └── TP53_graph.png
├── README.md
└── requirements.txt
```

## Installation

Install the required Python libraries:

```bash
python3 -m pip install biopython matplotlib
```

## How to Run

1. Clone or download this repository.
2. Place your FASTA files inside the `real_sequences` folder.
3. Open the project folder in VS Code.
4. Run:

```bash
python3 dna_analyzer.py
```

5. Find the generated CSV file, text report and graphs inside the `results` folder.

## Example Datasets

- EGFR — Epidermal Growth Factor Receptor
- TP53 — Tumour Protein p53

Data source: NCBI RefSeq Nucleotide database.

Add the exact accession numbers and versions from the FASTA headers used in your analysis.

## Scientific Notes

- The example records are RefSeq mRNA transcripts, not genomic DNA sequences.
- GC percentage is calculated using canonical nucleotide counts (G + C divided by A + T + G + C + U).
- Ambiguous nucleotide symbols are accepted during validation but excluded from the GC percentage denominator.
- The toolkit performs basic sequence statistics. It does not identify mutations, predict protein function, or perform clinical analysis.

## Learning Outcomes

Through this project, I practised Python programming, FASTA file processing, nucleotide composition analysis, basic data validation, CSV handling and biological data visualisation.

## Future Improvements

- Add sequence comparison.
- Generate GC-content comparison graphs.
- Add a user-friendly interface.
- Support additional sequence analysis features.
