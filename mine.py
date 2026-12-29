"""Market basket analysis: which grocery items are bought together?"""
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from mlxtend.frequent_patterns import association_rules, fpgrowth
from mlxtend.preprocessing import TransactionEncoder

URL = ("https://raw.githubusercontent.com/stedy/"
       "Machine-Learning-with-R-datasets/master/groceries.csv")
DATA = Path("groceries.csv")


def load_baskets(path):
    """One basket per line; trim spaces and drop repeats and blanks."""
    with open(path, encoding="utf-8") as f:
        baskets = [sorted({i.strip() for i in line.split(",") if i.strip()}) for line in f]
    return [b for b in baskets if b]


def find_rules(baskets, min_support=0.01, min_confidence=0.25):
    """Frequent itemsets with FP-Growth, then rules sorted by lift."""
    encoder = TransactionEncoder()
    table = pd.DataFrame(encoder.fit(baskets).transform(baskets), columns=encoder.columns_)
    itemsets = fpgrowth(table, min_support=min_support, use_colnames=True)
    rules = association_rules(itemsets, metric="confidence", min_threshold=min_confidence)
    rules = rules[rules["lift"] > 1].sort_values("lift", ascending=False)
    for column in ("antecedents", "consequents"):
        rules[column] = rules[column].apply(lambda items: " + ".join(sorted(items)))
    return rules[["antecedents", "consequents", "support", "confidence", "lift"]]


def plot_top_items(baskets, path="top_items.png"):
    counts = pd.Series([item for b in baskets for item in b]).value_counts().head(10)
    ax = (counts / len(baskets) * 100).sort_values().plot.barh(figsize=(8, 5))
    ax.set_xlabel("% of baskets")
    ax.set_title("Top 10 items")
    plt.tight_layout()
    plt.savefig(path, dpi=150)


def main():
    if not DATA.exists():
        urllib.request.urlretrieve(URL, DATA)
    baskets = load_baskets(DATA)
    rules = find_rules(baskets)
    rules.round(3).to_csv("rules.csv", index=False)
    plot_top_items(baskets)
    print(f"Baskets: {len(baskets)}")
    print(f"Unique items: {len({i for b in baskets for i in b})}")
    print(f"Rules found: {len(rules)}\n")
    print(rules.head(8).round(3).to_string(index=False))


if __name__ == "__main__":
    main()
