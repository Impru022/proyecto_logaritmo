def asignar_prioridades(clientes):

    for cliente in clientes:

        if (
            cliente["peso_total"] >= 40
            or
            cliente["volumen_total"] >= 25
        ):

            cliente["prioridad"] = "alta"

        else:

            cliente["prioridad"] = "normal"

    # ordenar: alta primero, luego normal
    alta   = [c for c in clientes if c["prioridad"] == "alta"]
    normal = [c for c in clientes if c["prioridad"] == "normal"]

    return alta + normal