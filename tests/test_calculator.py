from accounting.calculator import calculate, summarize


def test_electricity_is_scope2():
    r = calculate("electricity", 100)
    assert r["scope"] == 2 and r["kgco2e"] > 0


def test_summary_total():
    t = summarize([calculate("electricity", 100), calculate("diesel", 10)])
    assert t["total"] == t[1] + t[2] + t[3]
