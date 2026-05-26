from data import clientes, deposito
import random

random.seed(42)

# AVENIDAS PRINCIPALES

avenidas = [
    "AV_NORTE",
    "AV_SUR",
    "AV_CENTRO",
    "AV_OCCIDENTE"
]
# REGIONES
regiones = {
    "NORTE": [],
    "SUR": [],
    "CENTRO": [],
    "OCCIDENTE": []
}

# repartir clientes aleatoriamente
for cliente in clientes:

    region = random.choice(list(regiones.keys()))

    regiones[region].append(cliente["nombre"])

# NODOS TOTALES
nodos = [deposito] + avenidas

for lista in regiones.values():
    nodos.extend(lista)
# CREAR GRAFO

grafo = {}

for nodo in nodos:
    grafo[nodo] = {}

# CONECTAR AVENIDAS ENTRE SI

for i in range(len(avenidas)):

    for j in range(i + 1, len(avenidas)):

        a = avenidas[i]
        b = avenidas[j]

        km    = random.randint(10, 30)
        peso  = random.randint(1, 5)  # 1=fluido, 5=pésimo estado/tráfico

        grafo[a][b] = {
            "km": km,
            "peso": peso
        }

        grafo[b][a] = {
            "km": km,
            "peso": peso
        }


# CONECTAR CLIENTES A SU AVENIDA
# (OBLIGATORIO)


for region, lista_clientes in regiones.items():

    avenida = f"AV_{region}"

    for cliente in lista_clientes:

        km   = random.randint(5, 15)
        peso = random.randint(1, 3)  # calles locales: menos tráfico que avenidas

        # conexión obligatoria a la avenida
        grafo[cliente][avenida] = {
            "km": km,
            "peso": peso
        }

        grafo[avenida][cliente] = {
            "km": km,
            "peso": peso
        }

# CONEXIONES INTERNAS ENTRE CLIENTES

for lista_clientes in regiones.values():

    for cliente in lista_clientes:

        posibles = [
            c for c in lista_clientes
            if c != cliente
        ]

        cantidad = random.randint(2, 3)

        conexiones = random.sample(
            posibles,
            min(cantidad, len(posibles))
        )

        for destino in conexiones:

            km   = random.randint(3, 20)
            peso = random.randint(1, 5)  # conexiones internas: pueden estar en mal estado

            grafo[cliente][destino] = {
                "km": km,
                "peso": peso
            }

            grafo[destino][cliente] = {
                "km": km,
                "peso": peso
            }

# DEPÓSITO CENTRAL


for avenida in avenidas:

    km   = random.randint(5, 15)
    peso = random.randint(1, 3)  # salida del depósito: vías principales

    grafo[deposito][avenida] = {
        "km": km,
        "peso": peso
    }

    grafo[avenida][deposito] = {
        "km": km,
        "peso": peso
    }