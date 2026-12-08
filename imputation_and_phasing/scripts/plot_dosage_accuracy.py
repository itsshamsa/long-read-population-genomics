import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

with open("dosage_accuracy.tsv") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))

estimated = [float(r["DR2"]) for r in rows]

empirical = [
    float(r["Empirical_R2"]) for r in rows
]

maf = [float(r["MAF"]) for r in rows]

fig, ax = plt.subplots(figsize=(7, 6))

scatter = ax.scatter(
    estimated,
    empirical,
    c=maf,
    cmap="viridis",
    alpha=0.6,
    s=20
)

ax.plot(
    [0, 1],
    [0, 1],
    "--",
    color="grey",
    label="Perfect agreement"
)

ax.set_xlim(-0.02, 1.02)
ax.set_ylim(-0.02, 1.02)

ax.set_xlabel("Beagle estimated DR2")
ax.set_ylabel("Empirical dosage R²")

ax.set_title(
    "Estimated versus empirical imputation quality"
)

fig.colorbar(
    scatter,
    ax=ax,
    label="Reference minor allele frequency"
)

ax.legend()

fig.tight_layout()

fig.savefig(
    "imputation_dosage_accuracy.png",
    dpi=300
)

plt.close(fig)
