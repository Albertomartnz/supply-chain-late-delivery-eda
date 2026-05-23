import numpy as np
import pandas as pd


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create logistics, profitability and temporal features."""
    featured = df.copy()

    if {"days_for_shipping_real", "days_for_shipment_scheduled"}.issubset(featured.columns):
        featured["delivery_delay"] = (
            featured["days_for_shipping_real"] - featured["days_for_shipment_scheduled"]
        )

    if "late_delivery_risk" in featured.columns:
        featured["is_late"] = featured["late_delivery_risk"].fillna(0).astype(int)
    elif "delivery_delay" in featured.columns:
        featured["is_late"] = (featured["delivery_delay"] > 0).astype(int)

    if "delivery_delay" in featured.columns:
        conditions = [
            featured.get("delivery_status", pd.Series(index=featured.index, dtype="object")).eq(
                "Shipping canceled"
            ),
            featured["delivery_delay"].lt(0),
            featured["delivery_delay"].eq(0),
            featured["delivery_delay"].gt(0),
        ]
        choices = ["canceled", "early", "on_time", "late"]
        featured["shipping_performance"] = np.select(conditions, choices, default="unknown")

    if {"benefit_per_order", "sales_per_customer"}.issubset(featured.columns):
        featured["profit_margin"] = np.where(
            featured["sales_per_customer"].ne(0),
            featured["benefit_per_order"] / featured["sales_per_customer"],
            np.nan,
        )

    if "order_date" in featured.columns:
        featured["order_year"] = featured["order_date"].dt.year
        featured["order_month"] = featured["order_date"].dt.month
        featured["order_year_month"] = featured["order_date"].dt.to_period("M").astype("string")

    return featured
