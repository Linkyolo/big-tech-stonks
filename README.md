# Big Tech Stock Analyzer

Progetto di una mini data analysis su titoli Big Tech (AAPL, AMZN, GOOGL, META) per fare pratica con 

- yfinance,
- SQL, 
- Jupyter.


## Step 1 — Ingestion

Scarico i dati storici OHLCV (dal 2015 a oggi) per ciascun ticker e li salvo
come CSV grezzi in `data/raw/<TICKER>.csv`.

## Struttura del repo

```
data/raw/          # CSV grezzi, uno per ticker, output di ingestion.py
data/processed/     # dati puliti/uniti, pronti per il DB
sql/                 # schema DDL e query di analisi
notebooks/          # esplorazione in Jupyter
src/                 # script Python (ingestion, caricamento DB, utils)
```

## Prossimi step

1. `src/load_db.py` — unisce i CSV grezzi e li carica in SQLite (`sql/schema.sql`)
2. `sql/queries.sql` — query di analisi (rendimenti, volatilità rolling, drawdown)
3. `notebooks/01_TBD.ipynb` — visualizzazioni e analisi esplorativa

### TODOS:

- [x] Step 1: data ingestion
- [] Step 2: creare DB
