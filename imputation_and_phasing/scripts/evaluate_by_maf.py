from collections import defaultdict

frequencies = {}
quality = {}

with open("reference_frequencies.tsv") as f:
    for line in f:
        fields = line.strip().split("\t")
        key = tuple(fields[:4])

        ac = int(fields[4])
        an = int(fields[5])

        af = ac / an
        frequencies[key] = min(af, 1 - af)

with open("imputation_quality.tsv") as f:
    for line in f:
        fields = line.strip().split("\t")
        key = tuple(fields[:4])
        quality[key] = float(fields[5])


def read_genotypes(filename):
    data = {}

    with open(filename) as f:
        for line in f:
            fields = line.strip().split("\t")
            data[tuple(fields[:4])] = fields[4:]

    return data


def maf_category(maf):
    if maf < 0.05:
        return "1-5%"
    elif maf < 0.10:
        return "5-10%"
    elif maf < 0.20:
        return "10-20%"
    else:
        return "20-50%"


truth = read_genotypes("truth_genotypes.tsv")
imputed = read_genotypes("imputed_genotypes.tsv")

stats = defaultdict(lambda: {
    "markers": 0,
    "total": 0,
    "correct": 0,
    "nonref_total": 0,
    "nonref_correct": 0,
    "dr2_sum": 0
})

for key in truth:

    maf = frequencies[key]
    category = maf_category(maf)

    s = stats[category]

    s["markers"] += 1
    s["dr2_sum"] += quality[key]

    for actual, predicted in zip(truth[key], imputed[key]):

        if "." in actual or "." in predicted:
            continue

        actual = sorted(actual.replace("|", "/").split("/"))
        predicted = sorted(predicted.replace("|", "/").split("/"))

        s["total"] += 1

        if actual == predicted:
            s["correct"] += 1

        if "1" in actual:
            s["nonref_total"] += 1

            if actual == predicted:
                s["nonref_correct"] += 1


print(
    "MAF\tMarkers\tGenotypes\tConcordance"
    "\tNonref_concordance\tMean_DR2"
)

for category in ["1-5%", "5-10%", "10-20%", "20-50%"]:

    s = stats[category]

    if not s["markers"]:
        continue

    concordance = 100 * s["correct"] / s["total"]

    nonref = (
        100 * s["nonref_correct"] / s["nonref_total"]
        if s["nonref_total"] else float("nan")
    )

    dr2 = s["dr2_sum"] / s["markers"]

    print(
        f"{category}\t{s['markers']}\t{s['total']}"
        f"\t{concordance:.2f}\t{nonref:.2f}\t{dr2:.4f}"
    )
