from data import clientes, vehiculos

clientes_disponibles = clientes


def asignar_clientes_a_vehiculos():

    # reiniciar vehículos
    for v in vehiculos:
        v["clientes"] = []
        v["peso_usado"] = 0
        v["volumen_usado"] = 0

    clientes_no_asignados = []

    for cliente in clientes_disponibles:

        mejores_opciones = []

        # evaluar TODOS los vehículos
        for v in vehiculos:

            nuevo_peso = v["peso_usado"] + cliente["peso_total"]
            nuevo_volumen = v["volumen_usado"] + cliente["volumen_total"]

            # si no cabe, ignorar
            if nuevo_peso > v["peso_max"] or nuevo_volumen > v["volumen_max"]:
                continue

            # qué tan lleno quedaría
            costo = (
                (nuevo_peso / v["peso_max"]) +
                (nuevo_volumen / v["volumen_max"])
            )

            mejores_opciones.append((costo, v, nuevo_peso, nuevo_volumen))

        # si no hay opciones
        if not mejores_opciones:
            clientes_no_asignados.append(cliente)
            print(f"[!] Cliente {cliente['nombre']} no pudo ser asignado")
            continue
       #elige la mejor opcion
        mejores_opciones.sort(key=lambda x: x[0])
        _, mejor_vehiculo, nuevo_peso, nuevo_volumen = mejores_opciones[0]

        # asignar
        mejor_vehiculo["clientes"].append(cliente)
        mejor_vehiculo["peso_usado"] = nuevo_peso
        mejor_vehiculo["volumen_usado"] = nuevo_volumen

    return clientes_no_asignados

