# =====================================================
# CAMBIOS EN data.py
# =====================================================

import random


# =====================================================
# DEPÓSITO
# =====================================================

deposito = "Deposito_Central"


# =====================================================
# VEHÍCULOS
# Capacidades más pequeñas para generar excedentes
# =====================================================

vehiculos = [

    {
        "id": 1,
        "peso_max": 250,
        "volumen_max": 150,
        "ruta": []
    },

    {
        "id": 2,
        "peso_max": 250,
        "volumen_max": 150,
        "ruta": []
    },

    {
        "id": 3,
        "peso_max": 300,
        "volumen_max": 180,
        "ruta": []
    },

    {
        "id": 4,
        "peso_max": 280,
        "volumen_max": 170,
        "ruta": []
    },

    {
        "id": 5,
        "peso_max": 220,
        "volumen_max": 130,
        "ruta": []
    },
]


# =====================================================
# CATÁLOGO DE PRODUCTOS
# Productos más pesados
# =====================================================

catalogo_productos = [

    {
        "id": 1,
        "nombre": "Laptop",
        "peso": 8,
        "volumen": 4
    },

    {
        "id": 2,
        "nombre": "Televisor",
        "peso": 20,
        "volumen": 10
    },

    {
        "id": 3,
        "nombre": "Celular",
        "peso": 3,
        "volumen": 2
    },

    {
        "id": 4,
        "nombre": "Microondas",
        "peso": 25,
        "volumen": 12
    },

    {
        "id": 5,
        "nombre": "Nevera",
        "peso": 50,
        "volumen": 25
    },
]


# =====================================================
# CLIENTES ALEATORIOS
# =====================================================

clientes = []

for i in range(1, 51):

    cantidad_productos = random.randint(1, 4)

    productos_cliente = []

    peso_total = 0
    volumen_total = 0

    for _ in range(cantidad_productos):

        producto = random.choice(
            catalogo_productos
        )

        productos_cliente.append(producto)

        peso_total += producto["peso"]

        volumen_total += producto["volumen"]

    clientes.append({

        "id": i,

        "nombre": f"Cliente{i}",

        "productos": productos_cliente,

        "peso_total": peso_total,

        "volumen_total": volumen_total

    })