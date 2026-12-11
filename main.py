
# ==================================================
# CARIBBEAN DISTRIBUTION WAREHOUSE
# SISTEMA DE GESTION DE INVENTARIO Y PEDIDOS
# PROYECTO FINAL - COMP 2900 DATA STRUCTURE
# ==================================================

from collections import deque

from models import Producto, Pedido

from algorithms import (
    buscar_producto,
    insertion_sort,
    bfs,
    dfs
)

from structures import (
    push,
    pop,
    registrar_producto,
    buscar_producto_por_id,
    enqueue,
    dequeue,
    front,
    queue_is_empty,
    agregar_pedido_prioritario,
    procesar_pedido_prioritario,
    agregar_area,
    conectar_areas,
    obtener_conexiones
)

from utils import (
    mostrar_titulo,
    leer_entero,
    leer_texto
)



# DATOS INICIALES


def cargar_productos():
    """Crea el catalogo inicial de productos."""

    return [
        Producto("P001", "Arroz", 4.50, 20),
        Producto("P002", "Carne", 6.50, 10),
        Producto("P003", "Leche", 3.25, 16)
    ]


def crear_tabla_productos(catalogo):
    """Organiza los productos por ID usando Hash Table."""

    tabla = {}

    for producto in catalogo:
        registrar_producto(tabla, producto)

    return tabla


def cargar_grafo():
    """Crea las conexiones iniciales del almacen."""

    grafo = {}

    areas = [
        "Recepcion",
        "Inventario",
        "Empaque",
        "Despacho",
        "Almacen"
    ]

    for area in areas:
        agregar_area(grafo, area)

    conectar_areas(grafo, "Recepcion", "Inventario")
    conectar_areas(grafo, "Inventario", "Empaque")
    conectar_areas(grafo, "Inventario", "Almacen")
    conectar_areas(grafo, "Empaque", "Despacho")
    conectar_areas(grafo, "Almacen", "Despacho")

    return grafo



# MOSTRAR PRODUCTOS - ARRAY / LIST


def mostrar_productos(catalogo):
    """Muestra los productos disponibles."""

    mostrar_titulo("CATALOGO DE PRODUCTOS")

    if not catalogo:
        print("No hay productos registrados.")
        return

    for producto in catalogo:
        print(
            f"ID: {producto.id} | "
            f"Nombre: {producto.nombre} | "
            f"Precio: ${producto.precio:.2f} | "
            f"Cantidad: {producto.cantidad}"
        )


def mostrar_detalles_producto(producto):
    """Muestra la informacion de un producto."""

    print(f"\nID: {producto.id}")
    print(f"Nombre: {producto.nombre}")
    print(f"Precio: ${producto.precio:.2f}")
    print(f"Cantidad disponible: {producto.cantidad}")



# LINEAR SEARCH - BUSQUEDA POR NOMBRE


def buscar_producto_menu(catalogo):

    mostrar_titulo("BUSCAR PRODUCTO POR NOMBRE")

    nombre = leer_texto("Nombre del producto: ")

    producto = buscar_producto(catalogo, nombre)

    if producto is None:
        print("Producto no encontrado.")
        return

    mostrar_detalles_producto(producto)



#HASH TABLE - BUSQUEDA POR ID


def buscar_producto_id_menu(tabla):

    mostrar_titulo("BUSCAR PRODUCTO POR ID")

    id_producto = leer_texto(
        "ID del producto: "
    ).upper()

    producto = buscar_producto_por_id(
        tabla,
        id_producto
    )

    if producto is None:
        print("Producto no encontrado.")
        return

    mostrar_detalles_producto(producto)



# INSERTION SORT - ORDENAR PRODUCTOS


def ordenar_productos_menu(catalogo):

    mostrar_titulo("ORDENAR PRODUCTOS POR PRECIO")

    productos_ordenados = insertion_sort(catalogo)

    mostrar_productos(productos_ordenados)



#GESTION DE INVENTARIO


def gestionar_inventario(catalogo, historial):

    mostrar_titulo("GESTION DE INVENTARIO")

    nombre = leer_texto(
        "Nombre del producto: "
    )

    producto = buscar_producto(catalogo, nombre)

    if producto is None:
        print("Producto no encontrado.")
        return

    mostrar_detalles_producto(producto)

    print("\n1. Agregar unidades")
    print("2. Retirar unidades")
    print("0. Cancelar")

    opcion = leer_entero(
        "Selecciona una opcion: ",
        minimo=0,
        maximo=2
    )

    if opcion == 0:
        print("Operacion cancelada.")
        return

    cantidad = leer_entero(
        "Cantidad: ",
        minimo=1
    )

    if opcion == 1:

        resultado = producto.agregar_stock(cantidad)

        if resultado:

            push(
                historial,
                ("agregar", producto, cantidad)
            )

            print("Inventario actualizado correctamente.")

        else:
            print("No se pudo agregar el inventario.")

    elif opcion == 2:

        resultado = producto.retirar_stock(cantidad)

        if resultado:

            push(
                historial,
                ("retirar", producto, cantidad)
            )

            print("Inventario actualizado correctamente.")

        else:
            print("Inventario insuficiente.")

    print(f"Cantidad actual: {producto.cantidad}")



#  STACK - DESHACER OPERACIONES


def deshacer_operacion(historial):

    mostrar_titulo("DESHACER ULTIMA OPERACION")

    if not historial:
        print("No hay operaciones para deshacer.")
        return

    tipo, producto, cantidad = historial[-1]

    if tipo == "agregar":

        resultado = producto.retirar_stock(cantidad)

    elif tipo == "retirar":

        resultado = producto.agregar_stock(cantidad)

    else:
        print("Operacion desconocida.")
        return

    if resultado:

        pop(historial)

        print("Operacion deshecha correctamente.")
        print(f"Producto: {producto.nombre}")
        print(f"Cantidad actual: {producto.cantidad}")

    else:
        print("No se pudo deshacer la operacion.")



# CREAR PEDIDOS


def registrar_pedido(
    tabla_productos,
    cola_regular,
    cola_prioritaria,
    registro_pedidos,
    siguiente_orden
):
    """Registra un pedido en la cola correspondiente."""

    mostrar_titulo("REGISTRAR PEDIDO")

    id_cliente = leer_texto("ID del cliente: ")

    print("\nProductos disponibles:")

    for producto in tabla_productos.values():
        print(
            f"{producto.id} - {producto.nombre} "
            f"(${producto.precio:.2f})"
        )

    productos_pedido = []

    while True:

        id_producto = leer_texto(
            "\nID del producto: "
        ).upper()

        producto = buscar_producto_por_id(
            tabla_productos,
            id_producto
        )

        if producto is None:
            print("Producto no encontrado.")
        else:

            cantidad = leer_entero(
                "Cantidad solicitada: ",
                minimo=1
            )

            productos_pedido.append(
                (id_producto, cantidad)
            )

            print("Producto agregado al pedido.")

        print("\n1. Agregar otro producto")
        print("0. Finalizar pedido")

        continuar = leer_entero(
            "Selecciona una opcion: ",
            minimo=0,
            maximo=1
        )

        if continuar == 0:
            break

    if not productos_pedido:
        print("No se registro el pedido: lista vacia.")
        return siguiente_orden

    print("\nTipo de pedido:")
    print("1. Regular (FIFO)")
    print("2. Prioritario")

    tipo = leer_entero(
        "Selecciona una opcion: ",
        minimo=1,
        maximo=2
    )

    prioridades = {
        1: ("alta", 1),
        2: ("media", 2),
        3: ("baja", 3)
    }

    if tipo == 2:

        print("\n1. Alta")
        print("2. Media")
        print("3. Baja")

        opcion_prioridad = leer_entero(
            "Prioridad: ",
            minimo=1,
            maximo=3
        )

        prioridad, valor_prioridad = prioridades[
            opcion_prioridad
        ]

    else:
        prioridad = "media"
        valor_prioridad = 2

    id_pedido = f"ORD{siguiente_orden:03d}"

    # Constructor utilizado en nuestro diseño de Pedido:
    # id_pedido, id_cliente, productos, prioridad, estado

    pedido = Pedido(
        id_pedido,
        id_cliente,
        productos_pedido,
        prioridad,
        "pendiente"
    )

    registro_pedidos[id_pedido] = pedido

    if tipo == 1:

        enqueue(cola_regular, pedido)

        print("\nPedido agregado a la cola regular.")

    else:

        agregar_pedido_prioritario(
            cola_prioritaria,
            valor_prioridad,
            siguiente_orden,
            pedido
        )

        print("\nPedido agregado a la cola prioritaria.")

    print(f"Pedido registrado: {id_pedido}")
    print(f"Prioridad: {prioridad}")

    return siguiente_orden + 1



# MOSTRAR PEDIDOS


def mostrar_pedidos(registro_pedidos):

    mostrar_titulo("REGISTRO DE PEDIDOS")

    if not registro_pedidos:
        print("No hay pedidos registrados.")
        return

    for pedido in registro_pedidos.values():

        print(
            f"\nPedido: {pedido.id_pedido}"
            f"\nCliente: {pedido.id_cliente}"
            f"\nPrioridad: {pedido.prioridad}"
            f"\nEstado: {pedido.estado}"
        )

        for id_producto, cantidad in pedido.productos:
            print(
                f"  Producto: {id_producto} | "
                f"Cantidad: {cantidad}"
            )



# VALIDAR Y PROCESAR UN PEDIDO


def procesar_pedido(pedido, tabla_productos):
    """Comprueba stock y descuenta los productos del pedido."""

    cantidades = {}

    # Agrupar cantidades de IDs repetidos.
    for id_producto, cantidad in pedido.productos:
        cantidades[id_producto] = (
            cantidades.get(id_producto, 0) + cantidad
        )

    # Validar antes de modificar inventario.
    for id_producto, cantidad in cantidades.items():

        producto = buscar_producto_por_id(
            tabla_productos,
            id_producto
        )

        if producto is None:
            print(f"Producto inexistente: {id_producto}")
            return False

        if producto.cantidad < cantidad:
            print(
                f"Inventario insuficiente para "
                f"{producto.nombre}."
            )
            return False

    # Descontar inventario.
    cambios = []

    for id_producto, cantidad in cantidades.items():

        producto = tabla_productos[id_producto]

        if producto.retirar_stock(cantidad):
            cambios.append((producto, cantidad))
        else:
            # Revertir descuentos parciales ante un fallo.
            for producto_anterior, cantidad_anterior in reversed(cambios):
                producto_anterior.agregar_stock(cantidad_anterior)

            print("No se pudo procesar el pedido.")
            return False

    pedido.estado = "proceso"

    print(f"Pedido {pedido.id_pedido} procesado correctamente.")

    return True



# QUEUE - PEDIDOS REGULARES FIFO


def procesar_cola_regular(cola, tabla_productos):

    mostrar_titulo("PROCESAR PEDIDO REGULAR")

    if queue_is_empty(cola):
        print("No hay pedidos regulares pendientes.")
        return

    pedido = front(cola)

    print(f"Proximo pedido: {pedido.id_pedido}")

    if procesar_pedido(pedido, tabla_productos):
        dequeue(cola)
    else:
        print(
            "El pedido permanece pendiente "
            "hasta resolver el problema."
        )



# PRIORITY QUEUE - PEDIDOS URGENTES


def procesar_cola_prioritaria(cola, tabla_productos):

    mostrar_titulo("PROCESAR PEDIDO PRIORITARIO")

    if not cola:
        print("No hay pedidos prioritarios pendientes.")
        return

    # Consultamos el tope sin retirarlo.
    prioridad, orden, pedido = cola[0]

    print(f"Pedido: {pedido.id_pedido}")
    print(f"Prioridad: {pedido.prioridad}")

    if procesar_pedido(pedido, tabla_productos):

        procesar_pedido_prioritario(cola)

    else:
        print(
            "El pedido permanece pendiente "
            "hasta resolver el problema."
        )



#  GRAPH - MOSTRAR CONEXIONES


def mostrar_conexiones(grafo):

    mostrar_titulo("CONEXIONES DEL ALMACEN")

    for area in sorted(grafo):

        conexiones = obtener_conexiones(grafo, area)

        print(f"\nArea: {area}")

        if conexiones:
            print(
                "Conectada con: "
                + ", ".join(sorted(conexiones))
            )
        else:
            print("Sin conexiones.")



# BFS Y DFS - RECORRIDOS DEL ALMACEN


def recorrer_almacen(grafo):

    mostrar_titulo("RECORRER ALMACEN")

    print("Areas disponibles:")

    for area in sorted(grafo):
        print(f"- {area}")

    inicio = leer_texto(
        "\nArea de inicio: "
    )

    # Permitir mayusculas o minusculas.
    area_encontrada = None

    for area in grafo:

        if area.lower() == inicio.lower():
            area_encontrada = area
            break

    if area_encontrada is None:
        print("Area no encontrada.")
        return

    print("\n1. BFS - Recorrido por niveles")
    print("2. DFS - Recorrido en profundidad")

    opcion = leer_entero(
        "Selecciona una opcion: ",
        minimo=1,
        maximo=2
    )

    if opcion == 1:

        recorrido = bfs(grafo, area_encontrada)
        print("\nRecorrido BFS:")

    else:

        recorrido = dfs(grafo, area_encontrada)
        print("\nRecorrido DFS:")

    print(" -> ".join(recorrido))



# 15. MENU PRINCIPAL


def menu_principal():

    # Datos iniciales
    catalogo_productos = cargar_productos()

    # Hash Table
    tabla_productos = crear_tabla_productos(
        catalogo_productos
    )

    # Stack
    historial_operaciones = []

    # Queue
    cola_regular = deque()

    # Priority Queue
    cola_prioritaria = []

    # Diccionario de pedidos
    registro_pedidos = {}

    # Graph
    grafo_almacen = cargar_grafo()

    # Contador de pedidos
    siguiente_orden = 1

    while True:

        mostrar_titulo(
            "CARIBBEAN DISTRIBUTION WAREHOUSE"
        )

        print("1. Ver catalogo de productos")
        print("2. Buscar producto por nombre")
        print("3. Buscar producto por ID")
        print("4. Ordenar productos por precio")
        print("5. Gestionar inventario")
        print("6. Deshacer ultima operacion")
        print("7. Registrar pedido")
        print("8. Ver pedidos")
        print("9. Procesar pedido regular (FIFO)")
        print("10. Procesar pedido prioritario")
        print("11. Ver conexiones del almacen")
        print("12. Recorrer almacen (BFS / DFS)")
        print("0. Salir")

        opcion = leer_entero(
            "\nSelecciona una opcion: ",
            minimo=0,
            maximo=12
        )

        if opcion == 1:

            mostrar_productos(catalogo_productos)

        elif opcion == 2:

            buscar_producto_menu(catalogo_productos)

        elif opcion == 3:

            buscar_producto_id_menu(tabla_productos)

        elif opcion == 4:

            ordenar_productos_menu(catalogo_productos)

        elif opcion == 5:

            gestionar_inventario(
                catalogo_productos,
                historial_operaciones
            )

        elif opcion == 6:

            deshacer_operacion(historial_operaciones)

        elif opcion == 7:

            siguiente_orden = registrar_pedido(
                tabla_productos,
                cola_regular,
                cola_prioritaria,
                registro_pedidos,
                siguiente_orden
            )

        elif opcion == 8:

            mostrar_pedidos(registro_pedidos)

        elif opcion == 9:

            procesar_cola_regular(
                cola_regular,
                tabla_productos
            )

        elif opcion == 10:

            procesar_cola_prioritaria(
                cola_prioritaria,
                tabla_productos
            )

        elif opcion == 11:

            mostrar_conexiones(grafo_almacen)

        elif opcion == 12:

            recorrer_almacen(grafo_almacen)

        elif opcion == 0:

            print(
                "\nGracias por utilizar "
                "Caribbean Distribution Warehouse."
            )

            break



# EJECUTAR SISTEMA


if __name__ == "__main__":
    menu_principal()
