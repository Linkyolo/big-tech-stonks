SELECT
    ticker,
    date,
    close,
    ROUND(
        100.0 * (close - LAG(close) OVER (PARTITION BY ticker ORDER BY date))
        / LAG(close) OVER (PARTITION BY ticker ORDER BY date),
        4
    ) AS rendimento_pct
FROM prices
ORDER BY ticker, date;
