"""
Carica CSV di data/raw/ in un database SQLite,
applicando lo schema definito in sql/schema.sql.
"""

import glob
import os
import sqlite3

import pandas as pd

BASE_DIR = os.path.join(os.path.dirname(__file__), "..")
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
SCHEMA_PATH = os.path.join(BASE_DIR, "sql", "schema.sql")
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "bigtech.db")

# Normalizzazione dati da yfinance allo schema
COLUMN_MAP = {
    "Date": "date",
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Adj Close": "adj_close",
    "Volume": "volume",
    "ticker": "ticker",
}


def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.rename(columns=COLUMN_MAP)
    expected = ["ticker", "date", "open", "high", "low", "close", "adj_close", "volume"]
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise ValueError(
            f"{path}: colonne mancanti {missing}, trovate {list(df.columns)}"
        )
    return df[expected]


def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH) as f:
        conn.executescript(f.read())

    csv_files = sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")))
    if not csv_files:
        print(
            f"Nessun CSV trovato in {RAW_DIR}. Manca l'esecuzione di src/ingestion.py o file sono stati cancellati"
        )
        return

    total_rows = 0
    for path in csv_files:
        df = load_csv(path)
        df.to_sql("prices", conn, if_exists="append", index=False)
        total_rows += len(df)
        print(f"Caricato {os.path.basename(path)}: {len(df)} righe")

    conn.commit()
    conn.close()
    print(f"\nTotale righe caricate: {total_rows}")
    print(f"Database creato in: {DB_PATH}")


if __name__ == "__main__":
    main()
