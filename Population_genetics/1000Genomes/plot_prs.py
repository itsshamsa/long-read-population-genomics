import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Read individual genetic scores
prs = pd.read_csv(
    "human_PRS.sscore",
    sep=r"\s+"
)

prs = prs.rename(columns={"#IID": "sample"})

# Read population metadata
metadata = pd.read_csv(
    "integrated_call_samples_v3.20130502.ALL.panel",
    sep=r"\s+"
)

# Merge datasets
df = prs.merge(
    metadata,
    on="sample",
    validate="one_to_one"
)

assert len(df) == 310

# Standardize scores
df["PRS_Z"] = (
    (df["BETA_SUM"] - df["BETA_SUM"].mean())
    / df["BETA_SUM"].std()
)

print("Overall PRS summary:")
print(df["BETA_SUM"].describe())

print("\nPRS by population:")
print(
    df.groupby("pop")["BETA_SUM"].agg(
        ["count", "mean", "std", "min", "max"]
    )
)

# Histogram
fig, ax = plt.subplots(figsize=(9, 6))

for population, group in df.groupby("pop"):
    ax.hist(
        group["PRS_Z"],
        bins=15,
        alpha=0.5,
        density=True,
        label=population
    )

ax.set_xlabel("Standardized genetic score")
ax.set_ylabel("Density")
ax.set_title("Genetic score distribution by population")
ax.legend()

plt.tight_layout()
plt.savefig("PRS_distribution.png", dpi=300)
plt.close()

# Boxplot
fig, ax = plt.subplots(figsize=(8, 6))

populations = ["CEU", "CHB", "YRI"]

scores = [
    df.loc[df["pop"] == pop, "PRS_Z"]
    for pop in populations
]

ax.boxplot(scores)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(populations)

ax.set_ylabel("Standardized genetic score")
ax.set_title("Genetic score comparison by population")

plt.tight_layout()
plt.savefig("PRS_boxplot.png", dpi=300)
plt.close()

df.to_csv(
    "PRS_metadata.tsv",
    sep="\t",
    index=False
)

print("\nPRS plots generated successfully")
