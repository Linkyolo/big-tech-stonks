"""
Ingestion script: scarica dati storici da yfinance per alcuni
titoli Big Tech da salvere in un CSV per ticker in data/raw/.

uso:
    python src/ingestion.py
"""

import os
from datetime import date
import yfinance as yf

TICKERS = ["AAPL", "AMZN", "GOOGL", "META"]
START_DATE = "2010-01-01"

END_DATE = date.today().isoformat()
RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")


def download_ticker(ticker: str) -> None:
    print(f"Dowload {ticker} da {START_DATE} a {END_DATE}...")
    df = yf.download(
        ticker,
        start=START_DATE,
        end=END_DATE,
        # TODO: decidere dopo l'analisi se teniamo sia Close che Adj Close
        auto_adjust=False,
        progress=False,
    )

    if df.empty:
        print(f" Nessun dato restituito per {ticker}")
        return

    # yfinance >= 0.2 a volte restituisce colonne MultiIndex anche per un singolo ticker
    if (
        isinstance(df.columns, type(df.columns))
        and hasattr(df.columns, "nlevels")
        and df.columns.nlevels > 1
    ):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()
    df["ticker"] = ticker

    out_path = os.path.join(RAW_DIR, f"{ticker}.csv")
    df.to_csv(out_path, index=False)
    print(f"  Salvato: {out_path} ({len(df)} righe)")


def main():
    os.makedirs(RAW_DIR, exist_ok=True)
    for ticker in TICKERS:
        download_ticker(ticker)


if __name__ == "__main__":
    main()
