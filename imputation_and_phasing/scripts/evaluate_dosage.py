import numpy as np


def read_table(filename):

    data = {}

    with open(filename) as f:
        for line in f:
            fields = line.strip().split("\t")
            data[tuple(fields[:4])] = fields[4:]

    return data


truth = read_table("truth_genotypes.tsv")
dosages = read_table("imputed_dosages.tsv")
quality = read_table("imputation_quality.tsv")
frequencies = read_table("reference_frequencies.tsv")

results = []
skipped = 0

if truth.keys() != dosages.keys():
    raise ValueError("Variant sets do not match")

print(
    "CHROM\tPOS\tREF\tALT\tMAF"
    "\tDR2\tEmpirical_R2"
)

for key in truth:

    actual = []
    predicted = []

    for gt, ds in zip(truth[key], dosages[key]):

        if "." in gt or ds == ".":
            continue

        alleles = gt.replace("|", "/").split("/")

        actual.append(alleles.count("1"))
        predicted.append(float(ds))

    # Correlation requires variation in both arrays

    if (
        len(actual) < 3
        or np.std(actual) == 0
        or np.std(predicted) == 0
    ):
        skipped += 1
        continue

    r = np.corrcoef(actual, predicted)[0, 1]

    empirical_r2 = r ** 2

    dr2 = float(quality[key][1])

    ac, an = map(int, frequencies[key])

    af = ac / an
    maf = min(af, 1 - af)

    results.append([dr2, empirical_r2])

    print(
        "\t".join(key)
        + f"\t{maf:.5f}"
        + f"\t{dr2:.4f}"
        + f"\t{empirical_r2:.4f}"
    )


with open("dosage_summary.txt", "w") as f:

    f.write(f"Evaluated SNPs: {len(results)}\n")
    f.write(f"Skipped SNPs: {skipped}\n")

    if results:

        values = np.array(results)

        f.write(
            f"Mean estimated DR2: "
            f"{np.mean(values[:, 0]):.4f}\n"
        )

        f.write(
            f"Mean empirical R2: "
            f"{np.mean(values[:, 1]):.4f}\n"
        )

        if (
            len(values) > 1
            and np.std(values[:, 0]) > 0
            and np.std(values[:, 1]) > 0
        ):
            correlation = np.corrcoef(
                values[:, 0], values[:, 1]
            )[0, 1]

            f.write(
                f"Correlation between quality metrics: "
                f"{correlation:.4f}\n"
            )
