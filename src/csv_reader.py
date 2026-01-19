import pandas as pd
from src.config import INPUT_CSV_PATH, TRANSCRIPT_URL_COLUMN

def read_transcript_urls():
    df = pd.read_csv(INPUT_CSV_PATH)

    if TRANSCRIPT_URL_COLUMN not in df.columns:
        raise ValueError(f"Missing column: {TRANSCRIPT_URL_COLUMN}")

    return (
        df[TRANSCRIPT_URL_COLUMN]
        .dropna()
        .astype(str)
        .tolist()
    )
