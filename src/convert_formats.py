"""Addım 4: CSV -> JSON Lines / Parquet(snappy) / Parquet(zstd) + ölçmələr (3 ölçmənin ortası)."""
import os, statistics, sys, time
import pandas as pd


def med(fn, n=3):
    ts = []
    for _ in range(n):
        t0 = time.perf_counter(); fn(); ts.append(time.perf_counter() - t0)
    return statistics.median(ts)       # "üç ölçmənin ortası" = median


def mb(p):
    return os.path.getsize(p) / 1e6


def main(sid):
    csv_p = f"sales_{sid}.csv"
    # amount-u string oxuyub vergülü düzəldirik (addım 3-dəki qayda ilə eyni)
    df = pd.read_csv(csv_p, dtype={"amount": "string"})
    df["amount"] = df["amount"].str.replace(",", ".", regex=False).astype("float64")
    df["sold_at"] = pd.to_datetime(df["sold_at"])

    out = {
        "jsonl": f"sales_{sid}.jsonl",
        "parquet_snappy": f"sales_{sid}_snappy.parquet",
        "parquet_zstd": f"sales_{sid}_zstd.parquet",
    }
    writers = {
        "jsonl": lambda: df.to_json(out["jsonl"], orient="records", lines=True, force_ascii=False, date_format="iso"),
        "parquet_snappy": lambda: df.to_parquet(out["parquet_snappy"], compression="snappy"),
        "parquet_zstd": lambda: df.to_parquet(out["parquet_zstd"], compression="zstd"),
    }
    readers = {
        "jsonl": (lambda: pd.read_json(out["jsonl"], lines=True),
                  lambda: pd.read_json(out["jsonl"], lines=True)["amount"]),  # JSONL-də yalnız sütun oxumaq olmur
        "parquet_snappy": (lambda: pd.read_parquet(out["parquet_snappy"]),
                           lambda: pd.read_parquet(out["parquet_snappy"], columns=["amount"])),
        "parquet_zstd": (lambda: pd.read_parquet(out["parquet_zstd"]),
                         lambda: pd.read_parquet(out["parquet_zstd"], columns=["amount"])),
    }
    rows = [("csv (orijinal)", mb(csv_p), None,
             med(lambda: pd.read_csv(csv_p)),
             med(lambda: pd.read_csv(csv_p, usecols=["amount"])))]
    for k in out:
        w = med(writers[k])
        full, only = readers[k]
        rows.append((k, mb(out[k]), w, med(full), med(only)))

    print("| format | ölçü (MB) | yazma (s) | tam oxuma (s) | yalnız amount (s) |")
    print("|---|---|---|---|---|")
    for name, size, w, r, a in rows:
        print(f"| {name} | {size:.1f} | {'-' if w is None else f'{w:.2f}'} | {r:.2f} | {a:.2f} |")


if __name__ == "__main__":
    main(sys.argv[1])
