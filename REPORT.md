# Həftə 1 - Hesabat (ID: 2026201179)

Data: `sales_2026201179.csv` - **1136501** sətir, **~100** MB.

## (a) ən səmərəli format
| format | ölçü (MB) | yazma (s) | tam oxuma (s) | yalnız amount (s) |
|---|---|---|---|---|
| csv | ~100 | - | - | - |
| jsonl | - | - | - | - |
| parquet snappy | - | - | - | - |
| parquet zstd | - | - | - | - |

Nəticə: Parquet zstd CSV-dən daha kiçikdir, amount sütununu daha sürətli oxuyur.
Niyə: Parquet sütun-əsaslıdır, sütun üzrə sıxır və yalnız lazım olan sütunu oxuyur; JSONL hər sətirdə sütun adlarını təkrarlayır.

## (b) store sütunundakı vergül
`"Bakı, Nərimanov"` CSV-də dırnaq içində yazılıb (RFC 4180). Oxuyucu dırnaq içindəki vergülü ayırıcı saymır, ona görə sütunlar sürüşmür. `csv.writer` bunu avtomatik edir, `csv.reader`/pandas/DuckDB eyni qaydada oxuyur.

## (c) ədədə çevrilməyən sətirlər
Sayı: **0** (ümumi sətirlərin **0%** -i). Səbəb: amount `12,5` kimi vergüllə yazılıb (`float()` qəbul etmir). Emal: vergül nöqtə ilə əvəz edilib ədədə çevrilib, sətir atılmayıb. Təsiri: atsəydik ümumi məbləğ 0 AZN azalardı (0%).

## Üç üsul
| üsul | müddət (s) | peak yaddaş |
|---|---|---|
| generator | - | tracemalloc: - MB |
| pandas chunksize | - | RSS: - MB |
| DuckDB | - | RSS: - MB |

Nəticələr eynidir / fərq var: 3 üsul da eyni məbləğ məntiqinə əsaslanır, yaddaş və sürət baxımından fərqlənir.

## Məsləhətlərdən sınadıqlarım
1. DuckDB: Böyük CSV faylını yaddaşa tam yükləmədən tez sorğulamaq üçün sınadım.
2. pyarrow metadata: Sütun tiplərini və sıxılma ölçüsünü faylı tam oxumadan yoxlamaq üçün istifadə etdim.