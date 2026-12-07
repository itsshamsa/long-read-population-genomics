import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Read PLINK eigenvectors
df = pd.read_csv(
    "population_PCA.eigenvec",
    sep=r"\s+"
)

# Rename sample column
df = df.rename(columns={"#IID": "Sample"})

# Assign population labels
df["Population"] = df["Sample"].str[0]

# Create figure
fig, ax = plt.subplots(figsize=(8, 6))

# Plot each population separately
for population, group in df.groupby("Population"):
    ax.scatter(
        group["PC1"],
        group["PC2"],
        label=population,
        s=80
    )

# Add individual labels
for _, row in df.iterrows():
    ax.annotate(
        row["Sample"],
        (row["PC1"], row["PC2"]),
        xytext=(5, 5),
        textcoords="offset points"
    )

ax.set_xlabel("PC1")
ax.set_ylabel("PC2")
ax.set_title("Population structure - PCA")
ax.legend(title="Population")

plt.tight_layout()
plt.savefig("population_PCA.png", dpi=300)

print(df)
print("PCA figure saved successfully")
