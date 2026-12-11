
# ==================================================
# CARIBBEAN DISTRIBUTION WAREHOUSE
# STRUCTURES.PY - ESTRUCTURAS DE DATOS
# COMP 2900 - DATA STRUCTURE
# ==================================================

from collections import deque
import heapq

from models import Producto



# ARRAY / LIST - CATALOGO DE PRODUCTOS


def buscar_producto(catalogo, nombre_buscado):
    """Busca un producto por nombre utilizando una lista."""

    nombre_buscado = nombre_buscado.strip().lower()

    for producto in catalogo:
        if producto.nombre.strip().lower() == nombre_buscado:
            return producto

    return None



#STACK (LIFO) - HISTORIAL DE OPERACIONES


def push(pila, operacion):
    """Agrega una operacion al tope de la pila."""
    pila.append(operacion)


def pop(pila):
    """Retira y devuelve la ultima operacion."""
    if pila:
        return pila.pop()
    return None


def peek(pila):
    """Consulta el tope sin retirar elementos."""
    if pila:
        return pila[-1]
    return None


def is_empty(pila):
    """Comprueba si la pila esta vacia."""
    return not pila



# QUEUE (FIFO) - COLA DE PEDIDOS REGULARES


def enqueue(cola, pedido):
    """Agrega un pedido al final de la cola."""
    cola.append(pedido)


def dequeue(cola):
    """Retira y devuelve el primer pedido."""
    if cola:
        return cola.popleft()
    return None


def front(cola):
    """Consulta el primer pedido sin retirarlo."""
    if cola:
        return cola[0]
    return None


def queue_is_empty(cola):
    """Comprueba si la cola esta vacia."""
    return not cola



#  PRIORITY QUEUE - PEDIDOS PRIORITARIOS


def agregar_pedido_prioritario(cola, prioridad, orden, pedido):
    """
    Agrega un pedido a la cola prioritaria.

    Prioridad:
        1 = Alta
        2 = Media
        3 = Baja

    Orden:
        Numero consecutivo para conservar el orden
        de llegada cuando las prioridades son iguales.
    """

    heapq.heappush(
        cola,
        (prioridad, orden, pedido)
    )


def procesar_pedido_prioritario(cola):
    """Retira y devuelve el pedido de mayor prioridad."""

    if cola:
        return heapq.heappop(cola)

    return None



# HASH TABLE / DICTIONARY - PRODUCTOS POR ID


def registrar_producto(tabla, producto):
    """Registra un producto usando su ID como clave."""

    tabla[producto.id] = producto


def buscar_producto_por_id(tabla, id_producto):
    """Busca un producto por su identificador."""

    return tabla.get(id_producto)



# GRAPH - CONEXIONES DEL ALMACEN


def agregar_area(grafo, area):
    """Agrega un area al grafo."""

    if area not in grafo:
        grafo[area] = set()


def conectar_areas(grafo, area1, area2):
    """Conecta dos areas en ambas direcciones."""

    agregar_area(grafo, area1)
    agregar_area(grafo, area2)

    grafo[area1].add(area2)
    grafo[area2].add(area1)


def obtener_conexiones(grafo, area):
    """Devuelve las areas conectadas directamente."""

    return grafo.get(area, set())



# PRUEBAS INDIVIDUALES


if __name__ == "__main__":


    # ARRAY / LIST


    print("\n===== ARRAY / LIST =====")

    catalogo_productos = [
        Producto("P001", "Arroz", 4.50, 20),
        Producto("P002", "Carne", 6.50, 10),
        Producto("P003", "Leche", 3.25, 16)
    ]

    resultado = buscar_producto(
        catalogo_productos,
        "Leche"
    )

    if resultado is not None:
        print("Producto encontrado:", resultado.nombre)
    else:
        print("Producto no encontrado.")


    # STACK


    print("\n===== STACK =====")

    pila = []

    push(pila, "Agregar 10 unidades de Arroz")
    push(pila, "Retirar 3 unidades de Leche")

    print("Pila inicial:", pila)
    print("Peek:", peek(pila))
    print("Pop:", pop(pila))
    print("Pila restante:", pila)
    print("Esta vacia?:", is_empty(pila))


    # QUEUE


    print("\n===== QUEUE =====")

    cola = deque()

    enqueue(cola, "Pedido 001")
    enqueue(cola, "Pedido 002")
    enqueue(cola, "Pedido 003")

    print("Cola inicial:", list(cola))
    print("Front:", front(cola))
    print("Dequeue:", dequeue(cola))
    print("Cola restante:", list(cola))
    print("Esta vacia?:", queue_is_empty(cola))


    # PRIORITY QUEUE


    print("\n===== PRIORITY QUEUE =====")

    cola_prioritaria = []

    agregar_pedido_prioritario(
        cola_prioritaria, 3, 1, "Pedido 001"
    )

    agregar_pedido_prioritario(
        cola_prioritaria, 1, 2, "Pedido 002"
    )

    agregar_pedido_prioritario(
        cola_prioritaria, 2, 3, "Pedido 003"
    )

    while cola_prioritaria:
        print(
            "Procesando:",
            procesar_pedido_prioritario(cola_prioritaria)
        )


    # HASH TABLE


    print("\n===== HASH TABLE =====")

    tabla_productos = {}

    for producto in catalogo_productos:
        registrar_producto(tabla_productos, producto)

    producto = buscar_producto_por_id(
        tabla_productos,
        "P002"
    )

    if producto is not None:
        print("Producto encontrado:", producto.nombre)
    else:
        print("Producto no encontrado.")


    # GRAPH


    print("\n===== GRAPH =====")

    grafo_almacen = {}

    conectar_areas(
        grafo_almacen,
        "Recepcion",
        "Inventario"
    )

    conectar_areas(
        grafo_almacen,
        "Inventario",
        "Empaque"
    )

    conectar_areas(
        grafo_almacen,
        "Empaque",
        "Despacho"
    )

    for area in sorted(grafo_almacen):
        conexiones = obtener_conexiones(
            grafo_almacen,
            area
        )

        print(
            f"{area}: {sorted(conexiones)}"
        )
