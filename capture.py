import requests

URL = "https://www.aemet.es/en/eltiempo/observacion/ultimosdatos_cataluna_resumen-osteguna-08.csv?l=0066X&w=1#"

r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
print(r.status_code, r.headers.get("content-type"))
print(r.content[:500])
