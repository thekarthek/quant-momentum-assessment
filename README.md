# Quantitative Developer
Quant_Momentum

Bangaru Karthikreddy  
Implementation completed as part of a Quantitative Developer technical assessment.  
GitHub: https://github.com/thekarthek
Live Github : https://github.com/thekarthek/Quantitative_Developer


## 1. Overview

This project implements a 20-day rolling momentum signal across a universe of 50 equities.

Momentum is defined as:

    momentum = (price_t / price_t-20) - 1

The goal is to:
- Compute rolling momentum per ticker
- Retrieve the top N tickers ranked by momentum for a given date
- Handle real-world data issues defensively
- Structure the solution in a production-oriented manner

---

## 2. Dataset Description

The input dataset contains daily closing prices for 50 tickers over approximately two years.

Expected schema:

| Column       | Description              |
|-------------|--------------------------|
| date        | Trading date             |
| ticker      | Ticker symbol            |
| close_price | Daily closing price      |

Key observations during data exploration:
- 50 unique tickers
- Date range: 2023-01-03 to 2024-12-31
- 4 missing close_price values

Missing values are not forward-filled to avoid introducing bias.

---

## 3. Implementation Details

### 3.1 Data Loading

The `load_data()` function:

- Validates required columns
- Converts `date` to datetime
- Removes duplicate rows
- Sorts by `ticker` and `date`
- Ensures schema integrity

This ensures clean and ordered time-series data before feature computation.

---

### 3.2 Momentum Computation

The `compute_momentum()` function:

- Uses vectorized operations
- Applies `groupby("ticker").shift(20)`
- Avoids look-ahead bias
- Leaves momentum as NaN when insufficient history exists

Vectorized implementation ensures efficiency and scalability.

---

### 3.3 Ranking Function

The `top_n_by_momentum()` function:

- Filters data for a given date
- Drops undefined momentum values
- Returns the top N tickers sorted descending
- Raises an error for invalid dates

This design ensures defensive handling of edge cases.

---

## 4. Project Structure

```

quant_momentum/
│
├── data/                  # Raw dataset (not tracked in Git)
├── src/
│   └── momentum.py        # Core logic
├── tests/
│   └── test_momentum.py   # Unit tests
├── .gitignore
└── README.md

```

---

## 5. How To Run

From project root:

```

python src/momentum.py

```

This will:
- Load the dataset
- Compute 20-day momentum
- Print the top 5 tickers for the latest available date

---

## 6. Running Tests

To run unit tests:

```

python -m pytest

```

Tests cover:
- Correct momentum calculation
- First 20 observations per ticker being NaN
- Invalid date handling
- Edge cases with insufficient data

---

## 7. Edge Case Handling

The implementation explicitly handles:

- Missing close prices
- Invalid input dates
- Insufficient historical window
- Duplicate rows
- Incorrect schema

Momentum is undefined if:
- Current price is missing
- Lagged price is missing

No forward-filling is applied to avoid bias.

---

## 8. Performance Considerations

- Fully vectorized computation (no row-wise loops)
- Uses groupby + shift for efficient lag calculation
- Scales well to larger universes
- Suitable for batch processing

For larger datasets:
- Parquet format recommended over CSV
- Incremental computation can be implemented
- Can be adapted to distributed frameworks (e.g., Spark)

---

## 9. Production Considerations

In a production environment, this signal would:

- Run as a scheduled daily batch job
- Store results in a signal database
- Include logging and monitoring
- Validate data freshness
- Trigger alerts on missing tickers

Additional improvements:
- Add transaction cost modeling
- Add volatility adjustment
- Add sector-neutral ranking
- Add backtesting pipeline

---

## 10. Design Principles Followed

- No look-ahead bias
- Defensive programming
- Clean separation of concerns
- Test-driven validation
- Version-controlled project structure
- Production-oriented thinking

---

## 11. Example Output

Example:

Top 5 tickers on 2024-12-31:

    ['TICK22', 'TICK40', 'TICK39', 'TICK36', 'TICK26']

---

## 12. Summary

This implementation demonstrates:

- Time-series data handling
- Quantitative signal construction
- Cross-sectional ranking
- Clean engineering practices
- Production-aware design
