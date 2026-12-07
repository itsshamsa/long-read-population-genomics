import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Read PCA coordinates
pca = pd.read_csv(
    "human_PCA.eigenvec",
    sep=r"\s+"
)

pca = pca.rename(columns={"#IID": "sample"})

# Read population metadata
metadata = pd.read_csv(
    "integrated_call_samples_v3.20130502.ALL.panel",
    sep=r"\s+"
)

# Merge datasets using sample IDs
df = pd.merge(
    pca,
    metadata,
    on="sample",
    how="left",
    validate="one_to_one"
)

assert df["pop"].notna().all()

print(df.head())
print(df["pop"].value_counts())

# Create PCA plot
fig, ax = plt.subplots(figsize=(9, 7))

for population, group in df.groupby("pop"):
    ax.scatter(
        group["PC1"],
        group["PC2"],
        label=population,
        s=35,
        alpha=0.8
    )

ax.set_xlabel("PC1")
ax.set_ylabel("PC2")
ax.set_title("1000 Genomes - Population Structure")
ax.legend(title="Population")

plt.tight_layout()
plt.savefig("human_PCA.png", dpi=300)

# Save merged dataframe
df.to_csv(
    "human_PCA_metadata.tsv",
    sep="\t",
    index=False
)

print("PCA plot saved successfully")
