cache_rutas = {}

_hits   = 0  # veces que se reutilizó del caché
_misses = 0  # veces que se calculó por primera vez


def guardar_ruta(inicio, destino, camino, costo):

    global _misses
    _misses += 1

    clave = (inicio, destino)

    cache_rutas[clave] = {
        "camino": camino,
        "costo": costo
    }

    # guardar también la inversa (el grafo no es dirigido)
    clave_inv = (destino, inicio)
    if clave_inv not in cache_rutas:
        cache_rutas[clave_inv] = {
            "camino": list(reversed(camino)),
            "costo": costo
        }
def obtener_ruta(inicio, destino):

    global _hits

    clave = (inicio, destino)

    if clave in cache_rutas:
        _hits += 1
        return cache_rutas[clave]

    return None
# ESTADÍSTICAS DEL CACHÉ

def estadisticas():

    total = _hits + _misses

    if total == 0:
        return "  Caché: sin consultas aún."

    pct = round((_hits / total) * 100, 1)

    return (
        f"  Caché de rutas (programación dinámica):\n"
        f"    Rutas guardadas     : {len(cache_rutas)}\n"
        f"    Consultas totales   : {total}\n"
        f"    Reutilizadas (hits) : {_hits} ({pct}%)\n"
        f"    Calculadas nuevas   : {_misses}"
    )