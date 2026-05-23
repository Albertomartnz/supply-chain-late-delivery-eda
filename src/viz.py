import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def set_plot_style() -> None:
    sns.set_theme(style="whitegrid", context="notebook")


def plot_late_delivery_distribution(df: pd.DataFrame, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(7, 4))[1]
    plot_df = df["is_late"].map({0: "No tardia", 1: "Tardia"}).value_counts().reset_index()
    plot_df.columns = ["delivery_status", "orders"]
    sns.barplot(data=plot_df, x="delivery_status", y="orders", hue="delivery_status", ax=ax)
    ax.set_title("Distribución de entregas tardías vs no tardías")
    ax.set_xlabel("Estado de entrega")
    ax.set_ylabel("Número de pedidos")
    ax.legend_.remove() if ax.legend_ else None
    return ax


def plot_late_delivery_by_shipping_mode(df: pd.DataFrame, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(9, 5))[1]
    plot_df = (
        df.groupby("shipping_mode", as_index=False)["is_late"]
        .mean()
        .assign(late_rate=lambda data: data["is_late"] * 100)
        .sort_values("late_rate", ascending=False)
    )
    sns.barplot(data=plot_df, x="late_rate", y="shipping_mode", hue="shipping_mode", ax=ax)
    ax.set_title("Riesgo de entrega tardía por modo de envío")
    ax.set_xlabel("Pedidos tardíos (%)")
    ax.set_ylabel("Modo de envío")
    ax.legend_.remove() if ax.legend_ else None
    return ax


def plot_sales_by_category(df: pd.DataFrame, top_n: int = 10, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(10, 6))[1]
    plot_df = (
        df.groupby("category_name", as_index=False)["sales_per_customer"]
        .sum()
        .sort_values("sales_per_customer", ascending=False)
        .head(top_n)
    )
    sns.barplot(data=plot_df, x="sales_per_customer", y="category_name", hue="category_name", ax=ax)
    ax.set_title(f"Top {top_n} categorías por ventas")
    ax.set_xlabel("Ventas acumuladas")
    ax.set_ylabel("Categoría")
    ax.legend_.remove() if ax.legend_ else None
    return ax


def plot_profit_by_region(df: pd.DataFrame, top_n: int = 10, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(10, 6))[1]
    plot_df = (
        df.groupby("order_region", as_index=False)["benefit_per_order"]
        .sum()
        .sort_values("benefit_per_order", ascending=False)
        .head(top_n)
    )
    sns.barplot(data=plot_df, x="benefit_per_order", y="order_region", hue="order_region", ax=ax)
    ax.set_title(f"Top {top_n} regiones por beneficio")
    ax.set_xlabel("Benefício acumulado")
    ax.set_ylabel("Región")
    ax.legend_.remove() if ax.legend_ else None
    return ax


def plot_delivery_delay_distribution(df: pd.DataFrame, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(8, 4))[1]
    sns.histplot(data=df, x="delivery_delay", bins=15, kde=False, ax=ax)
    ax.axvline(0, color="black", linestyle="--", linewidth=1)
    ax.set_title("Distribución del retraso de entrega")
    ax.set_xlabel("Días de retraso respecto a lo planificado")
    ax.set_ylabel("Número de pedidos")
    return ax


def plot_monthly_orders_sales(df: pd.DataFrame, ax=None):
    set_plot_style()
    ax = ax or plt.subplots(figsize=(12, 5))[1]
    plot_df = (
        df.dropna(subset=["order_year_month"])
        .groupby("order_year_month", as_index=False)
        .agg(orders=("order_id", "nunique"), sales=("sales_per_customer", "sum"))
    )
    sns.lineplot(data=plot_df, x="order_year_month", y="orders", marker="o", ax=ax)
    ax.set_title("Evolución mensual de pedidos")
    ax.set_xlabel("Mes del pedido")
    ax.set_ylabel("Número de pedidos")
    ax.tick_params(axis="x", rotation=90)
    return ax


def plot_graph(df: pd.DataFrame) -> None:
    """Backward-compatible quick plot used by the original template."""
    plot_late_delivery_distribution(df)
    plt.show()
