python -m venv .venv && source .venv/bin/activate
pip install pandas pyarrow duckdb && pip freeze > requirements.txt
python gen_w1.py <ID>
wc -l sales_<ID>.csv; du -h sales_<ID>.csv
python src/stream_agg.py sales_<ID>.csv
python src/convert_formats.py <ID>
python src/three_methods.py <ID>
# Ekran görüntüsündə: whoami && date && ID
