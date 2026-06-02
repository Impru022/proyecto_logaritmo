from data import vehiculos, deposito
from voraz import buscar_camino_optimo

LIMITE_CLIENTES = 8




def _backtracking(actual, clientes_restantes, ruta_actual, costo_actual, mejor):
    # CASO BASE: todos los clientes fueron visitados
    if not clientes_restantes:
        camino_regreso, costo_regreso = buscar_camino_optimo(actual, deposito)

        if camino_regreso is None:
            return

        costo_total = costo_actual + costo_regreso
        ruta_final  = ruta_actual + camino_regreso[1:]

        if costo_total < mejor["costo"]:
            mejor["costo"] = costo_total
            mejor["ruta"]  = ruta_final

        return

    # PODA: rama ya más cara que la mejor solución conocida
    if costo_actual >= mejor["costo"]:
        return

    # EXPLORAR cada cliente restante como próximo destino
    for cliente in clientes_restantes:
        camino, costo_tramo = buscar_camino_optimo(actual, cliente)

        if camino is None:
            continue

        nuevos_restantes = [c for c in clientes_restantes if c != cliente]

        _backtracking(
            cliente,
            nuevos_restantes,
            ruta_actual + camino[1:],
            costo_actual + costo_tramo,
            mejor
        )




def _ruta_nvoraz(clientes):
    no_visitados = list(clientes)
    ruta         = [deposito]
    costo_total  = 0
    actual       = deposito

    while no_visitados:
        mejor_cliente = None
        mejor_camino  = None
        mejor_costo   = float("inf")

        for cliente in no_visitados:
            camino, costo = buscar_camino_optimo(actual, cliente)
            if camino is not None and costo < mejor_costo:
                mejor_costo   = costo
                mejor_cliente = cliente
                mejor_camino  = camino

        if mejor_cliente is None:
            break

        ruta        += mejor_camino[1:]
        costo_total += mejor_costo
        no_visitados.remove(mejor_cliente)
        actual = mejor_cliente

    # Regreso al depósito
    camino_regreso, costo_regreso = buscar_camino_optimo(actual, deposito)
    if camino_regreso:
        ruta        += camino_regreso[1:]
        costo_total += costo_regreso

    return ruta, costo_total


def construir_rutas_backtracking():

    for vehiculo in vehiculos:

        if "clientes" not in vehiculo or not vehiculo["clientes"]:
            vehiculo["ruta_backtracking"]      = []
            vehiculo["distancia_backtracking"] = 0
            continue

        clientes = [c["nombre"] for c in vehiculo["clientes"]]

        # ── Fallback si supera el límite ──────────────────────────
        if len(clientes) > LIMITE_CLIENTES:
            print(
                f"  [!] Vehículo {vehiculo['id']} tiene {len(clientes)} clientes "
                f"(límite backtracking = {LIMITE_CLIENTES}). "
                f"Se aplica voraz."
            )
            ruta, costo = _ruta_nvoraz(clientes)
            vehiculo["ruta_backtracking"]      = ruta
            vehiculo["distancia_backtracking"] = costo
            continue

        mejor = {
            "ruta":  [],
            "costo": float("inf")
        }

        _backtracking(
            actual             = deposito,
            clientes_restantes = clientes,
            ruta_actual        = [deposito],
            costo_actual       = 0,
            mejor              = mejor
        )

        vehiculo["ruta_backtracking"]      = mejor["ruta"]
        vehiculo["distancia_backtracking"] = mejor["costo"]
