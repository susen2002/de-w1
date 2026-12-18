# Qərar jurnalı (ID: 2026201179)

## 1. Məbləği qəpik (int) kimi toplamaq
Seçdim: `round(float*100)` ilə int toplama. Rədd etdim: `float` toplama. Niyə: 2026201179 datasındakı böyük sətir sayı (təxminən 1136501 sətir) toplananda üç üsulun nəticəsi eyni çıxsın və yuvarlama səhvi yığılmasın.

## 2. Vergüllü amount-u düzəltmək, atmamaq
Seçdim: `,` -> `.`. Rədd etdim: sətri atmaq. Niyə: vergüllü sətirlər atılsaydı ümumi məbləğ və aqreqasiya nəticələri nəzərəçarpacaq dərəcədə azalardı.

## 3. Müqayisədə median
Seçdim: 3 ölçmənin medianı. Rədd etdim: tək ölçmə / orta. Niyə: ilk ölçmə cache və sistem yüklənməsi səbəbindən fərqli çıxa bilir, median isə daha sabit göstəricidir.