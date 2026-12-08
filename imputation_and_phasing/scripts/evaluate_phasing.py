def read_genotypes(filename):

    data = {}

    with open(filename) as f:
        for line in f:
            fields = line.strip().split("\t")
            key = tuple(fields[:4])

            if key in data:
                raise ValueError(f"Duplicate marker: {key}")

            data[key] = fields[4:]

    return data


truth = read_genotypes("original_phase.tsv")
predicted = read_genotypes("reconstructed_phase.tsv")

with open("phase_samples.txt") as f:
    samples = f.read().splitlines()

if truth.keys() != predicted.keys():
    raise ValueError("Variant sets do not match")

keys = sorted(
    truth,
    key=lambda k: (k[0], int(k[1]))
)

total_switches = 0
total_transitions = 0
total_heterozygous = 0
total_discordant = 0

print(
    "Sample\tHeterozygous_sites\tTransitions"
    "\tSwitch_errors\tSER_percent"
)

for i, sample in enumerate(samples):

    previous_orientation = None
    previous_chromosome = None

    switches = 0
    transitions = 0
    heterozygous = 0

    for key in keys:

        if key[0] != previous_chromosome:
            previous_orientation = None
            previous_chromosome = key[0]

        actual = truth[key][i]
        inferred = predicted[key][i]

        if "." in actual or "." in inferred:
            previous_orientation = None
            continue

        if sorted(actual.split("|")) != sorted(
            inferred.split("|")
        ):
            total_discordant += 1
            previous_orientation = None
            continue

        # Only heterozygous sites contain phase information
        if actual not in ("0|1", "1|0"):
            continue

        heterozygous += 1

        # 0 = same orientation
        # 1 = reversed orientation
        orientation = int(actual != inferred)

        if previous_orientation is not None:

            transitions += 1

            if orientation != previous_orientation:
                switches += 1

        previous_orientation = orientation

    ser = (
        100 * switches / transitions
        if transitions else float("nan")
    )

    total_switches += switches
    total_transitions += transitions
    total_heterozygous += heterozygous

    print(
        f"{sample}\t{heterozygous}\t{transitions}"
        f"\t{switches}\t{ser:.4f}"
    )


with open("phasing_summary.txt", "w") as f:

    f.write(f"Individuals: {len(samples)}\n")

    f.write(
        f"Heterozygous sites: {total_heterozygous}\n"
    )

    f.write(
        f"Evaluated transitions: {total_transitions}\n"
    )

    f.write(
        f"Switch errors: {total_switches}\n"
    )

    f.write(
        f"Discordant genotypes: {total_discordant}\n"
    )

    if total_transitions:
        f.write(
            f"Overall switch error rate: "
            f"{100 * total_switches / total_transitions:.4f}%\n"
        )
