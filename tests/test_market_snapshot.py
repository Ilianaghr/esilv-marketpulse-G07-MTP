import json

from dashboard import comparison_figure
from main import DATA_DIR, build_market_snapshot


def test_bloomberg_rows_match_the_reference():
    snapshot = build_market_snapshot()
    expected = json.loads((DATA_DIR / "bloomberg_reference_expected.json").read_text())
    for role in ("instrument", "benchmark"):
        ticker = snapshot[role]["ticker"]
        rows = [row for row in expected["rows"] if row["ticker"] == ticker]
        assert snapshot[f"{role}_prices"] == rows


def test_dashboard_uses_the_same_comparison_as_the_local_csv():
    csv_snapshot = build_market_snapshot("csv")
    sample_snapshot = build_market_snapshot()
    assert csv_snapshot["provider"] == "CSV"
    for key in ("instrument_return", "benchmark_return", "relative_performance"):
        assert csv_snapshot[key] == sample_snapshot[key]

    chart = comparison_figure(sample_snapshot)
    assert len(chart.data) == 2
    for trace, role in zip(chart.data, ("instrument", "benchmark"), strict=True):
        series = csv_snapshot[f"{role}_base_100"]
        assert trace.name == csv_snapshot[role]["ticker"]
        assert list(trace.x) == [row["date"] for row in series]
        assert list(trace.y) == [row["value"] for row in series]
