def read_genotypes(filename):

    variants = {}

    with open(filename) as f:

        for line in f:

            fields = line.rstrip().split("\t")

            key = tuple(fields[:4])

            if key in variants:
                raise ValueError(f"Duplicate variant: {key}")

            variants[key] = fields[4:]

    return variants


truth = read_genotypes("truth_genotypes.tsv")
imputed = read_genotypes("imputed_genotypes.tsv")

total = 0
correct = 0

nonref_total = 0
nonref_correct = 0

missing = 0

if truth.keys() != imputed.keys():
    raise ValueError("Variant sets do not match")

for key in truth:

    if len(truth[key]) != len(imputed[key]):
        raise ValueError("Sample counts do not match")

    for actual, predicted in zip(truth[key], imputed[key]):

        if "." in actual or "." in predicted:
            missing += 1
            continue

        actual = sorted(actual.replace("|", "/").split("/"))
        predicted = sorted(predicted.replace("|", "/").split("/"))

        total += 1

        if actual == predicted:
            correct += 1

        if "1" in actual:

            nonref_total += 1

            if actual == predicted:
                nonref_correct += 1


print("Evaluated markers:", len(truth))
print("Evaluated genotypes:", total)
print("Correct genotypes:", correct)
print("Incorrect genotypes:", total - correct)
print("Missing genotypes:", missing)

if total:
    print(f"Overall concordance: {correct / total * 100:.2f}%")

if nonref_total:
    print("Non-reference genotypes:", nonref_total)
    print(
        f"Non-reference concordance: "
        f"{nonref_correct / nonref_total * 100:.2f}%"
    )
