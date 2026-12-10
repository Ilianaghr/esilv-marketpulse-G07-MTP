import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    describe_relative_performance,
)


def test_align_series_keeps_common_dates_in_order():
    instrument = [
        {"date": "2026-09-04", "close": 104.0},
        {"date": "2026-09-01", "close": 100.0},
        {"date": "2026-09-02", "close": 103.0},
    ]
    benchmark = [
        {"date": "2026-09-01", "close": 200.0},
        {"date": "2026-09-03", "close": 201.0},
        {"date": "2026-09-04", "close": 202.0},
    ]

    assert align_series(instrument, benchmark) == (
        [instrument[1], instrument[0]],
        [benchmark[0], benchmark[2]],
    )


def test_period_return_matches_known_percentage():
    assert calculate_period_return([{"close": 80.0}, {"close": 90.0}]) == pytest.approx(12.5)


def test_period_return_rejects_a_zero_first_close():
    with pytest.raises(ValueError, match="nonzero first close"):
        calculate_period_return([{"close": 0.0}, {"close": 90.0}])


def test_base_100_with_only_one_observation():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]

    assert calculate_base_100(prices) == [
        {"date": "2026-09-01", "ticker": "AAPL", "value": 100.0},
    ]


@pytest.mark.parametrize(
    ("percentage_points", "description"),
    [(4.33, "outperformed"), (-2.0, "underperformed"), (0.0, "matched")],
)
def test_describe_relative_performance(percentage_points, description):
    assert describe_relative_performance(percentage_points) == description
