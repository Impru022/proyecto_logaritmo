from grafo import grafo
from data import vehiculos, deposito
from dinamica import obtener_ruta, guardar_ruta
import networkx as nx
 
G = None
 
#Construye el grafo networkx con costo = km * peso. Lo guarda en G para no reconstruirlo cada vez.
def _obtener_grafo_nx():
    global G
    if G is not None:
        return G
 
    G = nx.Graph()
 
    for origen in grafo:
        for destino, datos in grafo[origen].items():
            costo = datos["km"] * datos["peso"]
            G.add_edge(
                origen,
                destino,
                costo=costo,
                km=datos["km"],
                peso=datos["peso"]
            )
 
    return G
 
def buscar_camino_optimo(inicio, destino):
    en_cache = obtener_ruta(inicio, destino)
 
    if en_cache is not None:
        return en_cache["camino"], en_cache["costo"]
# CALCULAR DIJKSTRA
    try:
 
        grafo_nx = _obtener_grafo_nx()
 
        camino = nx.shortest_path(
            grafo_nx,
            source=inicio,
            target=destino,
            weight="costo"
        )
 
        costo = nx.shortest_path_length(
            grafo_nx,
            source=inicio,
            target=destino,
            weight="costo"
        )
 
        guardar_ruta(inicio, destino, camino, costo)
 
        return camino, costo
 
    except (nx.NetworkXNoPath, nx.NodeNotFound):
 
        return None, float("inf")
 
 
# ALGORITMO VORAZ
def construir_rutas_voraz():
    for vehiculo in vehiculos:
        if (
            "clientes" not in vehiculo
            or not vehiculo["clientes"]
        ):
            vehiculo["ruta"]       = []
            vehiculo["costo_ruta"] = 0
            continue
        no_visitados = [c["nombre"] for c in vehiculo["clientes"]]
        ruta        = [deposito]
        costo_total = 0
        actual      = deposito
        while no_visitados:
 
            mejor_cliente = None
            mejor_camino  = None
            mejor_costo   = float("inf")
            # CLIENTE MÁS BARATO (menor km * tráfico)
            for cliente in no_visitados:
                camino, costo = buscar_camino_optimo(actual, cliente)
 
                if camino is None:
                    continue
 
                if costo < mejor_costo:
                    mejor_costo   = costo
                    mejor_cliente = cliente
                    mejor_camino  = camino
 
            if mejor_cliente is None:
                break
 
            # AGREGAR CAMINO A LA RUTA
 
            for nodo in mejor_camino[1:]:
                ruta.append(nodo)
 
            costo_total += mejor_costo
            no_visitados.remove(mejor_cliente)
            actual = mejor_cliente
 
        # REGRESAR AL DEPÓSITO
 
        camino_regreso, costo_regreso = buscar_camino_optimo(actual, deposito)
 
        if camino_regreso:
            for nodo in camino_regreso[1:]:
                ruta.append(nodo)
            costo_total += costo_regreso
 
        vehiculo["ruta"]       = ruta
        vehiculo["costo_ruta"] = costo_total