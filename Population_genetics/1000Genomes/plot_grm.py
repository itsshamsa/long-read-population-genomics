import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Load relationship matrix
K = np.loadtxt("human_GRM.rel")

# Load sample identifiers
ids = pd.read_csv(
    "human_GRM.rel.id",
    sep=r"\s+"
)

ids = ids.rename(columns={"#IID": "sample"})

# Load population metadata
metadata = pd.read_csv(
    "integrated_call_samples_v3.20130502.ALL.panel",
    sep=r"\s+"
)

df = ids.merge(
    metadata,
    on="sample",
    how="left",
    validate="one_to_one"
)

assert df["pop"].notna().all()
assert K.shape == (len(df), len(df))

print("Matrix dimensions:", K.shape)
print("Symmetric:", np.allclose(K, K.T))
print("Mean diagonal:", np.diag(K).mean())

# Sort individuals by population
order = np.argsort(
    df["pop"].to_numpy(),
    kind="stable"
)

K_sorted = K[np.ix_(order, order)]

df_sorted = df.iloc[order]

# Plot heatmap
fig, ax = plt.subplots(figsize=(9, 8))

im = ax.imshow(
    K_sorted,
    cmap="RdBu_r",
    vmin=-0.5,
    vmax=0.5,
    interpolation="nearest"
)

counts = df_sorted["pop"].value_counts().sort_index()

boundaries = np.cumsum(counts.values)
centers = boundaries - counts.values / 2 - 0.5

ax.set_xticks(centers)
ax.set_yticks(centers)

ax.set_xticklabels(counts.index)
ax.set_yticklabels(counts.index)

for boundary in boundaries[:-1]:
    ax.axhline(boundary - 0.5, color="black")
    ax.axvline(boundary - 0.5, color="black")

ax.set_title("Genetic relationship matrix")

plt.colorbar(im, ax=ax, label="Genetic relationship")

plt.tight_layout()
plt.savefig("human_GRM_heatmap.png", dpi=300)

print("GRM heatmap generated successfully")
