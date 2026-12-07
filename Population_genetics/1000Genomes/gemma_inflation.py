import pandas as pd
from scipy.stats import chi2

df = pd.read_csv(
    "output/GWAS_GEMMA.assoc.txt",
    sep=r"\s+"
)

df = df[
    (df["p_wald"] > 0) &
    (df["p_wald"] <= 1)
].copy()

chisq = chi2.isf(df["p_wald"], df=1)

lambda_gc = (
    pd.Series(chisq).median()
    / chi2.ppf(0.5, df=1)
)

threshold = 0.05 / len(df)

print("Variants tested:", len(df))
print("Lambda GC:", round(lambda_gc, 4))
print("Bonferroni threshold:", threshold)
print("Significant SNPs:",
      (df["p_wald"] < threshold).sum())
