from pathlib import Path

import pandas as pd


def load_csv(path: str | Path, encoding: str = "latin1", **kwargs) -> pd.DataFrame:
    """Load a CSV file using a project-friendly path."""
    return pd.read_csv(Path(path), encoding=encoding, **kwargs)


def save_processed_data(df: pd.DataFrame, path: str | Path, index: bool = False) -> Path:
    """Persist a processed DataFrame, creating the output folder if needed."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=index)
    return output_path
