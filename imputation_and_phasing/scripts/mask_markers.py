import random

random.seed(42)

with open("reference_markers.tsv") as f:
    markers = f.read().splitlines()

n_mask = int(len(markers) * 0.20)

masked = random.sample(markers, n_mask)

with open("masked_markers.tsv", "w") as f:
    f.write("\n".join(masked) + "\n")

print("Total markers:", len(markers))
print("Masked markers:", n_mask)
print("Retained markers:", len(markers) - n_mask)
