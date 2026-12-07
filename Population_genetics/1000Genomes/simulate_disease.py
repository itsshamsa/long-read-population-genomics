import pandas as pd
import numpy as np

genotypes = pd.read_csv(
    "causal_genotypes.raw",
    sep=r"\s+"
)

metadata = pd.read_csv(
    "integrated_call_samples_v3.20130502.ALL.panel",
    sep=r"\s+"
)

df = genotypes.merge(
    metadata,
    left_on="IID",
    right_on="sample",
    validate="one_to_one"
)

rng = np.random.default_rng(42)

population_effect = {
    "CEU": 0,
    "CHB": 0.6,
    "YRI": 1.2
}

df["Log_odds"] = (
    -2
    + 0.8 * df["rs2531714_C"]
    + df["pop"].map(population_effect)
)

df["Probability"] = (
    1 / (1 + np.exp(-df["Log_odds"]))
)

# Simulate disease status
# PLINK: 1 = control, 2 = case
df["Disease"] = rng.binomial(
    1, df["Probability"]
) + 1

phenotype = df[["IID", "Disease"]].rename(
    columns={"IID": "#IID"}
)

phenotype.to_csv(
    "disease_phenotype.tsv",
    sep="\t",
    index=False
)

print("Case-control counts:")
print(df["Disease"].value_counts())

print("\nDisease status by population:")
print(pd.crosstab(df["pop"], df["Disease"]))

print("\nDisease phenotype created successfully")
