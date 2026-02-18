import pytest
import pandas as pd

from src.momentum import load_data, compute_momentum, top_n_by_momentum


@pytest.fixture
def sample_data():
    data = {
        "date": pd.date_range("2023-01-01", periods=25),
        "ticker": ["AAA"] * 25,
        "close_price": range(1, 26)
    }
    df = pd.DataFrame(data)
    return compute_momentum(df)


def test_momentum_computation(sample_data):
    # First 20 rows should be NaN
    assert sample_data["momentum_20"].iloc[0:20].isna().all()

    # 21st value should be computed correctly
    expected = (21 / 1) - 1
    assert sample_data["momentum_20"].iloc[20] == expected


def test_invalid_date():
    df = load_data("data/prices.csv")
    df = compute_momentum(df)

    with pytest.raises(ValueError):
        top_n_by_momentum(df, "1900-01-01")


def test_less_than_n_tickers():
    df = load_data("data/prices.csv")
    df = compute_momentum(df)

    # pick an early date where momentum likely NaN
    early_date = str(df["date"].min().date())

    result = top_n_by_momentum(df, early_date)
    assert isinstance(result, list)
