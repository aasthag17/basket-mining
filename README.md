# Grocery Market Basket Analysis

Which grocery items are bought together? Association rule mining on 9,835
shopping baskets (169 items). Built with AI help.

## Method
1. Clean each basket (trim spaces, remove repeats and blanks)
2. Find frequent itemsets with FP-Growth (support >= 1%)
3. Build rules (confidence >= 25%, lift > 1) and rank by lift

## Findings
- Customers buying citrus fruit and other vegetables were about 3.3x more likely
  than average to buy root vegetables
- Beef buyers were about 3x more likely to buy root vegetables
- Buyers of curd and whole milk were about 2.8x more likely to buy yogurt

These are associations, not proof that one purchase causes another.

![Top 10 items](top_items.png)

## Run
    pip install -r requirements.txt
    python mine.py
    pytest

The data is downloaded on first run from
[Machine-Learning-with-R-datasets](https://github.com/stedy/Machine-Learning-with-R-datasets).
