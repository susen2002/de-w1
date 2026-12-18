"""Addım 5: eyni aqreqasiya 3 üsulla: generator, pandas chunksize, DuckDB.
Hər üsul ayrı prosesdə işləyir ki, peak yaddaş (RSS) təmiz ölçülsün."""
import json, subprocess, sys, time
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])


def m_generator(path):
    from stream_agg import aggregate
    totals, bad, _ = aggregate(path)
    return {f"{c}|{s}": v for (c, s), v in totals.items()}, bad


def m_pandas(path):
    import pandas as pd
    totals = defaultdict(int); bad = 0
    for ch in pd.read_csv(path, dtype={"amount": "string"}, chunksize=100_000):
        a = ch["amount"]
        bad += int(a.str.contains(",", regex=False).sum())
        cents = (a.str.replace(",", ".", regex=False).astype("float64") * 100).round().astype("int64")
        g = cents.groupby([ch["category"], ch["store"]]).sum()
        for (c, s), v in g.items():
            totals[f"{c}|{s}"] += int(v)
    return dict(totals), bad


def m_duckdb(path):
    import duckdb
    con = duckdb.connect()
    src = f"read_csv('{path}', all_varchar=true)"
    bad = con.sql(f"SELECT count(*) FROM {src} WHERE amount LIKE '%,%'").fetchall()[0][0]
    rows = con.sql(f"""
        SELECT category, store,
               SUM(CAST(ROUND(CAST(REPLACE(amount, ',', '.') AS DOUBLE) * 100) AS BIGINT))
        FROM {src} GROUP BY 1, 2""").fetchall()
    return {f"{c}|{s}": int(v) for c, s, v in rows}, bad


def peak_mb():
    """Prosesin peak yaddaşı (MB). Linux/Mac: resource, Windows: psutil."""
    try:
        import resource
        r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return r / 1e6 if sys.platform == "darwin" else r / 1e3
    except ImportError:
        import psutil
        return psutil.Process().memory_info().peak_wset / 1e6


METHODS = {"generator": m_generator, "pandas": m_pandas, "duckdb": m_duckdb}

if __name__ == "__main__":
    sid = sys.argv[1]
    path = f"sales_{sid}.csv"
    if len(sys.argv) > 2:                       # child rejimi
        t0 = time.perf_counter()
        res, bad = METHODS[sys.argv[2]](path)
        dt = time.perf_counter() - t0
        rss_mb = peak_mb()
        print(json.dumps({"time": dt, "rss_mb": rss_mb, "bad": bad, "res": res}))
    else:                                       # parent rejimi
        out = {}
        for m in METHODS:
            r = subprocess.run([sys.executable, __file__, sid, m], capture_output=True, text=True, check=True)
            out[m] = json.loads(r.stdout.strip().splitlines()[-1])
        print("| üsul | müddət (s) | peak RSS (MB) | vergüllü sətir |")
        print("|---|---|---|---|")
        for m, o in out.items():
            print(f"| {m} | {o['time']:.2f} | {o['rss_mb']:.0f} | {o['bad']} |")
        base = out["generator"]["res"]
        same = all(o["res"] == base for o in out.values())
        print("\nÜç nəticə eynidir (qəpik dəqiqliyi):", same)
