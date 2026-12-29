from mine import find_rules, load_baskets


def test_load_cleans_baskets(tmp_path):
    f = tmp_path / "b.csv"
    f.write_text("milk, bread ,milk\n\n")
    assert load_baskets(f) == [["bread", "milk"]]


def test_finds_items_bought_together():
    baskets = [["bread", "butter"]] * 5 + [["milk"]] * 5
    rules = find_rules(baskets)
    top = rules.iloc[0]
    assert {top["antecedents"], top["consequents"]} == {"bread", "butter"}
    assert top["lift"] == 2.0
