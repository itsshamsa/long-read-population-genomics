import pandas as pd
from scipy.stats import chi2

for model in ["uncorrected", "corrected"]:

    df = pd.read_csv(
        f"GWAS_{model}.Trait.glm.linear",
        sep=r"\s+"
    )

    df = df[
        (df["TEST"] == "ADD")
        & (df["P"] > 0)
        & (df["P"] <= 1)
    ].copy()

    # Convert p-values to chi-square statistics
    chisq = chi2.isf(df["P"], df=1)

    # Calculate genomic inflation
    lambda_gc = (
        pd.Series(chisq).median()
        / chi2.ppf(0.5, df=1)
    )

    threshold = 0.05 / len(df)

    print("\nModel:", model)
    print("Variants tested:", len(df))
    print("Lambda GC:", round(lambda_gc, 4))
    print("Significant SNPs:",
          (df["P"] < threshold).sum())
