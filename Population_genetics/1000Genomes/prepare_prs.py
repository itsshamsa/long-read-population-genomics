import pandas as pd
import numpy as np

freq = pd.read_csv(
    "human_freq.afreq",
    sep=r"\s+"
)

pruned = pd.read_csv(
    "human_prune.prune.in",
    header=None,
    names=["ID"]
)

df = freq.merge(pruned, on="ID")

# Select ten variants reproducibly
df = df.sample(n=10, random_state=42).copy()

rng = np.random.default_rng(42)

df["BETA"] = rng.normal(0, 0.3, len(df))

score = df[["ID", "ALT", "BETA"]].rename(
    columns={"ALT": "A1"}
)

score.to_csv(
    "prs_weights.tsv",
    sep="\t",
    index=False
)

print(score)
