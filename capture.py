from playwright.sync_api import sync_playwright
from pathlib import Path

PAGE = "https://www.aemet.es/en/eltiempo/observacion/ultimosdatos_cataluna_resumen-osteguna-08.csv?l=0066X&w=1"
ARCHIVE = Path("historian.csv")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(PAGE)
    with page.expect_download() as d:
        page.get_by_text("Export to csv").click()
    d.value.save_as("download.csv")
    browser.close()

lines = Path("download.csv").read_bytes().decode("latin-1").splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith('"Hour"'))

rows = {}
if ARCHIVE.exists():
    for l in ARCHIVE.read_text(encoding="utf-8").splitlines()[1:]:
        rows[l.split(",")[0]] = l
for l in lines[start + 1:]:
    if l.strip() and l.split(",")[1] != '"-"':
        rows[l.split(",")[0]] = l

ARCHIVE.write_text(lines[start] + "\n" + "\n".join(rows.values()) + "\n", encoding="utf-8")
