from grafo import grafo
from data import vehiculos, deposito
import networkx as nx
# CREAR GRAFO NETWORKX

G = nx.Graph()

for origen in grafo:
    for destino in grafo[origen]:
        km = grafo[origen][destino]["km"]
        G.add_edge(origen, destino, km=km)
        
# LÍMITE DE BACKTRACKING
LIMITE_CLIENTES = 8

# BACKTRACKING RECURSIVO


def backtracking(
    actual,
    clientes_restantes,
    ruta_actual,
    distancia_actual,
    mejor
):
    # CASO BASE: ya visitamos todos los clientes
    if len(clientes_restantes) == 0:

        try:
            camino_regreso = nx.shortest_path(
                G, source=actual, target=deposito, weight="km"
            )
            distancia_regreso = nx.shortest_path_length(
                G, source=actual, target=deposito, weight="km"
            )

            ruta_final     = ruta_actual + camino_regreso[1:]
            distancia_final = distancia_actual + distancia_regreso

            # guardar si es mejor que la actual
            if distancia_final < mejor["distancia"]:
                mejor["distancia"] = distancia_final
                mejor["ruta"]      = ruta_final

        except nx.NetworkXNoPath:
            pass

        return

    # PODA: si ya superamos la mejor distancia conocida, no seguir 
    if distancia_actual >= mejor["distancia"]:
        return

    # PROBAR CADA CLIENTE RESTANTE COMO SIGUIENTE DESTINO 
    for cliente in clientes_restantes:

        try:
            camino = nx.shortest_path(
                G, source=actual, target=cliente, weight="km"
            )
            distancia_camino = nx.shortest_path_length(
                G, source=actual, target=cliente, weight="km"
            )

            nuevos_restantes = [c for c in clientes_restantes if c != cliente]

            # llamada recursiva
            backtracking(
                cliente,
                nuevos_restantes,
                ruta_actual + camino[1:],
                distancia_actual + distancia_camino,
                mejor
            )

        except nx.NetworkXNoPath:
            continue

def construir_rutas_backtracking():


    for vehiculo in vehiculos:

        if "clientes" not in vehiculo or not vehiculo["clientes"]:
            vehiculo["ruta_backtracking"]    = []
            vehiculo["distancia_backtracking"] = 0
            continue

        clientes = [c["nombre"] for c in vehiculo["clientes"]]

        # FALLBACK VORAZ si hay demasiados clientes 
        if len(clientes) > LIMITE_CLIENTES:
            print(
                f"  [!] Vehículo {vehiculo['id']} tiene {len(clientes)} clientes. "
                f"Se usa ruta voraz (límite backtracking = {LIMITE_CLIENTES})."
            )
            vehiculo["ruta_backtracking"]    = vehiculo.get("ruta", [])
            vehiculo["distancia_backtracking"] = _calcular_distancia_ruta(vehiculo["ruta_backtracking"])
            continue

        mejor = {
            "ruta":      [],
            "distancia": float("inf")
        }

        # iniciar backtracking desde el depósito
        backtracking(
            deposito,
            clientes,
            [deposito],
            0,
            mejor
        )

        vehiculo["ruta_backtracking"]    = mejor["ruta"]
        vehiculo["distancia_backtracking"] = mejor["distancia"]




def _calcular_distancia_ruta(ruta):
    total = 0
    for i in range(len(ruta) - 1):
        try:
            total += nx.shortest_path_length(
                G, source=ruta[i], target=ruta[i + 1], weight="km"
            )
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            pass
    return total
