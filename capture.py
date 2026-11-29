import requests
from pathlib import Path

URL = "https://www.aemet.es/en/eltiempo/observacion/ultimosdatos_cataluna_resumen-osteguna-08.csv?l=0066X&w=1#"
ARCHIVE = Path("historian.csv")

lines = requests.get(URL).content.decode("latin-1").splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith('"Hour"'))

rows = {}
if ARCHIVE.exists():
    for l in ARCHIVE.read_text(encoding="utf-8").splitlines()[1:]:
        rows[l.split(",")[0]] = l
for l in lines[start + 1:]:
    if l.strip() and l.split(",")[1] != '"-"':
        rows[l.split(",")[0]] = l

ARCHIVE.write_text(lines[start] + "\n" + "\n".join(rows.values()) + "\n", encoding="utf-8")
