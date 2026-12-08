import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

with open("phasing_accuracy.tsv") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))

rows.sort(key=lambda r: float(r["SER_percent"]))

samples = [r["Sample"] for r in rows]

ser = [
    float(r["SER_percent"]) for r in rows
]

switches = sum(
    int(r["Switch_errors"]) for r in rows
)

transitions = sum(
    int(r["Transitions"]) for r in rows
)

overall_ser = 100 * switches / transitions

fig, ax = plt.subplots(figsize=(9, 7))

ax.barh(samples, ser)

ax.axvline(
    overall_ser,
    color="red",
    linestyle="--",
    label=f"Overall SER: {overall_ser:.2f}%"
)

ax.set_xlabel("Switch error rate (%)")
ax.set_ylabel("Individual")

ax.set_title(
    "Reference-based statistical phasing accuracy"
)

ax.invert_yaxis()
ax.legend()

fig.tight_layout()

fig.savefig(
    "phasing_switch_error.png",
    dpi=300
)

plt.close(fig)

print("Phasing figure generated successfully.")
