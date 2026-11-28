import requests
from pathlib import Path

URL = "https://www.aemet.es/en/eltiempo/observacion/ultimosdatos_cataluna_resumen-osteguna-08.csv?l=0066X&w=1#"
ARCHIVE = Path("historian.csv")

text = requests.get(URL, timeout=30).content.decode("utf-8-sig")
lines = text.splitlines()

# Everything above the "Hour" header line is ignored
start = next(i for i, l in enumerate(lines) if l.startswith('"Hour"'))
header = lines[start]

def rows(lines):
    # key = timestamp, value = raw line; skips blanks and not-yet-reported hours
    return {l.split(",")[0]: l for l in lines if l.strip() and l.split(",")[1] != '"-"'}

archive = {}
if ARCHIVE.exists():
    archive = rows(ARCHIVE.read_text(encoding="utf-8").splitlines()[1:])

archive.update(rows(lines[start + 1:]))

ARCHIVE.write_text(header + "\n" + "\n".join(archive.values()) + "\n", encoding="utf-8")
