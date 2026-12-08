import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

with open("imputation_by_maf.tsv") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))

categories = [r["MAF"] for r in rows]

overall = [
    float(r["Concordance"]) for r in rows
]

nonref = [
    float(r["Nonref_concordance"]) for r in rows
]

dr2 = [
    float(r["Mean_DR2"]) for r in rows
]

markers = [
    int(r["Markers"]) for r in rows
]

# Figure 1: Genotype concordance

x = list(range(len(categories)))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(
    [i - width/2 for i in x],
    overall,
    width,
    label="Overall concordance"
)

ax.bar(
    [i + width/2 for i in x],
    nonref,
    width,
    label="Non-reference concordance"
)

ax.set_xticks(x, categories)
ax.set_xlabel("Reference minor allele frequency")
ax.set_ylabel("Genotype concordance (%)")
ax.set_ylim(0, 105)
ax.set_title("Imputation accuracy by allele frequency")
ax.legend()

fig.tight_layout()
fig.savefig("imputation_concordance.png", dpi=300)
plt.close(fig)


# Figure 2: Mean DR2 by MAF

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(categories, dr2)

ax.bar_label(bars, fmt="%.3f", padding=3)

ax.set_ylim(0, 1.1)
ax.set_xlabel("Reference minor allele frequency")
ax.set_ylabel("Mean DR2")
ax.set_title("Imputation quality by allele frequency")

fig.tight_layout()
fig.savefig("imputation_DR2_by_MAF.png", dpi=300)
plt.close(fig)


# Figure 3: Distribution of DR2

quality = []

with open("imputation_quality.tsv") as f:
    for line in f:
        quality.append(float(line.split()[5]))

fig, ax = plt.subplots(figsize=(8, 5))

ax.hist(quality, bins=20, edgecolor="black")

ax.axvline(
    0.8,
    linestyle="--",
    label="DR2 = 0.8"
)

ax.set_xlabel("Estimated dosage R-squared (DR2)")
ax.set_ylabel("Number of SNPs")
ax.set_title("Distribution of imputation quality")
ax.legend()

fig.tight_layout()
fig.savefig("imputation_DR2_distribution.png", dpi=300)
plt.close(fig)

print("Three figures generated successfully.")
