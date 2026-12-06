#!/usr/bin/env python3
"""Espejo de las noticias de ChileCompra para el Radar (corre en el Lenovo, usuario «radar»).

Desde los runners de GitHub la API de WordPress de chilecompra.gob.cl da 403 en CloudFront (sonda del 05-12-2026,
run 47553498739); desde Chile da 200. Este script, sin dependencias, baja las notas de los últimos DIAS días tal como
las entrega la API y las sube a SergioMolinaM/radar-chilecompra-datos (posts.json) con una deploy key que solo escribe
en ese repo. Toda la lógica de qué nota es un aviso vive en src/sources/chilecompra.py del radar, no aquí.

    python3 chilecompra_espejo.py <clon del repo de datos>
Sale con 1 si la API no respondió bien: no se sube nada y el radar ve el espejo viejo y lo avisa.
"""
import json
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://www.chilecompra.gob.cl/wp-json/wp/v2/posts"
CAMPOS = "id,date,date_gmt,link,title,content,categories"
DIAS = 10
POR_PAGINA = 50
MAX_PAGINAS = 10
UA = "RadarLicitaciones-TerceraLetra/1.0 (+https://terceraletra.cl)"
CHILE = timezone(timedelta(hours=-4))  # el radar lee `after` igual (src/sources/chilecompra.py)


def bajar(desde_chile: str) -> tuple[list, int]:
    posts, pagina, total = [], 1, 1
    while pagina <= min(total, MAX_PAGINAS):
        q = urllib.parse.urlencode({"per_page": POR_PAGINA, "page": pagina, "after": desde_chile,
                                    "orderby": "date", "order": "desc", "_fields": CAMPOS})
        req = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            lote = json.load(r)
            total = int(r.headers.get("X-WP-TotalPages", "1") or 1)
        if not isinstance(lote, list):
            raise ValueError("la respuesta no es una lista")
        posts.extend(p for p in lote if isinstance(p, dict))
        pagina += 1
    return posts, total


def git(clon: str, *args: str) -> str:
    r = subprocess.run(["git", "-C", clon, *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"git {args[0]} salió con {r.returncode}: {r.stderr.strip()}")
    return r.stdout


def main() -> int:
    if len(sys.argv) != 2:
        print("uso: chilecompra_espejo.py <clon del repo de datos>", file=sys.stderr)
        return 2
    try:
        return subir(sys.argv[1])
    except Exception as e:  # git o disco: mensaje limpio en el journal y salida 1 (systemd lo marca fallido)
        print(f"Espejo sin subir: {e}", file=sys.stderr)
        return 1


def subir(clon: str) -> int:
    ahora = datetime.now(timezone.utc)
    desde = (ahora - timedelta(days=DIAS)).astimezone(CHILE).replace(tzinfo=None).isoformat(timespec="seconds")
    try:
        posts, total = bajar(desde)
    except Exception as e:
        print(f"ChileCompra sin respuesta: {e}", file=sys.stderr)
        return 1
    datos = {"obtenido_utc": ahora.isoformat(timespec="seconds"), "after_chile": desde, "paginas": total,
             "completo": total <= MAX_PAGINAS, "posts": posts}
    git(clon, "pull", "--ff-only", "-q")
    with open(f"{clon}/posts.json", "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    git(clon, "add", "posts.json")
    git(clon, "commit", "-q", "-m", f"Espejo {ahora:%Y-%m-%d %H:%M} UTC: {len(posts)} notas")
    git(clon, "push", "-q")
    print(f"{len(posts)} notas desde {desde} (Chile), {total} páginas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
