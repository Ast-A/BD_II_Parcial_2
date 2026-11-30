# Importadora de videojuegos

Sistema de gestión para una importadora de videojuegos.
Este sistema permite administrar el catálogo de videojuegos, consultar los clientes, visualizar pedidos y controlar reposiciones de stock. También ofrece reportes estadísticos para seguimiento de las operaciones.

## Tecnologías

Se utiliz+o Python, MongoDB y PyMongo.


## Estructura de la base de datos

La base de datos se llama "importadora_videojuegos" y tiene cuatro colecciones:

### videojuegos
Almacena información de los videojuegos:
- Nombre
- Plataforma
- Género
- Año de lanzamiento
- Época
- Condición
- Precio
- Stock

### clientes
Almacena los datos de los clientes particulares y comerciales:
- Nombre
- Tipo de cliente
- Email
- Teléfono
- Dirección
- CUIT (cuando corresponde)

### pedidos
Registra las operaciones de compra:
- Cliente asociado
- Fecha
- Estado
- Productos solicitados
- Cantidades
- Precios unitarios
- Total del pedido

### reposiciones
Registra las solicitudes de reposición:
- Videojuego asociado
- Cantidad solicitada
- Fecha de solicitud
- Estado

Su funcionalidad incluye un menú:
1. Ver el catalogo de videojuegos.
2. Buscar videojuegos por nombre, plataforma o género.
3. Consultar los clientes registrados.
4. Consultar los pedidos y sus clientes.
5. Consultar las reposiciones y los videojuegos asociados.
6. Visualizar reportes y estadistícas (como pedidos por cliente, videojuegos más vendidos y reposiciones por estado)

## Preparación para la ejecución

Se requiere tener Python instalado, MongoDB en ejecucion y la biblioteca PyMongo.
Instalacion Pymongo: 
```bash
pip install pymongo
```
Ejecucion:

Clonar el repositorio: 
```bash
git clone URL_DEL_REPOSITORIO
```
Ingresar a la carpeta del proyecto:

```bash
cd Importadora_Videojuegos
```
Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Primero, se ejecuta el archivo "seed.py" para cargar los datos iniciales:
```bash
py seed.py
```
Luego, iniciar la aplicacion:
```bash
py main.py
```

El proyecto incluye datos de prueba en las cuatro colecciones. La carga inicial permite probar las funcionalidades de consulta y los reportes estadisticos.
