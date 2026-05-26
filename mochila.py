from data import clientes, vehiculos


# =====================================================
# COPIA Y ORDEN DE CLIENTES
# =====================================================

# primero los más grandes para mejor distribución
clientes_disponibles = sorted(
    clientes,
    key=lambda c: c["peso_total"] + c["volumen_total"],
    reverse=True
)


# =====================================================
# ASIGNACIÓN MOCHILA
# =====================================================

def asignar_clientes_a_vehiculos():
    """
    Algoritmo mochila simple:
    Para cada cliente (ordenados de mayor a menor peso+volumen),
    busca el vehículo donde quepa con menor porcentaje de llenado.
    Si no cabe en ninguno, lo reporta como no asignado.
    """

    # reiniciar vehículos
    for v in vehiculos:
        v["clientes"]    = []
        v["peso_usado"]  = 0
        v["volumen_usado"] = 0

    clientes_no_asignados = []

    for cliente in clientes_disponibles:

        mejor_vehiculo = None
        mejor_costo    = float("inf")

        for v in vehiculos:

            nuevo_peso    = v["peso_usado"]    + cliente["peso_total"]
            nuevo_volumen = v["volumen_usado"] + cliente["volumen_total"]

            # si no cabe, ignorar
            if nuevo_peso > v["peso_max"] or nuevo_volumen > v["volumen_max"]:
                continue

            # heurística simple: qué tan lleno quedaría
            costo = (
                (nuevo_peso    / v["peso_max"]) +
                (nuevo_volumen / v["volumen_max"])
            )

            if costo < mejor_costo:
                mejor_costo    = costo
                mejor_vehiculo = v

        if mejor_vehiculo is not None:
            mejor_vehiculo["clientes"].append(cliente)
            mejor_vehiculo["peso_usado"]   += cliente["peso_total"]
            mejor_vehiculo["volumen_usado"] += cliente["volumen_total"]
        else:
            clientes_no_asignados.append(cliente)
            print(f"  [!] Cliente {cliente['nombre']} no pudo ser asignado")

    return clientes_no_asignados


# =====================================================
# DEBUG (solo si se ejecuta directamente)
# =====================================================

if __name__ == "__main__":

    no_asignados = asignar_clientes_a_vehiculos()

    for v in vehiculos:
        print(f"\nVehículo {v['id']}")
        print(f"  Clientes    : {len(v['clientes'])}")
        print(f"  Peso usado  : {v['peso_usado']}")
        print(f"  Volumen usado: {v['volumen_usado']}")

    if no_asignados:
        print(f"\nNo asignados: {[c['nombre'] for c in no_asignados]}")