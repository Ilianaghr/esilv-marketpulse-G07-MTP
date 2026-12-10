import pytest

from providers.bloomberg_provider import fetch_approved_sample_prices, normalize_reference_series


def test_approved_sample_rejects_an_unsupported_ticker():
    with pytest.raises(ValueError, match="Unsupported Bloomberg ticker: UNKNOWN"):
        fetch_approved_sample_prices(("UNKNOWN",))


def test_normalization_keeps_zero_volume_and_canonical_ticker():
    series = {
        "canonical_ticker": "SP500",
        "provider_identifier": "SPX Index",
        "observations": [
            {
                "observation_date": "2026-09-01",
                "open_value": "6600",
                "high_value": "6630",
                "low_value": "6595",
                "close_value": "6620",
                "volume_value": "0",
            },
        ],
    }

    assert normalize_reference_series(series) == [
        {
            "date": "2026-09-01",
            "ticker": "SP500",
            "open": 6600.0,
            "high": 6630.0,
            "low": 6595.0,
            "close": 6620.0,
            "volume": 0,
        },
    ]
