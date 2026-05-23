import re
from typing import Any

import pandas as pd


DATE_COLUMNS = ("order_date", "shipping_date")


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names to lowercase snake_case."""
    cleaned = df.copy()
    cleaned.columns = [_normalize_column_name(column) for column in cleaned.columns]
    cleaned = cleaned.rename(
        columns={
            "order_date_dateorders": "order_date",
            "shipping_date_dateorders": "shipping_date",
        }
    )
    return cleaned


def check_dataset_quality(df: pd.DataFrame) -> dict[str, Any]:
    """Return a compact quality report for missing values, duplicates and dtypes."""
    missing = (
        pd.DataFrame(
            {
                "missing_values": df.isna().sum(),
                "missing_rate": df.isna().mean(),
            }
        )
        .query("missing_values > 0")
        .sort_values("missing_rate", ascending=False)
    )

    return {
        "shape": df.shape,
        "duplicated_rows": int(df.duplicated().sum()),
        "missing_values": missing,
        "dtypes": df.dtypes.astype(str).sort_index(),
    }


def clean_supply_chain_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply reproducible cleaning steps for the DataCo supply chain dataset."""
    cleaned = clean_column_names(df)
    cleaned = cleaned.drop_duplicates().copy()

    for column in cleaned.select_dtypes(include="object").columns:
        cleaned[column] = cleaned[column].str.strip()

    for column in DATE_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_datetime(cleaned[column], errors="coerce")

    numeric_candidates = [
        "days_for_shipping_real",
        "days_for_shipment_scheduled",
        "benefit_per_order",
        "sales_per_customer",
        "late_delivery_risk",
        "order_item_discount",
        "order_item_discount_rate",
        "order_item_profit_ratio",
        "order_item_quantity",
        "sales",
        "order_item_total",
        "order_profit_per_order",
        "product_price",
    ]
    for column in numeric_candidates:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    return cleaned


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Backward-compatible alias used by the original template."""
    return clean_supply_chain_data(df)


def _normalize_column_name(column: str) -> str:
    column = column.strip().lower()
    column = column.replace("(", " ").replace(")", " ")
    column = re.sub(r"[^a-z0-9]+", "_", column)
    column = re.sub(r"_+", "_", column).strip("_")
    return column
