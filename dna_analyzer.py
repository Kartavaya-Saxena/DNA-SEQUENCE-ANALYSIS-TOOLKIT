
# ==========================================
# DNA SEQUENCE ANALYSIS TOOLKIT
# Python + Biopython + Matplotlib
# ==========================================

from Bio import SeqIO
import matplotlib.pyplot as plt
import csv
from pathlib import Path


# STEP 1: PROJECT FOLDERS

folder = Path("real_sequences")
output_folder = Path("results")

output_folder.mkdir(exist_ok=True)


# STEP 2: ANALYSE SEQUENCE

def analyze_sequence(record):

    sequence = str(record.seq).upper()

    print("\n-----------------------------")
    print("Gene:", record.id)
    print("-----------------------------")

    # Sequence length
    length = len(sequence)

    print("Sequence Length:", length)

    # Nucleotide count
    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")
    U = sequence.count("U")

    print("A:", A)
    print("T:", T)
    print("G:", G)
    print("C:", C)
    print("U:", U)

    # GC percentage
    total = A + T + G + C + U

    if total > 0:
        gc = ((G + C) / total) * 100
    else:
        gc = 0

    gc = round(gc, 2)

    print("GC Percentage:", gc, "%")

    # Store results
    result = {
        "Gene": record.id,
        "Description": record.description,
        "Length": length,
        "A": A,
        "T": T,
        "G": G,
        "C": C,
        "U": U,
        "GC Percentage": gc
    }

    # Create and save graph
    nucleotides = ["A", "T", "G", "C", "U"]
    counts = [A, T, G, C, U]

    plt.figure(figsize=(7, 4))

    plt.bar(nucleotides, counts)

    plt.title("Nucleotide Composition - " + record.id)
    plt.xlabel("Nucleotides")
    plt.ylabel("Count")

    plt.tight_layout()

    graph_name = record.id.replace("/", "_") + "_graph.png"

    plt.savefig(output_folder / graph_name)

    plt.close()

    print("Graph saved:", graph_name)

    return result


# STEP 3: SAVE CSV RESULTS

def save_results(results):

    with open(output_folder / "sequence_results.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Gene",
                "Description",
                "Length",
                "A",
                "T",
                "G",
                "C",
                "U",
                "GC Percentage"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nCSV file saved successfully!")


# STEP 4: GENERATE TEXT REPORT

def generate_report(results):

    with open(output_folder / "analysis_report.txt", "w") as file:

        file.write("DNA SEQUENCE ANALYSIS REPORT\n")
        file.write("=" * 40 + "\n\n")

        for result in results:

            file.write("Gene: " + result["Gene"] + "\n")

            file.write(
                "Description: " + result["Description"] + "\n"
            )

            file.write(
                "Sequence Length: " + str(result["Length"]) + "\n"
            )

            file.write(
                "A: " + str(result["A"]) + "\n"
            )

            file.write(
                "T: " + str(result["T"]) + "\n"
            )

            file.write(
                "G: " + str(result["G"]) + "\n"
            )

            file.write(
                "C: " + str(result["C"]) + "\n"
            )

            file.write(
                "U: " + str(result["U"]) + "\n"
            )

            file.write(
                "GC Percentage: "
                + str(result["GC Percentage"]) + "%\n"
            )

            file.write("-" * 40 + "\n\n")

    print("Text report saved successfully!")


# STEP 5: MAIN PROGRAM

files = list(folder.glob("*.fasta"))

all_results = []

if not files:

    print("No FASTA files found!")

else:

    for file in files:

        print("\nProcessing:", file.name)

        for record in SeqIO.parse(file, "fasta"):

            result = analyze_sequence(record)

            all_results.append(result)

    save_results(all_results)

    generate_report(all_results)


print("\n================================")
print("ANALYSIS COMPLETED SUCCESSFULLY!")
print("================================")
