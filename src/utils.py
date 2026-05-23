import pandas as pd


def assert_columns(df: pd.DataFrame, required: list[str]) -> None:
    """Raise an explicit error when expected columns are not available."""
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")


def missing_values_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return missing values sorted by missing rate."""
    return (
        pd.DataFrame(
            {
                "missing_values": df.isna().sum(),
                "missing_rate": df.isna().mean().mul(100).round(2),
            }
        )
        .query("missing_values > 0")
        .sort_values("missing_rate", ascending=False)
    )


def iqr_outlier_summary(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Summarize plausible outliers using the IQR rule without removing records."""
    rows = []
    for column in columns:
        if column not in df.columns:
            continue
        series = pd.to_numeric(df[column], errors="coerce").dropna()
        if series.empty:
            continue
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        outlier_count = int(((series < lower) | (series > upper)).sum())
        rows.append(
            {
                "column": column,
                "min": series.min(),
                "q1": q1,
                "median": series.median(),
                "q3": q3,
                "max": series.max(),
                "iqr_outliers": outlier_count,
                "iqr_outlier_rate": round(outlier_count / len(series) * 100, 2),
            }
        )
    return pd.DataFrame(rows)
