from grafo import grafo
from dinamica import obtener_ruta, guardar_ruta
import networkx as nx
 
 
_G = None
 
 
def _obtener_grafo_nx():
    
    global _G
    if _G is not None:
        return _G
 
    _G = nx.Graph()
 
    for origen in grafo:
        for destino, datos in grafo[origen].items():
            costo = datos["km"] * datos["peso"]
            _G.add_edge(
                origen,
                destino,
                costo=costo,
                km=datos["km"],
                peso=datos["peso"]
            )
 
    return _G
 
 
def buscar_camino_optimo(inicio, destino):
    # 1. Consultar caché (programación dinámica)
    en_cache = obtener_ruta(inicio, destino)
    if en_cache is not None:
        return en_cache["camino"], en_cache["costo"]
 
    # 2. Calcular con Dijkstra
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
 
        # 3. Guardar en caché para futuras consultas
        guardar_ruta(inicio, destino, camino, costo)
 
        return camino, costo
 
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None, float("inf")
