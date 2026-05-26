import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
 
from data import clientes, vehiculos, catalogo_productos
from grafo import grafo, nodos, regiones, avenidas, deposito
from prioridades import asignar_prioridades
from mochila import asignar_clientes_a_vehiculos
from voraz import construir_rutas_voraz
from backtracking import construir_rutas_backtracking
from dinamica import estadisticas

# FUNCIONES AUXILIARES
 
def reiniciar_vehiculos():
    for v in vehiculos:
        v["clientes"]              = []
        v["peso_usado"]            = 0
        v["volumen_usado"]         = 0
        v["ruta"]                  = []
        v["ruta_backtracking"]     = []
        v["distancia_backtracking"] = 0
        v["costo_ruta"]            = 0
 
def construir_grafo_nx():
    G = nx.Graph()
    for origen in grafo:
        for destino, datos in grafo[origen].items():
            G.add_edge(
                origen, destino,
                km=datos["km"],
                peso=datos["peso"],
                costo=datos["km"] * datos["peso"]
            )
    return G
 
 
def visualizar_viaje(G, pos, viaje_num, todos_clientes_viaje):
    colores_vehiculos = ["red", "blue", "green", "purple", "brown"]
    leyenda = []
 
    plt.figure(figsize=(16, 11))
    plt.title(
        f"VRP - Viaje {viaje_num} | Logística Urbana",
        fontsize=14, fontweight="bold"
    )
 
    # aristas base
    nx.draw_networkx_edges(G, pos, width=1.2, edge_color="#cccccc", alpha=0.5)
 
    # nodos por tipo 
    clientes_alta   = [c["nombre"] for c in todos_clientes_viaje if c["prioridad"] == "alta"]
    clientes_normal = [c["nombre"] for c in todos_clientes_viaje if c["prioridad"] == "normal"]
 
    nx.draw_networkx_nodes(G, pos, nodelist=["Deposito_Central"],
                           node_color="#27ae60", node_size=1800,
                           edgecolors="black", linewidths=2)
 
    nx.draw_networkx_nodes(G, pos, nodelist=list(avenidas),
                           node_color="#e67e22", node_size=1000,
                           edgecolors="black", linewidths=1.5)
 
    if clientes_alta:
        nx.draw_networkx_nodes(G, pos, nodelist=clientes_alta,
                               node_color="#e74c3c", node_size=800,
                               edgecolors="black", linewidths=1)
 
    if clientes_normal:
        nx.draw_networkx_nodes(G, pos, nodelist=clientes_normal,
                               node_color="#3498db", node_size=800,
                               edgecolors="black", linewidths=1)
 
    nx.draw_networkx_labels(G, pos, font_size=7,
                            font_weight="bold", font_color="white")
 
    #rutas de cada vehículo
    for i, vehiculo in enumerate(vehiculos):
 
        ruta = vehiculo.get("ruta_backtracking", [])
        if not ruta:
            ruta = vehiculo.get("ruta", [])
        if not ruta:
            continue
 
        color = colores_vehiculos[i % len(colores_vehiculos)]
        n_cli = len(vehiculo.get("clientes", []))
 
        leyenda.append(
            mpatches.Patch(color=color, label=f"Vehículo {vehiculo['id']} ({n_cli} clientes)")
        )
 
        aristas_ruta = [
            (ruta[j], ruta[j + 1])
            for j in range(len(ruta) - 1)
            if G.has_edge(ruta[j], ruta[j + 1])
        ]
 
        if aristas_ruta:
            nx.draw_networkx_edges(
                G, pos,
                edgelist=aristas_ruta,
                width=3.5,
                edge_color=color,
                alpha=0.85
            )
    leyenda_nodos = [
        mpatches.Patch(color="#27ae60", label="Depósito Central"),
        mpatches.Patch(color="#e67e22", label="Avenida"),
        mpatches.Patch(color="#e74c3c", label="Cliente prioridad ALTA"),
        mpatches.Patch(color="#3498db", label="Cliente prioridad normal"),
    ]
 
    plt.legend(handles=leyenda_nodos + leyenda, loc="upper right",
               fontsize=8, framealpha=0.85)
    plt.axis("off")
    plt.tight_layout()
    plt.show()
 
print("=" * 60)
print("  SISTEMA DE LOGÍSTICA URBANA - VRP")
print("=" * 60)
print(f"  Total clientes : {len(clientes)}")
print(f"  Total vehículos: {len(vehiculos)}")
print(f"  Productos      : {len(catalogo_productos)}")
print("=" * 60)
 
#Asignar prioridades una sola vez al inicio
print("\n  Asignando prioridades a clientes...")
clientes_ordenados = asignar_prioridades(clientes)
 
for c in clientes_ordenados:
    tag = "[ALTA  ]" if c["prioridad"] == "alta" else "[normal]"
    print(f"    {tag} {c['nombre']:10} | peso: {c['peso_total']:3} kg | vol: {c['volumen_total']:3}")
 
# Construir grafo networkx y posiciones (se reutilizan en todos los viajes) 
G   = construir_grafo_nx()
pos = nx.kamada_kawai_layout(G)
 
# Variables de control de viajes 
pendientes      = list(clientes_ordenados)   # empieza con todos
viaje_num       = 0
historial_viajes = []   # guarda resumen de cada viaje
 
while pendientes:
 
    viaje_num += 1
    print(f"\n{'=' * 60}")
    print(f"  VIAJE {viaje_num}")
    print(f"  Clientes pendientes: {len(pendientes)}")
    print(f"{'=' * 60}")
 
    #Limpiar vehículos para este viaje
    reiniciar_vehiculos()
 
    # ── Mochila: asignar pendientes a vehículos (prioridad alta primero) 
    import mochila as mod_mochila
    mod_mochila.clientes_disponibles = sorted(
        pendientes,
        key=lambda c: (0 if c["prioridad"] == "alta" else 1, -(c["peso_total"] + c["volumen_total"]))
    )
 
    print(f"\n  [1] Mochila — asignando clientes a vehículos...")
    no_asignados = asignar_clientes_a_vehiculos()
 
    for v in vehiculos:
        if v["clientes"]:
            print(f"      Vehículo {v['id']}: {len(v['clientes'])} clientes | "
                  f"peso {v['peso_usado']}/{v['peso_max']} kg | "
                  f"vol {v['volumen_usado']}/{v['volumen_max']}")
 
    #  Voraz 
    print(f"\n  [2] Voraz — construyendo rutas por menor costo (km × tráfico)...")
    construir_rutas_voraz()
 
    # Backtracking 
    print(f"\n  [3] Backtracking — buscando mejor orden de visita...")
    construir_rutas_backtracking()
 
    # Resumen del viaje 
    print(f"\n  Resultados viaje {viaje_num}:")
    print(f"  {'─' * 55}")
 
    clientes_atendidos_viaje = []
 
    for v in vehiculos:
        if not v.get("clientes"):
            continue
 
        ruta_bt  = v.get("ruta_backtracking", [])
        ruta_v   = v.get("ruta", [])
        dist_bt  = v.get("distancia_backtracking", 0)
        costo_v  = v.get("costo_ruta", 0)
 
        print(f"\n  Vehículo {v['id']}")
        print(f"    Clientes     : {len(v['clientes'])}")
        print(f"    Peso usado   : {v['peso_usado']}/{v['peso_max']} kg")
        print(f"    Volumen usado: {v['volumen_usado']}/{v['volumen_max']}")
        print(f"    Ruta voraz   (costo {costo_v}): {' -> '.join(ruta_v) if ruta_v else '(sin ruta)'}")
        print(f"    Ruta backtr  (dist  {dist_bt} km): {' -> '.join(ruta_bt) if ruta_bt else '(sin ruta)'}")
 
        clientes_atendidos_viaje.extend(v["clientes"])
 
    # guardar resumen del viaje
    historial_viajes.append({
        "viaje":     viaje_num,
        "atendidos": len(clientes_atendidos_viaje),
        "pendientes_antes": len(pendientes)
    })
 
    # Visualizar este viaje
    visualizar_viaje(G, pos, viaje_num, pendientes)
 
    # Actualizar pendientes: solo los que NO fueron asignados 
    nombres_atendidos = {c["nombre"] for c in clientes_atendidos_viaje}
    pendientes = [c for c in pendientes if c["nombre"] not in nombres_atendidos]
 
    if pendientes:
        print(f"\n  → Quedan {len(pendientes)} cliente(s) para el viaje {viaje_num + 1}:")
        for c in pendientes:
            print(f"      {c['nombre']} | {c['peso_total']} kg")
    else:
        print(f"\n  ✓ Todos los clientes fueron atendidos en el viaje {viaje_num}.")
 
# RESUMEN FINAL
 
print(f"\n{'=' * 60}")
print("  RESUMEN FINAL DEL SISTEMA")
print(f"{'=' * 60}")
print(f"  Total de viajes realizados : {viaje_num}")
print(f"  Total de clientes atendidos: {len(clientes)}")
 
print(f"\n  Detalle por viaje:")
for h in historial_viajes:
    print(f"    Viaje {h['viaje']}: {h['atendidos']} clientes atendidos "
          f"de {h['pendientes_antes']} pendientes")
 
print(f"\n{estadisticas()}")
print("=" * 60)
