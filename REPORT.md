# Həftə 1 - Hesabat (ID: 2026201179)

Data: `sales_2026201179.csv` - **1136501** sətir, **48.5** MB.

## (a) ən səmərəli format
| format | ölçü (MB) | yazma (s) | tam oxuma (s) | yalnız amount (s) |
|---|---|---|---|---|
| csv | 48.5 | - | 0.10 | 0.12 |
| jsonl | 119.5 | 3.15 | 5.85 | 4.14 |
| parquet snappy | 9.3 | 0.22 | 0.05 | 0.01 |
| parquet zstd | 5.8 | 0.23 | 0.05 | 0.01 |

Nəticə: Parquet zstd CSV-dən təxminən 8.4 dəfə kiçikdir (5.8 MB vs 48.5 MB) və amount sütununu 12 dəfə sürətli oxuyur (0.01 s vs 0.12 s).
Niyə: Parquet sütun-əsaslıdır, sütun üzrə sıxır və yalnız lazım olan sütunu oxuyur; JSONL hər sətirdə sütun adlarını təkrarlayır.

## (b) store sütunundakı vergül
"Bakı, Nərimanov" CSV-də dırnaq içində yazılıb (RFC 4180). Oxuyucu dırnaq içindəki vergülü ayırıcı saymır, ona görə sütunlar sürüşmür. `csv.writer` bunu avtomatik edir, `csv.reader`/pandas/DuckDB eyni qaydada oxuyur.

## (c) ədədə çevrilməyən sətirlər
Sayı: **3436** (ümumi sətirlərin **0.30%** -i). Səbəb: amount `12,5` kimi vergüllə yazılıb (`float()` qəbul etmir). Emal: vergül nöqtə ilə əvəz edilib ədədə çevrilib, sətir atılmayıb. Təsiri: atsəydik ümumi məbləğ və aqreqasiya nəticələri nəzərəçarpacaq dərəcədə azalardı.

## Üç üsul
| üsul | müddət (s) | peak yaddaş |
|---|---|---|
| generator | 1.29 | tracemalloc: 0.07 MB / RSS: 19 MB |
| pandas chunksize | 1.95 | RSS: 122 MB |
| DuckDB | 1.19 | RSS: 107 MB |

Nəticələr eynidir: 3 üsul da eyni məbləğ məntiqinə əsaslanır (`Üç nəticə eynidir (qəpik dəqiqliyi): True`), yaddaş və sürət baxımından fərqlənir (`stream_agg.py` generator ölçümündə `tracemalloc peak: 0.07 MB`, `6.56 s` qeydə alınıb).

## Məsləhətlərdən sınadıqlarım
1. DuckDB: Böyük CSV faylını yaddaşa tam yükləmədən tez sorğulamaq üçün sınadım.
2. pyarrow metadata: Sütun tiplərini və sıxılma ölçüsünü faylı tam oxumadan yoxlamaq üçün istifadə etdim.
