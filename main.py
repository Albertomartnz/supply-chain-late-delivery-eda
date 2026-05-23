from src.cleaning import clean_supply_chain_data
from src.config import OUT_PATH, RAW_PATH
from src.features import build_features
from src.io import load_csv, save_processed_data


def main() -> None:
    df_raw = load_csv(RAW_PATH)
    df_clean = clean_supply_chain_data(df_raw)
    df_processed = build_features(df_clean)
    output_path = save_processed_data(df_processed, OUT_PATH)
    print(f"Saved processed dataset: {output_path}")
    print(f"Rows: {df_processed.shape[0]:,} | Columns: {df_processed.shape[1]:,}")


if __name__ == "__main__":
    main()
