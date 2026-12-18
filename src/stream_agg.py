"""Addım 3: generator ilə sətir-sətir emal (pandas olmadan) + tracemalloc."""
import csv, sys, time, tracemalloc
from collections import defaultdict


def read_rows(path):
    """Generator: faylı bir anda yaddaşa yükləmir, hər dəfə 1 sətir verir."""
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f)          # dırnaqlı "Bakı, Nərimanov" dəyərini düzgün ayırır
        next(r)                    # başlıq
        yield from r


def parse_amount(s):
    """(qəpik_olaraq_int, vergüllü_idi_mi). Vergül: '12,5' -> 12.5"""
    try:
        return round(float(s) * 100), False
    except ValueError:
        return round(float(s.replace(",", ".")) * 100), True


def aggregate(path):
    totals = defaultdict(int)      # (category, store) -> qəpik (int: yığılma xətası yoxdur)
    bad = 0
    n = 0
    for _id, cat, store, amount, _d in read_rows(path):
        cents, was_bad = parse_amount(amount)
        bad += was_bad
        totals[(cat, store)] += cents
        n += 1
    return totals, bad, n


if __name__ == "__main__":
    path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    totals, bad, n = aggregate(path)
    dt = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    print(f"sətir: {n}, ədədə çevrilməyən (vergüllü): {bad}")
    print(f"müddət: {dt:.2f} s, tracemalloc peak: {peak/1e6:.2f} MB")
    for (cat, store), c in sorted(totals.items()):
        print(f"{cat:12s} {store:18s} {c/100:15,.2f}")
