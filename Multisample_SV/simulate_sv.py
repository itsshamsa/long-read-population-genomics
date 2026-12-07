import random

random.seed(42)

# Generate a 100 kb reference
reference = "".join(
    random.choices("ACGT", k=100000)
)

with open("reference.fasta", "w") as f:
    f.write(">chr1\n" + reference + "\n")

# Generate structural variants
deletion = reference[:30000] + reference[30200:]

inserted_seq = "".join(
    random.choices("ACGT", k=300)
)

insertion = (
    reference[:70000]
    + inserted_seq
    + reference[70000:]
)

# Define diploid individuals
samples = {
    "Sample_A": [reference, deletion],
    "Sample_B": [deletion, deletion],
    "Sample_C": [reference, insertion]
}

# Simulate long reads from both haplotypes
read_length = 10000
reads_per_haplotype = 200

for sample, haplotypes in samples.items():

    with open(sample + ".fastq", "w") as f:

        for h, sequence in enumerate(haplotypes, 1):

            for i in range(reads_per_haplotype):

                start = random.randint(
                    0, len(sequence) - read_length
                )

                read = sequence[start:start + read_length]

                f.write(
                    f"@{sample}_hap{h}_read{i}\n"
                    f"{read}\n"
                    f"+\n"
                    f"{'I' * len(read)}\n"
                )

    print(sample, ":", 400, "reads generated")

print("Simulation completed")
