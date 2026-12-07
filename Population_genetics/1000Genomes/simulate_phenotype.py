import pandas as pd
import numpy as np

# Read genotype dosages
genotypes = pd.read_csv(
    "causal_genotypes.raw",
    sep=r"\s+"
)

# Read population metadata
metadata = pd.read_csv(
    "integrated_call_samples_v3.20130502.ALL.panel",
    sep=r"\s+"
)

# Merge genotype and population data
df = genotypes.merge(
    metadata,
    left_on="IID",
    right_on="sample",
    validate="one_to_one"
)

assert len(df) == 310
assert df["rs2531714_C"].notna().all()

# Reproducible random numbers
rng = np.random.default_rng(42)

# Artificial population-related effects
population_effect = {
    "CEU": 0,
    "CHB": 5,
    "YRI": 10
}

df["Genetic_effect"] = 2 * df["rs2531714_C"]

df["Population_effect"] = df["pop"].map(
    population_effect
)

df["Noise"] = rng.normal(0, 3, len(df))

# Simulate quantitative phenotype
df["Trait"] = (
    100
    + df["Genetic_effect"]
    + df["Population_effect"]
    + df["Noise"]
)

# Prepare PLINK phenotype file
phenotype = df[["IID", "Trait"]].copy()

phenotype = phenotype.rename(
    columns={"IID": "#IID"}
)

phenotype.to_csv(
    "phenotype.tsv",
    sep="\t",
    index=False
)

print(df[["IID", "pop", "rs2531714_C", "Trait"]].head())

print("\nPhenotype summary:")
print(df["Trait"].describe())

print("\nMean phenotype by population:")
print(df.groupby("pop")["Trait"].mean())

print("\nPhenotype file created successfully")
