import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

for model in ["uncorrected", "corrected"]:

    filename = f"GWAS_{model}.Trait.glm.linear"

    df = pd.read_csv(filename, sep=r"\s+")

    # Retain valid additive association tests
    df = df[
        (df["TEST"] == "ADD")
        & (df["P"] > 0)
        & (df["P"] <= 1)
    ].copy()

    df["LOGP"] = -np.log10(df["P"])

    threshold = 0.05 / len(df)

    significant = df[df["P"] < threshold]

    print("\nModel:", model)
    print("Variants tested:", len(df))
    print("Significant variants:", len(significant))

    print("\nTop five associations:")
    print(
        df.nsmallest(5, "P")[
            ["ID", "POS", "A1", "BETA", "P"]
        ]
    )

    # Regional Manhattan plot
    fig, ax = plt.subplots(figsize=(12, 5))

    ax.scatter(
        df["POS"] / 1e6,
        df["LOGP"],
        s=8,
        alpha=0.6
    )

    ax.axhline(
        -np.log10(threshold),
        color="red",
        linestyle="--",
        label="Bonferroni threshold"
    )

    causal = df[df["ID"] == "rs2531714"]

    ax.scatter(
        causal["POS"] / 1e6,
        causal["LOGP"],
        color="orange",
        s=70,
        label="Simulated causal SNP"
    )

    ax.set_xlabel("Chromosome 22 position (Mb)")
    ax.set_ylabel("-log10(P)")
    ax.set_title(f"Regional GWAS - {model}")
    ax.legend()

    plt.tight_layout()
    plt.savefig(f"Manhattan_{model}.png", dpi=300)
    plt.close()

    # QQ plot
    observed = -np.log10(np.sort(df["P"]))

    n = len(observed)

    expected = -np.log10(
        (np.arange(1, n + 1) - 0.5) / n
    )

    fig, ax = plt.subplots(figsize=(6, 6))

    ax.scatter(expected, observed, s=8)

    limit = max(expected.max(), observed.max())

    ax.plot(
        [0, limit],
        [0, limit],
        linestyle="--",
        color="red"
    )

    ax.set_xlabel("Expected -log10(P)")
    ax.set_ylabel("Observed -log10(P)")
    ax.set_title(f"QQ plot - {model}")

    plt.tight_layout()
    plt.savefig(f"QQ_{model}.png", dpi=300)
    plt.close()

print("\nAll GWAS plots generated successfully")
