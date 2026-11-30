from pymongo import MongoClient
from bson.decimal128 import Decimal128
from bson import ObjectId
from decimal import Decimal
from datetime import date, timedelta, datetime

cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["importadora_videojuegos"]

juegos_nuevos = [
    {"nombre": "Minecraft", "plataforma": "PlayStation 4", "genero": "Aventura", "anioLanzamiento": 2014, "epoca": "Actual", "condicion": "Nuevo", "precio": 45000, "stock": 8},
    {"nombre": "Gran Turismo 4", "plataforma": "PlayStation 2", "genero": "Carreras", "anioLanzamiento": 2004, "epoca": "Retro", "condicion": "Usado", "precio": 28000, "stock": 3},
    {"nombre": "Metal Gear", "plataforma": "NES", "genero": "Accion", "anioLanzamiento": 1987, "epoca": "Retro", "condicion": "Usado", "precio": 60000, "stock": 1},
    {"nombre": "Cult of the Lamb", "plataforma": "Nintendo Switch", "genero": "Simulacion", "anioLanzamiento": 2022, "epoca": "Actual", "condicion": "Nuevo", "precio": 40000, "stock": 5},
    {"nombre": "Metal Gear Solid 4", "plataforma": "PlayStation 3", "genero": "Accion", "anioLanzamiento": 2008, "epoca": "Retro", "condicion": "Usado", "precio": 30000, "stock": 5},
    {"nombre": "Metal Gear Solid V: Ground Zeroes", "plataforma": "PlayStation 4", "genero": "Accion", "anioLanzamiento": 2014, "epoca": "Actual", "condicion": "Nuevo", "precio": 40000, "stock": 2},
    {"nombre": "GTA San Andreas", "plataforma": "PlayStation 2", "genero": "Accion", "anioLanzamiento": 2004, "epoca": "Retro", "condicion": "Usado", "precio": 35000, "stock": 2},
    {"nombre": "Hogwarts Legacy", "plataforma": "PlayStation 5", "genero": "Aventura", "anioLanzamiento": 2023, "epoca": "Actual", "condicion": "Nuevo", "precio": 75000, "stock": 7},
    {"nombre": "Red Dead Redemption 2", "plataforma": "PlayStation 4", "genero": "Accion", "anioLanzamiento": 2018, "epoca": "Actual", "condicion": "Nuevo", "precio": 60000, "stock": 5},
    {"nombre": "The Witcher 3", "plataforma": "PlayStation 4", "genero": "RPG", "anioLanzamiento": 2015, "epoca": "Actual", "condicion": "Nuevo", "precio": 52000, "stock": 4},
    {"nombre": "Bully", "plataforma": "PlayStation 2", "genero": "Aventura", "anioLanzamiento": 2006, "epoca": "Retro", "condicion": "Usado", "precio": 45000, "stock": 1},
    {"nombre": "Metal Gear Solid 2: Substance", "plataforma": "Xbox", "genero": "Accion", "anioLanzamiento": 2002, "epoca": "Retro", "condicion": "Usado", "precio": 35000, "stock": 1},
    {"nombre": "The Elder Scrolls V: Skyrim", "plataforma": "Xbox 360", "genero": "RPG", "anioLanzamiento": 2011, "epoca": "Actual", "condicion": "Usado", "precio": 50000, "stock": 3},
    {"nombre": "The Elder Scrolls IV: Oblivion Remastered", "plataforma": "PlayStation 5", "genero": "RPG", "anioLanzamiento": 2025, "epoca": "Actual", "condicion": "Nuevo", "precio": 55000, "stock": 4},
    {"nombre": "Silent Hill", "plataforma": "PlayStation 1", "genero": "Terror", "anioLanzamiento": 1999, "epoca": "Retro", "condicion": "Usado", "precio": 100000, "stock": 1},
    {"nombre": "Fallout 3", "plataforma": "Xbox 360", "genero": "RPG", "anioLanzamiento": 2008, "epoca": "Retro", "condicion": "Usado", "precio": 40000, "stock": 3},
    {"nombre": "Death Stranding 2", "plataforma": "PlayStation 5", "genero": "Aventura", "anioLanzamiento": 2025, "epoca": "Actual", "condicion": "Nuevo", "precio": 60000, "stock": 6},
    {"nombre": "Star Wars Battlefront II", "plataforma": "PlayStation 4", "genero": "Accion", "anioLanzamiento": 2017, "epoca": "Actual", "condicion": "Nuevo", "precio": 30000, "stock": 4},
    {"nombre": "Battlefield 3", "plataforma": "Xbox 360", "genero": "Accion", "anioLanzamiento": 2011, "epoca": "Actual", "condicion": "Usado", "precio": 25000, "stock": 1},
    {"nombre": "Resident Evil Requiem", "plataforma": "PlayStation 5", "genero": "Survival Horror", "anioLanzamiento": 2026, "epoca": "Actual", "condicion": "Nuevo", "precio": 70000, "stock": 6},
    {"nombre": "GTA V", "plataforma": "PlayStation 3", "genero": "Accion", "anioLanzamiento": 2013, "epoca": "Actual", "condicion": "Usado", "precio": 25000, "stock": 3},
    {"nombre": "Hugo: Black Diamond Fever", "plataforma": "PlayStation 1", "genero": "Aventura", "anioLanzamiento": 2002, "epoca": "Retro", "condicion": "Usado", "precio": 22000, "stock": 2},
    {"nombre": "Portal Companion Collection", "plataforma": "Nintendo Switch", "genero": "Puzzles", "anioLanzamiento": 2022, "epoca": "Actual", "condicion": "Nuevo", "precio": 50000, "stock": 4},
    {"nombre": "GTA III", "plataforma": "PlayStation 2", "genero": "Accion", "anioLanzamiento": 2001, "epoca": "Retro", "condicion": "Usado", "precio": 25000, "stock": 2},
    {"nombre": "Oddworld: Abe's Oddysee", "plataforma": "PlayStation 1", "genero": "Plataformas", "anioLanzamiento": 1997, "epoca": "Retro", "condicion": "Usado", "precio": 32000, "stock": 2},
    {"nombre": "Stray", "plataforma": "PlayStation 5", "genero": "Aventura", "anioLanzamiento": 2022, "epoca": "Actual", "condicion": "Nuevo", "precio": 60000, "stock": 3},
    {"nombre": "Inside", "plataforma": "Nintendo Switch", "genero": "Plataformas", "anioLanzamiento": 2018, "epoca": "Actual", "condicion": "Nuevo", "precio": 35000, "stock": 3},
    {"nombre": "Doom", "plataforma": "Nintendo Switch", "genero": "Accion", "anioLanzamiento": 2016, "epoca": "Actual", "condicion": "Nuevo", "precio": 45000, "stock": 4},
    {"nombre": "Policenauts", "plataforma": "PlayStation 1", "genero": "Aventura", "anioLanzamiento": 1996, "epoca": "Retro", "condicion": "Usado", "precio": 42000, "stock": 1},
    {"nombre": "Metal Gear Solid", "plataforma": "PlayStation 1", "genero": "Accion", "anioLanzamiento": 1998, "epoca": "Retro", "condicion": "Usado", "precio": 45000, "stock": 2},
    {"nombre": "Metal Gear V: The Phantom Pain", "plataforma": "PlayStation 4", "genero": "Accion", "anioLanzamiento": 2015, "epoca": "Actual", "condicion": "Nuevo", "precio": 48000, "stock": 3}
]

for juego in juegos_nuevos:
    juego["precio"] = Decimal128(str(juego["precio"]))

juegos_existentes = {
    (juego["nombre"], juego["plataforma"], juego["condicion"])
    for juego in db.videojuegos.find(
        {},
        {"nombre": 1, "plataforma": 1, "condicion": 1} 
    )
}

disponibles =[
    juego for juego in juegos_nuevos
    if(juego["nombre"], juego["plataforma"], juego["condicion"])
    not in juegos_existentes
]

if disponibles:
    resultado = db.videojuegos.insert_many(disponibles)
    print("Videojuegos insertados:", len(resultado.inserted_ids))
else:
    print("No hay juegos nuevos para insertar")

print("Total de videojuegos:", db.videojuegos.count_documents({}))

nombres_clientes = [
    "David Martinez",
    "Jose Rodriguez",
    "Fernando Lopez",
    "Mario Perez",
    "Valentina Gomez",
    "Ricardo Diaz",
    "Andreas Sánchez",
    "Benjamín Bertolucci",
    "Catalina Torres",
    "Franco Forelli",
    "Julieta Capuleto",
    "Thiago Rodriguez",
    "Mario Fernández",
    "Octavio Silva",
    "Diego Morales",
    "Nicolás Mendoza",
    "Emma Medina",
    "Santiago Rivera",
    "Alejandro Rojas",
    "Matias Navarro",
    "Librería Gamer",
    "Retro Store",
    "Pixel Games",
    "Mundo Consola",
    "Game Center",
    "Level Up",
    "Zona Gamer",
    "Joystick Shop",
    "Press Start",
    "Checkpoint Games"
]
localidades = [
    "Quilmes, Buenos Aires",
    "Berazategui, Buenos Aires",
    "Avellaneda, Buenos Aires",
    "Lanus, Buenos Aires",
    "Florencio Varela, Buenos Aires",
    "La Plata, Buenos Aires",
    "CABA"
]
clientes_nuevos = []
for i, nombre in enumerate(nombres_clientes, start=1):
    tipo = "Comercio" if i > 20 else "Particular"

    nuevo_cliente = {
        "nombre": nombre,
        "tipo": tipo,
        "email": f"cliente{i}@ejemplo.com",
        "telefono": f"1100000000{i:02d}",
        "direccion": localidades[(i - 1) % len(localidades)]
    }

    if tipo == "Comercio":
        nuevo_cliente["cuit"] = f"30700000{i:04d}"
    clientes_nuevos.append(nuevo_cliente)

emails_existentes = {
    c["email"]
    for c in db.clientes.find({}, {"email": 1})
    if "email" in c
}
disponibles = [
    c for c in clientes_nuevos
    if c["email"] not in emails_existentes
]
if disponibles:
    db.clientes.insert_many(disponibles)
    print("clientes insertados:", len(disponibles))
else:
    print("No hay clientes nuevos para insertar")

print("Total de clientes:", db.clientes.count_documents({}))  

lucia = db.clientes.find_one({"nombre": "Lucia Caminos"})
marco = db.clientes.find_one({"nombre": "Marco Rossi"})
retro_games = db.clientes.find_one({"nombre": "Retro Games SRL"})

crash = db.videojuegos.find_one({"nombre": "Crash Bandicoot"})
minecraft = db.videojuegos.find_one({"nombre": "Minecraft"})
zelda = db.videojuegos.find_one({"nombre": "The Legend of Zelda: Tears of the Kingdom"})
gran_turismo = db.videojuegos.find_one({"nombre": "Gran Turismo 4"})
hogwarts = db.videojuegos.find_one({"nombre": "Hogwarts Legacy"})

pedidos_nuevos = [
    {
        "clienteId": lucia["_id"],
        "fecha": "2026-11-20",
        "estado": "Entregado",
        "productos": [
            {
                "videojuegoId": crash["_id"],
                "nombre": crash["nombre"],
                "cantidad": 1,
                "precioUnitario": crash["precio"]
            },
            {
                "videojuegoId": minecraft["_id"],
                "nombre": minecraft["nombre"],
                "cantidad": 1,
                "precioUnitario": minecraft["precio"]
            }
        ],
        "total": Decimal128(crash["precio"].to_decimal() + minecraft["precio"].to_decimal())
    },
    {
        "clienteId": marco["_id"],
        "fecha": "2026-11-22",
        "estado": "Enviado",
        "productos": [
            {
                "videojuegoId": zelda["_id"],
                "nombre": zelda["nombre"],
                "cantidad": 1,
                "precioUnitario": zelda["precio"]
            }
        ],
        "total": zelda["precio"]
    },
    {
        "clienteId": retro_games["_id"],
        "fecha": "2026-11-24",
        "estado": "En preparacion",
        "productos": [
            {
                "videojuegoId": gran_turismo["_id"],
                "nombre": gran_turismo["nombre"],
                "cantidad": 2,
                "precioUnitario": gran_turismo["precio"]
            },
            {
                "videojuegoId": hogwarts["_id"],
                "nombre": hogwarts["nombre"],
                "cantidad": 1,
                "precioUnitario": hogwarts["precio"]
            }
        ],
        "total": Decimal128(gran_turismo["precio"].to_decimal() * Decimal("2") + hogwarts["precio"].to_decimal())
    }
]

fechas_existentes = {
    (p["clienteId"], p["fecha"])
    for p in db.pedidos.find({}, {"clienteId": 1, "fecha": 1})
}
pedidos_disponibles = [
    p for p in pedidos_nuevos
    if(p["clienteId"], p["fecha"]) not in fechas_existentes
]

if pedidos_disponibles:
    db.pedidos.insert_many(pedidos_disponibles)
    print("Pedidos insertados:", len(pedidos_disponibles))
else:
    print("No hay pedidos nuevos")

print("Total de pedidos:", db.pedidos.count_documents({}))

pedidos_actuales = db.pedidos.count_documents({})
faltan_pedidos = max(0, 30 - pedidos_actuales)
if faltan_pedidos > 0:
    clientes_disponibles = list(db.clientes.find())
    videojuegos_disponibles = list(db.videojuegos.find())
    pedidos_adicionales = []
    combinaciones_existentes = {
        (p["clienteId"], p["fecha"])
        for p in db.pedidos.find({}, {"clienteId": 1, "fecha": 1})
    }

    estados = [
        "Pendiente",
        "En preparacion",
        "Enviado",
        "Entregado"
    ]
    fecha_base = date(2026, 10, 1)
    indice_fecha = 0
    for i in range(faltan_pedidos):
        cliente_actual = clientes_disponibles[
            i % len(clientes_disponibles)
        ]
        videojuego_actual = videojuegos_disponibles[
            (i * 3) % len(videojuegos_disponibles)
        ]
        cantidad = 2 if i % 5 == 0 else 1

        fecha_pedido = (
            fecha_base + timedelta(days=indice_fecha)
        ).isoformat()

        while(
            cliente_actual["_id"],
            fecha_pedido
        ) in combinaciones_existentes:
            indice_fecha += 1
            fecha_pedido = (
                fecha_base + timedelta(days=indice_fecha)
            ).isoformat()

        total = Decimal128(
            videojuego_actual["precio"].to_decimal()
            * Decimal(str(cantidad))
        )
        nuevo_pedido = {
            "clienteId": cliente_actual["_id"],
            "fecha": fecha_pedido,
            "estado": estados[i % len(estados)],
            "productos": [
                {
                    "videojuegoId": videojuego_actual["_id"],
                    "nombre": videojuego_actual["nombre"],
                    "cantidad": cantidad,
                    "precioUnitario": videojuego_actual["precio"]
                }
            ],
            "total": total
        }
        pedidos_adicionales.append(nuevo_pedido)
        combinaciones_existentes.add(
            (cliente_actual["_id"], fecha_pedido)
        )
        indice_fecha += 1
    db.pedidos.insert_many(pedidos_adicionales)

    print("Pedidos adicionales:", len(pedidos_adicionales))
else: 
    print("Ya hay 30 o mas pedidos")
print("Total de pedidos:", db.pedidos.count_documents({}))


reposiciones_actuales = db.reposiciones.count_documents({})
faltan_reposiciones = max(0, 30 - reposiciones_actuales)

if faltan_reposiciones > 0:
    videojuegos_disponibles = list(db.videojuegos.find())
    reposiciones_adicionales = []
    estados_reposicion = [
        "Pendiente",
        "Solicitada",
        "Recibida"
    ]

    for i in range(faltan_reposiciones):
        videojuego_actual = videojuegos_disponibles[
            i % len(videojuegos_disponibles)
        ]
        fecha = datetime(2026, 10, 1) + timedelta(days=i)

        nueva_reposicion = {
            "videojuegoId": videojuego_actual["_id"],
            "cantidadSolicitada": 5 + (i % 6) * 5,
            "fechaSolicitud": fecha,
            "estado": estados_reposicion[i % len(estados_reposicion)]
        }
        reposiciones_adicionales.append(nueva_reposicion)
    db.reposiciones.insert_many(reposiciones_adicionales)
    print("Reposiciones adicionales:", len(reposiciones_adicionales))
else:
    print("Ya hay 30 o mas reposiciones")
print("Total de reposiciones:", db.reposiciones.count_documents({}))    
cliente.close()