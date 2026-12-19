# Austin Animal Center outcomes: share of dogs and cats leaving the shelter that went home to their owner.
# Run it with:  python analysis.py   (in Colab:  !python analysis.py)   Needs pandas and matplotlib.
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CSV = "austin_outcomes.csv"   # rename the downloaded file to this, and keep it in the same folder as this script
df = pd.read_csv(CSV, dtype=str)
print("Raw rows:", len(df))

# Rule 1: one row is one outcome (an animal can leave more than once). Names are left alone.
print("Different animals:", df["Animal ID"].nunique())

# Rule 2: remove rows with no outcome recorded.
df = df[df["Outcome Type"].notna()]
print("After removing blank outcomes:", len(df))

# Rule 3: keep dogs and cats only (Other, Bird, Livestock set aside).
df = df[df["Animal Type"].isin(["Dog", "Cat"])]
print("Dog and cat rows:", len(df))

# Rule 4: "went home" = Return to Owner or Rto-Adopt (the City reports these together as RTO/RTO Adopt).
df["went_home"] = df["Outcome Type"].isin(["Return to Owner", "Rto-Adopt"])

# Rule 5: year = first four characters of DateTime; keep full years 2014-2024 only.
df["year"] = df["DateTime"].str[:4].astype(int)
full = df[df["year"].between(2014, 2024)]
print("Rows in full years 2014-2024:", len(full))

overall = full.groupby("Animal Type")["went_home"].agg(["size", "sum", "mean"])
overall["mean"] = (overall["mean"] * 100).round(1)
print("Share that went home, 2014-2024 (rows, went home, %):")
print(overall)

rates = full.groupby(["Animal Type", "year"])["went_home"].mean().mul(100).round(1).unstack(0)
print(rates)

for animal, title, fname in [
    ("Dog", "The share of dogs leaving the shelter that went home fell from about 28% in 2014 to about 15% in 2024", "dogs_went_home.png"),
    ("Cat", "Few cats leaving the shelter went home: 4.9% in 2014, 2.9% in 2024", "cats_went_home.png"),
]:
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(rates.index, rates[animal], marker="o")
    ax.set_ylim(0, None)
    ax.set_xlabel("Year")
    ax.set_ylabel("% of outcomes that were Return to Owner or Rto-Adopt")
    ax.set_title(title, fontsize=11)
    fig.tight_layout()
    fig.savefig(fname, dpi=150)
    print("Saved", fname)
