import pandas as pd
from typing import List


def load_data(path: str) -> pd.DataFrame:
    """
    Load and validate price data.

    Expected columns:
        - date
        - ticker
        - close_price
    """

    df = pd.read_csv(path)

    required_cols = {"date", "ticker", "close_price"}
    if not required_cols.issubset(df.columns):
        raise ValueError("Missing required columns in dataset.")

    # Convert date column
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Drop rows with invalid dates
    df = df.dropna(subset=["date"])

    # Remove duplicates
    df = df.drop_duplicates()

    # Sort properly
    df = df.sort_values(["ticker", "date"])

    return df


def compute_momentum(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """
    Compute rolling momentum per ticker:
        momentum = (price_t / price_t-window) - 1
    """

    df = df.copy()
    df = df.sort_values(["ticker", "date"])

    # Vectorized calculation (efficient)
    df["momentum_20"] = (
        df["close_price"] /
        df.groupby("ticker")["close_price"].shift(window)
    ) - 1

    return df


def top_n_by_momentum(
    df: pd.DataFrame,
    date: str,
    n: int = 5
) -> List[str]:
    """
    Return top n tickers by momentum for a given date.

    Parameters:
        df: DataFrame with momentum column
        date: date string (YYYY-MM-DD)
        n: number of top tickers to return

    Returns:
        List of ticker symbols
    """

    date = pd.to_datetime(date)

    daily = df[df["date"] == date]

    if daily.empty:
        raise ValueError("No data available for the given date.")

    # Drop rows where momentum is NaN
    daily = daily.dropna(subset=["momentum_20"])

    if daily.empty:
        return []

    top = (
        daily.sort_values("momentum_20", ascending=False)
        .head(n)
    )

    return top["ticker"].tolist()


if __name__ == "__main__":

    # Load
    df = load_data("data/prices.csv")

    print("Data Overview")
    print("---------------------------")
    print("Unique tickers:", df["ticker"].nunique())
    print("Date range:", df["date"].min(), "to", df["date"].max())
    print("Missing values:\n", df.isna().sum())

    # Compute momentum
    df = compute_momentum(df)

    print("\nMomentum preview:")
    print(df.head(25))

    # Example: Get top 5 tickers for last date
    example_date = str(df["date"].max().date())

    print(f"\nTop 5 tickers on {example_date}:")
    print(top_n_by_momentum(df, example_date))
