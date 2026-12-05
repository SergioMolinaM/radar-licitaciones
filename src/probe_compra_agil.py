"""Sonda de la API de Compra Ágil: qué consulta responde y cuál da 504.

Manual (workflow probe-compra-agil.yml), no envía correo ni toca data/.
Desde agosto 2026 el barrido diario cae con 504 (~29 s) en la página 1 con
estado+publicado_desde+ordenar_por+tamano_pagina=50. Esta sonda prueba
variantes de esos parámetros, dos rondas, y registra código, tiempo y
paginación de cada una. El ticket va solo en el header y nunca se imprime.

Uso: python -m src.probe_compra_agil            (alternativas a los diarios que dan 504)
     python -m src.probe_compra_agil --variantes (sondas del 14 y 16-oct)
     python -m src.probe_compra_agil --paginacion (listado sin q, todas las páginas de 1 día)
"""

import os
import sys
import time
from datetime import datetime, timedelta, timezone

import requests

from .config import COMPRA_AGIL_API_URL

TIMEOUT = 60


def _desde(dias: int) -> str:
    return (datetime.now(timezone.utc) - timedelta(days=dias)).strftime("%Y-%m-%dT%H:%M:%SZ")


VARIANTES = [
    ("A actual (3 d, ordenar, 50)", {"estado": "publicada", "publicado_desde": _desde(3), "ordenar_por": "FechaPublicacion", "tamano_pagina": 50}),
    # 14-oct, ronda sin q: A-F tardaron 23-29 s y cayeron en 504 al pasar 29 s, sea cual
    # fuera el tamaño de página, el orden o la ventana; tamano_pagina < 10 da 400.
    # q: palabras clave en nombre/descripción, filtradas en el servidor (guía §5.1 Grupo 5).
    ("Q1 q=IA, 3 d, 50", {"q": "inteligencia artificial", "estado": "publicada", "publicado_desde": _desde(3), "tamano_pagina": 50}),
    ("Q2 q=capacitación, 3 d, 50", {"q": "capacitación", "estado": "publicada", "publicado_desde": _desde(3), "tamano_pagina": 50}),
    ("Q3 q=sitio web, solo estado, 50", {"q": "sitio web", "estado": "publicada", "tamano_pagina": 50}),
    ("Q4 q=encuesta, 3 d, ordenar, 50", {"q": "encuesta", "estado": "publicada", "publicado_desde": _desde(3), "ordenar_por": "FechaPublicacion", "tamano_pagina": 50}),
]


def _probar(ticket: str, nombre: str, params: dict) -> None:
    params = {**params, "numero_pagina": 1}
    t0 = time.monotonic()
    try:
        resp = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=params, timeout=TIMEOUT)
    except requests.RequestException as e:
        print(f"{nombre:30} | error de red tras {time.monotonic() - t0:5.1f} s — {type(e).__name__}")
        return
    dt = time.monotonic() - t0
    detalle = ""
    if resp.status_code == 200:
        try:
            payload = resp.json().get("payload") or {}
            pag = payload.get("paginacion") or {}
            items = payload.get("items") or []
            nombres = "; ".join((i.get("nombre") or "")[:40] for i in items[:3])
            detalle = f"items={len(items)} paginacion={pag} | {nombres}"
        except ValueError:
            detalle = "JSON inválido"
    else:
        detalle = resp.text[:200].replace("\n", " ")
    print(f"{nombre:30} | HTTP {resp.status_code} | {dt:5.1f} s | {detalle}")


# 16-oct: ¿q calza la frase, todas las palabras o cualquiera? El buscador público
# dio «sitio web» 15, «página web» 12, «portal web» 128: sugiere «cualquiera».
# Si «web» sola contiene a las cinco frases web, una consulta reemplaza cinco.
SEMANTICA = ["web", "sitio web", "página web", "portal web", "plataforma web", "diseño web", "sitio", "portal"]


def _codigos(ticket: str, termino: str, desde: str) -> set[str] | None:
    codigos: set[str] = set()
    for pagina in range(1, 6):
        params = {"q": termino, "estado": "publicada", "publicado_desde": desde, "tamano_pagina": 50, "numero_pagina": pagina}
        resp = None
        for _ in range(3):
            try:
                resp = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=params, timeout=TIMEOUT)
            except requests.RequestException:
                resp = None
            if resp is not None and resp.status_code == 200:
                break
            time.sleep(5)
        if resp is None or resp.status_code != 200:
            return None
        payload = resp.json().get("payload") or {}
        items = payload.get("items") or []
        codigos |= {i.get("codigo") for i in items if i.get("codigo")}
        if len(items) < 50:
            return codigos
    print(f"  {termino!r}: más de 5 páginas, conjunto truncado")
    return codigos


def semantica(ticket: str) -> None:
    desde = _desde(7)
    print(f"--- semántica de q, publicadas desde {desde}")
    res = {}
    for t in SEMANTICA:
        res[t] = _codigos(ticket, t, desde)
        print(f"{t:16} | {'sin respuesta' if res[t] is None else len(res[t])}")
    w = res.get("web")
    if w is None:
        print("«web» sin respuesta: no se puede concluir")
        return
    for t in SEMANTICA[1:6]:
        if res[t] is not None:
            print(f"{t:16} ⊆ web: {res[t] <= w} (fuera de web: {len(res[t] - w)})")
    for frase, palabra in (("sitio web", "sitio"), ("portal web", "portal")):
        f, p = res.get(frase), res.get(palabra)
        if f is not None and p is not None:
            print(f"{frase!r} = {palabra!r} ∪ web: {f == (p | w)}; = ∩: {f == (p & w)}")


# 28-oct (run 40741312235): de las palabras sueltas de los cuatro diarios que dan
# 504 respondieron «web» (2 de 2 rondas), «digital» y «audiovisual» (1 de 2);
# «diseño», «redes», «sociales», «marketing» y «producción», 504 en las dos.
# 29-oct: ¿qué término trae redes sociales, marketing y difusión? «web» va de
# control positivo, «redes sociales» de control negativo, y al final el listado
# sin q de 1 día, por si cabe en 29 s.
ALTERNATIVAS = [
    "web", "redes sociales",
    "publicidad", "difusión", "comunicaciones", "comunicación", "contenidos",
    "community", "campaña", "fotografía", "video", "gráfico",
]


def alternativas(ticket: str) -> None:
    desde = _desde(3)
    for ronda in (1, 2):
        print(f"--- alternativas, ronda {ronda} ({datetime.now(timezone.utc):%H:%M:%S} UTC), desde {desde}")
        for t in ALTERNATIVAS:
            _probar(ticket, f"q={t}", {"q": t, "estado": "publicada", "publicado_desde": desde, "tamano_pagina": 50})
            time.sleep(5)
        _probar(ticket, "sin q, 1 d", {"estado": "publicada", "publicado_desde": _desde(1), "tamano_pagina": 50})
        time.sleep(5)


# 30-oct (run 41078223545): el listado sin q de 1 día respondió en 3-4 s en las dos
# rondas (3.040 resultados, 61 páginas); el 14-oct el de 3 días caía en 504. Si todas
# las páginas responden, se puede bajar todo y filtrar local en vez de 140 términos q.
# Esta sonda recorre todas las páginas: código, tiempo, ítems y códigos únicos.
def paginacion(ticket: str, dias: int = 1, pausa: float = 5) -> None:
    desde = _desde(dias)
    print(f"--- paginación sin q, {dias} d ({datetime.now(timezone.utc):%H:%M:%S} UTC), desde {desde}")
    codigos, total, pagina, fallas, t_inicio = set(), None, 1, 0, time.monotonic()
    while total is None or pagina <= total:
        params = {"estado": "publicada", "publicado_desde": desde, "tamano_pagina": 50, "numero_pagina": pagina}
        t0 = time.monotonic()
        try:
            resp = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=params, timeout=TIMEOUT)
        except requests.RequestException as e:
            print(f"pág {pagina:3} | error de red tras {time.monotonic() - t0:5.1f} s — {type(e).__name__}")
            fallas += 1
            pagina += 1
            continue
        dt = time.monotonic() - t0
        if resp.status_code == 200:
            payload = resp.json().get("payload") or {}
            pag = payload.get("paginacion") or {}
            total = total or pag.get("total_paginas") or 0
            items = payload.get("items") or []
            codigos |= {i.get("codigo") for i in items}
            print(f"pág {pagina:3}/{total} | HTTP 200 | {dt:5.1f} s | items={len(items)} total_resultados={pag.get('total_resultados')}")
        else:
            fallas += 1
            print(f"pág {pagina:3} | HTTP {resp.status_code} | {dt:5.1f} s | {resp.text[:120]!r} | Retry-After={resp.headers.get('Retry-After')}")
            if resp.status_code == 429:
                print("429: se detiene")
                break
            if total is None:
                total = 1  # sin la primera página no se sabe cuántas hay
        pagina += 1
        time.sleep(pausa)
    print(f"--- fin: {pagina - 1} páginas pedidas, {fallas} fallas, {len(codigos)} códigos únicos, "
          f"{time.monotonic() - t_inicio:.0f} s")


def chilecompra() -> None:
    """05-12-2026: la API de noticias de ChileCompra da 403 desde los runners de GitHub y 200 desde
    Chile con el mismo User-Agent. Registra código y cabeceras de respuesta por URL y por cabecera."""
    urls = [
        "https://www.chilecompra.gob.cl/wp-json/wp/v2/posts?per_page=2&_fields=id,date,link",
        "https://www.chilecompra.gob.cl/feed/",
        "https://www.chilecompra.gob.cl/",
    ]
    cabeceras = {
        "radar": {"User-Agent": "RadarLicitaciones-TerceraLetra/1.0 (+https://terceraletra.cl)"},
        "navegador": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
            "Accept": "application/json,text/html;q=0.9,*/*;q=0.8",
            "Accept-Language": "es-CL,es;q=0.9",
        },
    }
    for url in urls:
        for nombre, h in cabeceras.items():
            t0 = time.time()
            try:
                r = requests.get(url, headers=h, timeout=TIMEOUT)
                extra = {k: v for k, v in r.headers.items()
                         if k.lower() in ("server", "cf-ray", "x-cache", "x-sucuri-id", "x-sucuri-block", "via")}
                print(f"{url} [{nombre}] -> {r.status_code} en {time.time() - t0:.1f}s {extra} "
                      f"{r.text[:160]!r}")
            except requests.RequestException as e:
                print(f"{url} [{nombre}] -> error {type(e).__name__}: {e}")
    try:
        print("IP de salida:", requests.get("https://api.ipify.org", timeout=TIMEOUT).text)
    except requests.RequestException as e:
        print("IP de salida: sin respuesta", e)


def main() -> int:
    if "--chilecompra" in sys.argv:
        chilecompra()
        return 0
    ticket = os.getenv("MERCADO_PUBLICO_TOKEN")
    if not ticket:
        print("MERCADO_PUBLICO_TOKEN no configurado")
        return 1
    if "--paginacion" in sys.argv:
        paginacion(ticket, dias=1)
        return 0
    if "--hasta" in sys.argv:
        # ¿publicado_hasta filtra, y en qué zona? Tramo de 1 h que terminó hace 3 h (UTC):
        # la fecha_publicacion viene en hora de Chile sin zona (sonda --orden).
        fin = datetime.now(timezone.utc) - timedelta(hours=3)
        ini = fin - timedelta(hours=1)
        f = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"tramo UTC {f(ini)} → {f(fin)}")
        p = {"estado": "publicada", "publicado_desde": f(ini), "publicado_hasta": f(fin), "tamano_pagina": 50}
        total, fechas, pagina = None, [], 1
        while total is None or pagina <= total:
            time.sleep(5)
            r = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params={**p, "numero_pagina": pagina}, timeout=TIMEOUT)
            if r.status_code != 200:
                print(f"pág {pagina}: HTTP {r.status_code} {r.text[:200]!r}")
                break
            pl = r.json().get("payload") or {}
            total = total or (pl.get("paginacion") or {}).get("total_paginas") or 0
            fechas += [(i.get("fechas") or {}).get("fecha_publicacion") for i in pl.get("items") or []]
            pagina += 1
        fechas = sorted(x for x in fechas if x)
        print(f"páginas={total} ítems={len(fechas)} mín={fechas[0] if fechas else None} máx={fechas[-1] if fechas else None}")
        return 0
    if "--orden" in sys.argv:
        # ¿En qué orden pagina el listado, con y sin ordenar_por? Fechas de publicación
        # de la primera y la última fila de la primera y la última página.
        desde = _desde(1)
        for nombre, extra in (("sin ordenar_por", {}), ("ordenar_por=FechaPublicacion", {"ordenar_por": "FechaPublicacion"})):
            base = {"estado": "publicada", "publicado_desde": desde, "tamano_pagina": 50, **extra}
            total = None
            for pagina in (1, None):
                time.sleep(5)
                p = {**base, "numero_pagina": pagina or total}
                r = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=p, timeout=TIMEOUT)
                if r.status_code != 200:
                    print(f"{nombre} pág {p['numero_pagina']}: HTTP {r.status_code}")
                    break
                pl = r.json().get("payload") or {}
                total = total or (pl.get("paginacion") or {}).get("total_paginas")
                it = pl.get("items") or []
                f = [(i.get("fechas") or {}) for i in it]
                print(f"{nombre} pág {p['numero_pagina']}/{total}: claves fechas={sorted(f[0]) if f else []}")
                print(f"   primera={f[0] if f else None}")
                print(f"   última ={f[-1] if f else None}")
        return 0
    if "--universo" in sys.argv:
        # Prueba del universo (diseño de selección, 02-nov §6.6 paso 2): todo el listado de
        # Compra Ágil publicado en las últimas 24 h, sin filtro, a universo.json (artefacto
        # del workflow). Mismos tramos de 6 h y espaciado que el radar.
        import json
        import time as _t

        from .sources import compra_agil as ca
        fin = datetime.now(timezone.utc)
        desde = fin - timedelta(hours=24)
        limite = _t.monotonic() + 40 * 60
        disponibles = ca.tickets()
        items, completo = {}, True
        tramo = desde
        while tramo < fin:
            hasta = min(tramo + ca.LISTADO_TRAMO, fin)
            b = ca._barrer_listado(disponibles, ca._api_fecha(tramo), limite,
                                   ca._api_fecha(hasta + timedelta(minutes=1)))
            ok = bool(b["total"]) and b["prefijo"] == b["total"] and not b["corte"]
            print(f"tramo {ca._iso(tramo)} → {ca._iso(hasta)}: {b['leidas']}/{b['total']} páginas, "
                  f"{len(b['items'])} ítems" + (f"; corte: {b['corte']}" if b["corte"] else ""), flush=True)
            completo = completo and ok
            for it in b["items"]:
                c = it.get("codigo")
                if c:
                    items[c] = {
                        "codigo": c, "titulo": it.get("nombre") or "",
                        "organismo": (it.get("institucion") or {}).get("organismo_comprador", ""),
                        "monto": (it.get("montos") or {}).get("monto_disponible_clp"),
                        "publicacion": (it.get("fechas") or {}).get("fecha_publicacion"),
                        "cierre": (it.get("fechas") or {}).get("fecha_cierre"),
                    }
            if "429" in b["corte"] or "sin otro ticket" in b["corte"]:
                break
            tramo = hasta
        Path = __import__("pathlib").Path
        Path("universo.json").write_text(json.dumps(
            {"desde": ca._iso(desde), "hasta": ca._iso(fin), "completo": completo, "items": list(items.values())},
            ensure_ascii=False), encoding="utf-8")
        print(f"universo.json: {len(items)} ítems únicos, completo={completo}")
        return 0
    if "--palabras" in sys.argv:
        # q busca cada palabra por separado (sonda 16-oct), así que una frase = unión de sus
        # palabras. Se prueba cada palabra distinta de los rotativos que nunca respondieron
        # (sin fecha en ca_ultima), 3 días como el radar, sin publicado_hasta (la sonda
        # --ventana dio 0 ítems con hasta, incluso para «encuesta»).
        import json
        from pathlib import Path

        from .config import COMPRA_AGIL_TERMINOS_DIARIOS
        from .sources.compra_agil import _api_fecha, terminos_rotativos
        ultima = json.loads(Path("data/state.json").read_text(encoding="utf-8")).get("ca_ultima") or {}
        vacias = {"de", "la", "el", "del", "los", "las", "y", "en", "e", "a", "para", "por", "con", "materia", "al"}
        muertos = [t for t in terminos_rotativos() if not ultima.get(t)]
        palabras = sorted({w for t in muertos for w in t.split() if w not in vacias} - set(COMPRA_AGIL_TERMINOS_DIARIOS))
        print(f"{len(muertos)} términos sin respuesta → {len(palabras)} palabras", flush=True)
        desde = _api_fecha(datetime.now(timezone.utc) - timedelta(days=3))
        limite = time.monotonic() + 44 * 60
        for w in palabras:
            if time.monotonic() > limite:
                print("presupuesto agotado", flush=True)
                break
            time.sleep(4)
            p = {"q": w, "estado": "publicada", "publicado_desde": desde, "tamano_pagina": 50, "numero_pagina": 1}
            t0 = time.monotonic()
            try:
                r = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=p, timeout=TIMEOUT)
            except requests.RequestException as e:
                print(f"PALABRA {w:20} | red | {time.monotonic() - t0:5.1f} s {type(e).__name__}", flush=True)
                continue
            extra = ""
            if r.status_code == 200:
                try:
                    pl = r.json().get("payload") or {}
                    extra = f"items={len(pl.get('items') or [])} total_paginas={(pl.get('paginacion') or {}).get('total_paginas')}"
                except ValueError:
                    extra = "JSON inválido"
            print(f"PALABRA {w:20} | HTTP {r.status_code} | {time.monotonic() - t0:5.1f} s | {extra}", flush=True)
            if r.status_code == 429:
                print("429: se detiene la sonda")
                break
        return 0
    if "--ventana" in sys.argv:
        # ¿El 504 de q depende del tamaño de la ventana? Términos rotativos que dieron
        # 504 en todas las corridas del 19-oct al 2-nov (nunca respondieron), con
        # ventanas cerradas de 3 d, 1 d, 6 h y 1 h; «encuesta» de control (responde a
        # diario). Fechas en hora de Chile, como las lee la API (sonda --hasta).
        from .sources.compra_agil import _api_fecha
        terminos = ["encuesta", "diseño web", "redes sociales", "marketing digital", "producción audiovisual",
                    "educación superior", "diseño gráfico", "construcción industrializada", "desarrollo web"]
        fin = datetime.now(timezone.utc)
        for termino in terminos:
            for nombre, horas in (("3 d", 72), ("1 d", 24), ("6 h", 6), ("1 h", 1)):
                time.sleep(5)
                p = {"q": termino, "estado": "publicada", "publicado_desde": _api_fecha(fin - timedelta(hours=horas)),
                     "publicado_hasta": _api_fecha(fin), "tamano_pagina": 50, "numero_pagina": 1}
                t0 = time.monotonic()
                try:
                    r = requests.get(COMPRA_AGIL_API_URL, headers={"ticket": ticket}, params=p, timeout=TIMEOUT)
                except requests.RequestException as e:
                    print(f"{termino:30} | {nombre:4} | error de red {time.monotonic() - t0:5.1f} s {type(e).__name__}")
                    continue
                dt = time.monotonic() - t0
                extra = ""
                if r.status_code == 200:
                    try:
                        pl = r.json().get("payload") or {}
                        extra = f"items={len(pl.get('items') or [])} total_paginas={(pl.get('paginacion') or {}).get('total_paginas')}"
                    except ValueError:
                        extra = "JSON inválido"
                print(f"{termino:30} | {nombre:4} | HTTP {r.status_code} | {dt:5.1f} s | {extra}", flush=True)
                if r.status_code == 429:
                    print("429: se detiene la sonda")
                    return 0
        return 0
    if "--radar" in sys.argv:
        # La búsqueda real del radar (listado + q) con el state del repo en memoria:
        # no envía correo ni escribe data/state.json.
        import json
        import logging
        from pathlib import Path

        from .sources.compra_agil import fetch_compra_agil

        logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
        state = json.loads(Path("data/state.json").read_text(encoding="utf-8"))
        matches, resumen = fetch_compra_agil(cursor=state.get("ca_cursor", 0), ultima=state.get("ca_ultima"),
                                             pausa=state.get("ca_pausa"))
        print(f"--- {len(matches)} matches; resumen sin ultima: "
              f"{ {k: v for k, v in resumen.items() if k != 'ultima'} }")
        for m in sorted(matches, key=lambda m: m.get("fuente", ""))[:400]:
            print(f"{m['codigo']:22} | {m.get('fuente', ''):35} | {', '.join(m['keywords_match'])[:40]:40} | {m['titulo'][:80]}")
        return 0
    if "--variantes" in sys.argv:
        semantica(ticket)
        for ronda in (1, 2):
            print(f"--- ronda {ronda} ({datetime.now(timezone.utc):%H:%M:%S} UTC)")
            for nombre, params in VARIANTES:
                _probar(ticket, nombre, params)
                time.sleep(3)
        return 0
    alternativas(ticket)
    return 0


if __name__ == "__main__":
    sys.exit(main())
