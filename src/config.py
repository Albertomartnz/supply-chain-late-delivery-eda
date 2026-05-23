from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = ROOT / "data" / "raw" / "DataCoSupplyChainDataset.csv"
DATA_DICTIONARY_PATH = ROOT / "docs" / "DescriptionDataCoSupplyChain.csv"
OUT_PATH = ROOT / "data" / "processed" / "dataco_supply_chain_processed.csv"
