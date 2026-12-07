import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

df = pd.read_csv(
    "output/GWAS_GEMMA.assoc.txt",
    sep=r"\s+"
)

df = df[
    (df["p_wald"] > 0) &
    (df["p_wald"] <= 1)
].copy()

df["LOGP"] = -np.log10(df["p_wald"])

threshold = -np.log10(0.05 / len(df))

# Manhattan plot
plt.figure(figsize=(10, 5))

plt.scatter(
    df["ps"] / 1e6,
    df["LOGP"],
    s=5,
    alpha=0.6
)

plt.axhline(
    threshold,
    color="red",
    linestyle="--"
)

causal = df[df["rs"] == "rs2531714"]

plt.scatter(
    causal["ps"] / 1e6,
    causal["LOGP"],
    color="orange",
    s=60,
    label="Causal SNP"
)

plt.xlabel("Chromosome 22 position (Mb)")
plt.ylabel("-log10(p)")
plt.title("GEMMA mixed-model GWAS")
plt.legend()
plt.tight_layout()
plt.savefig("Manhattan_GEMMA.png", dpi=300)
plt.close()

# QQ plot
n = len(df)

observed = -np.log10(
    np.sort(df["p_wald"])
)

expected = -np.log10(
    (np.arange(1, n + 1) - 0.5) / n
)

plt.figure(figsize=(6, 6))

plt.scatter(expected, observed, s=8)

limit = max(expected.max(), observed.max())

plt.plot(
    [0, limit],
    [0, limit],
    "r--"
)

plt.xlabel("Expected -log10(p)")
plt.ylabel("Observed -log10(p)")
plt.title("GEMMA QQ plot")
plt.tight_layout()
plt.savefig("QQ_GEMMA.png", dpi=300)
plt.close()
