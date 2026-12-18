# Həftə 1 — Hesabat (ID: <ID>)

Data: `sales_<ID>.csv` — **<SƏTİR>** sətir, **<MB>** MB.

## (a) Ən səmərəli format
| format | ölçü (MB) | yazma (s) | tam oxuma (s) | yalnız amount (s) |
|---|---|---|---|---|
| csv | | - | | |
| jsonl | | | | |
| parquet snappy | | | | |
| parquet zstd | | | | |

Nəticə: <öz rəqəmlərinizlə: Parquet zstd CSV-dən X dəfə kiçikdir, amount sütununu Y dəfə sürətli oxuyur>.
Niyə: Parquet sütun-əsaslıdır, sütun üzrə sıxır və yalnız lazım olan sütunu oxuyur; JSONL hər sətirdə sütun adlarını təkrarlayır.

## (b) store sütunundakı vergül
`"Bakı, Nərimanov"` CSV-də dırnaq içində yazılıb (RFC 4180). Oxuyucu dırnaq içindəki vergülü ayırıcı saymır, ona görə sütunlar sürüşmür. `csv.writer` bunu avtomatik edir, `csv.reader`/pandas/DuckDB eyni qaydada oxuyur.

## (c) Ədədə çevrilməyən sətirlər
Sayı: **<N>** (ümumi sətirlərin <faiz>%-i). Səbəb: amount `12,5` kimi vergüllə yazılıb (`float()` qəbul etmir). Emal: vergül nöqtə ilə əvəz edilib ədədə çevrilib, sətir atılmayıb. Təsiri: atsaydıq ümumi məbləğ <X> AZN azalardı (<faiz>%).

## Üç üsul
| üsul | müddət (s) | peak yaddaş |
|---|---|---|
| generator | | tracemalloc: <MB> |
| pandas chunksize | | RSS: <MB> |
| DuckDB | | RSS: <MB> |

Nəticələr eynidir / fərq var: <izah>.

## Məsləhətlərdən sınadıqlarım
1. <alət>: <bir cümlə>
2. <alət>: <bir cümlə>
