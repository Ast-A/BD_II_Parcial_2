from pymongo import MongoClient
from pymongo.errors import PyMongoError
import re

def conectar():
    try:
        cliente = MongoClient("mongodb://localhost:27017/")
        cliente.admin.command("ping")
        db = cliente["importadora_videojuegos"]
        print("Conexion exitosa con MongoDB")

        return cliente, db
    except PyMongoError as error:
        print("No se pudo conectar")
        print("Detalle:", error)

        return None, None

def mostrar_menu():
    print("\n====================================")
    print("     IMPORTADORA DE VIDEOJUEGOS")
    print("====================================")
    print("1. Ver catálogo de videojuegos")
    print("2. Buscar videojuego")
    print("3. Ver clientes")
    print("4. Consultar pedidos")
    print("5. Consultar reposiciones")
    print("6. Ver reportes y estadísticas")
    print("0. Salir")

def ver_catalogo(db):
    print("\n========== CATÁLOGO DE VIDEOJUEGOS ==========")
    videojuegos = db.videojuegos.find().sort("nombre", 1)
    encontrados = 0
    for videojuego in videojuegos:
        encontrados += 1
        print("\n------------------------------------")
        print("Nombre:", videojuego["nombre"])
        print("Plataforma:", videojuego["plataforma"])
        print("Género:", videojuego["genero"])
        print("Año de lanzamiento:", videojuego["anioLanzamiento"])
        print("Época:", videojuego["epoca"])
        print("Condición:", videojuego["condicion"])
        print("Precio:", videojuego["precio"])
        print("Stock:", videojuego["stock"])
        if encontrados == 0:
            print("No hay videojuegos registrados")
        else:
            print("\nTotal de videojuegos:", encontrados)

def buscar_videojuegos(db):
    print("\n========== BUSCAR VIDEOJUEGO ==========")
    termino = input("Ingrese nombre, plataforma o genero: ").strip()
    if not termino:
        print("Debe ingresar un termino de busqueda")
        return
    termino = re.escape(termino)

    filtro = {
        "$or": [
            {"nombre": {"$regex": termino, "$options": "i"}},
            {"plataforma": {"$regex": termino, "$options": "i"}},
            {"genero": {"$regex": termino, "$options": "i"}}
        ]
    }
    resultados = db.videojuegos.find(filtro)

    encontrados = 0
    for videojuego in resultados:
        encontrados += 1
        print("\n------------------------------------")
        print("Nombre:", videojuego["nombre"])
        print("Plataforma:", videojuego["plataforma"])
        print("Género:", videojuego["genero"])
        print("Condición:", videojuego["condicion"])
        print("Precio:", videojuego["precio"])
        print("Stock:", videojuego["stock"])

        if encontrados == 0:
            print("\nNo se encontraron videojuegos")
        else:
            print("\nResultados encontrados:", encontrados)

def ver_clientes(db):
    print("\n========== CLIENTES REGISTRADOS ==========")
    clientes = db.clientes.find().sort("nombre", 1)
    encontrados = 0

    for cliente in clientes:
        encontrados += 1
        print("\n------------------------------------")
        print("Nombre:", cliente["nombre"])
        print("Tipo:", cliente["tipo"])
        print("Email:", cliente["email"])
        print("Teléfono:", cliente["telefono"])
        print("Dirección:", cliente["direccion"])

        if "cuit" in cliente:
            print("CUIT:", cliente["cuit"])
    if encontrados == 0:
        print("No hay clientes registrados")
    else:
        print("\nTotal de clientes:", encontrados)

def consultar_pedidos(db):
    print("\n========== PEDIDOS REGISTRADOS ==========")
    pedidos = db.pedidos.aggregate([
        {
            "$lookup": {
                "from": "clientes",
                "localField": "clienteId",
                "foreignField": "_Id",
                "as": "datoscliente"
            }
        },
        {
            "$unwind": "$datosCliente"
        },
        {
            "$sort": {
                "fecha": -1
            }
        }
    ])

    encontrados = 0
    for pedido in pedidos:
        encontrados += 1
        print("\n====================================")
        print("Pedido:", pedido["_id"])
        print("Cliente:", pedido["datosCliente"]["nombre"])
        print("Fecha:", pedido["fecha"])
        print("Estado:", pedido["estado"])

        print("\nProductos:")

        for producto in pedido["productos"]:
            print(" -", producto["nombre"])
            print(" Cantidad:", producto["cantidad"])
            print(" Precio unitario:", producto["precioUnitario"])
        print("\nTotal del pedido:", pedido["total"])

    if encontrados == 0:
        print("No hay pedidos registrados")
    else:
        print("\nTotal de pedidos:", encontrados)

def consultar_reposiciones(db):
    print("\n========== REPOSICIONES REGISTRADAS ==========")

    reposiciones = db.reposiciones.aggregate([
        {
            "$lookup": {
                "from": "videojuegos",
                "localField": "videojuegoId",
                "foreignField": "_id",
                "as": "datosVideojuego"
            }
        },
        {
            "$unwind": "$datosVideojuego"
        },
        {
            "$sort": {
                "fechaSolicitud": -1
            }
        }
    ])
    encontrados = 0
    for reposicion in reposiciones:
        encontrados += 1
        print("\n------------------------------------")
        print("Videojuego:", reposicion["datosVideojuego"]["nombre"])
        print("Plataforma:", reposicion["datosVideojuego"]["plataforma"])
        print("Cantidad solicitada:", reposicion["cantidadSolicitada"])
        print("Fecha de solicitud:", reposicion["fechaSolicitud"])
        print("Estado:", reposicion["estado"])

    if encontrados == 0:
        print("No hay reposiciones registradas")
    else:
        print("\nTotal de reposiciones:", encontrados)

def ver_reportes(db):
    opcion_reporte = ""
    while opcion_reporte != 0:
        print("\n========== REPORTES Y ESTADÍSTICAS ==========")
        print("1. Pedidos por cliente")
        print("2. Videojuegos más vendidos")
        print("3. Reposiciones por estado")
        print("0. Volver al menú principal")
        opcion_reporte = input("\nSeleccione un reporte: ")

        if opcion_reporte == "1":
            reporte_pedidos_por_cliente(db)
        elif opcion_reporte == "2":
            reporte_videojuegos_mas_vendidos(db)
        elif opcion_reporte == "3":
            reporte_reposiciones_por_estado(db)
        elif opcion_reporte == "0":
            print("\nVolviendo al menu principal...")
        else:
            print("\nOpcion incorrecta")

def reporte_pedidos_por_cliente(db):
    print("\n========== PEDIDOS POR CLIENTE ==========")

    resultados = db.pedidos.aggregate([
        {
            "$lookup": {
                "from": "clientes",
                "localField": "clienteId",
                "foreignField": "_id",
                "as": "datosCliente"
            }
        },
        {"$unwind": "$datosCliente"},
        {
            "$group": {
                "_id": "$clienteId",
                "nombreCliente": {"$first": "$datosCliente.nombre"},
                "tipoCliente": {"$first": "$datosCliente.tipo"},
                "cantidadPedidos": {"$sum": 1},
                "totalComprado": {"$sum": "$total"}
            }
        },
        {
            "$project": {
                "_id": 0,
                "nombreCliente": 1,
                "tipoCliente": 1,
                "cantidadPedidos": 1,
                "totalComprado": 1
            }
        },
        {"$sort": {"totalComprado": -1}}
    ])

    for resultado in resultados:
        print("\nCliente:", resultado["nombreCliente"])
        print("Tipo:", resultado["tipoCliente"])
        print("Cantidad de pedidos:", resultado["cantidadPedidos"])
        print("Total comprado:", resultado["totalComprado"])

def reporte_videojuegos_mas_vendidos(db):
    print("\n========== VIDEOJUEGOS MÁS VENDIDOS ==========")

    resultados = db.pedidos.aggregate([
        {"$unwind": "$productos"},
        {
            "$group": {
                "_id": "$productos.videojuegoId",
                "nombreVideojuego": {"$first": "$productos.nombre"},
                "unidadesVendidas": {"$sum": "$productos.cantidad"},
                "cantidadPedidos": {"$sum": 1}
            }
        },
        {
            "$project": {
                "_id": 0,
                "nombreVideojuego": 1,
                "unidadesVendidas": 1,
                "cantidadPedidos": 1
            }
        },
        {"$sort": {"unidadesVendidas": -1}}
    ])

    for resultado in resultados:
        print("\nVideojuego:", resultado["nombreVideojuego"])
        print("Unidades vendidas:", resultado["unidadesVendidas"])
        print("Cantidad de pedidos:", resultado["cantidadPedidos"])

def reporte_reposiciones_por_estado(db):
    print("\n========== REPOSICIONES POR ESTADO ==========")

    resultados = db.reposiciones.aggregate([
        {
            "$group": {
                "_id": "$estado",
                "cantidadReposiciones": {"$sum": 1},
                "unidadesSolicitadas": {"$sum": "$cantidadSolicitada"}
            }
        },
        {
            "$project": {
                "_id": 0,
                "estado": "$_id",
                "cantidadReposiciones": 1,
                "unidadesSolicitadas": 1
            }
        },
        {"$sort": {"cantidadReposiciones": -1}}
    ])

    for resultado in resultados:
        print("\nEstado:", resultado["estado"])
        print("Cantidad de reposiciones:", resultado["cantidadReposiciones"])
        print("Unidades solicitadas:", resultado["unidadesSolicitadas"])

def main():
    cliente, db = conectar()
    if cliente is None:
        return
    try:
        opcion = ""
        while opcion != "0":
            mostrar_menu()
            opcion = input("\nSeleccione una opcion: ")
            if opcion == "1":
                ver_catalogo(db)
            elif opcion == "2":
                buscar_videojuegos(db)

            elif opcion == "3":
                ver_clientes(db)

            elif opcion == "4":
                consultar_pedidos(db)

            elif opcion == "5":
                consultar_reposiciones(db)

            elif opcion == "6":
                ver_reportes(db)

            elif opcion == "0":
                print("\nCerrando aplicación...")

            else:
                print("\nOpción incorrecta. Intente nuevamente.")

    except PyMongoError as error:
        print("\nOcurrio un error al trabajar con MongoDB")
        print("Detalle:", error)
    finally:
        cliente.close()
        print("Conexión cerrada.")


if __name__ == "__main__":
    main() 