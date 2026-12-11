
#  LINEAR SEARCH - BUSQUEDA DE PRODUCTOS


def buscar_producto(catalogo, nombre_buscado):
    """Buscar un producto por nombre medinate busqueda lineal"""

    nombre_buscado = nombre_buscado.strip().lower()

    for producto in catalogo:
        if producto.nombre.strip().lower() == nombre_buscado:
            return producto

    return None



#INSERTION SORT - ORDENAR POR PRECIO


def insertion_sort(productos):
    """Ordena los productos por precio menor a mayor"""

    ordenados = productos.copy()

    for i in range(1, len(ordenados)):
        actual = ordenados[i]
        j = i - 1

        while j >= 0 and ordenados[j].precio > actual.precio:
            ordenados[j+1] = ordenados[j]
            j -=1
        ordenados[j+1] = actual

    return ordenados



# BFS - BREADTH FIRST SEARCH


from collections import deque


def bfs(grafo, inicio):
    """Recorre las areas del almacen por niveles."""

    if inicio not in grafo:
        return []

    visitados = {inicio}
    cola = deque([inicio])
    recorrido = []

    while cola:
        actual = cola.popleft()
        recorrido.append(actual)

        for vecino in sorted(grafo[actual]):
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)

    return recorrido



# DFS - DEPTH FIRST SEARCH


def dfs(grafo, inicio):
    """Recorre las areas del almacen en profundidad."""

    if inicio not in grafo:
        return []

    visitados = set()
    pila = [inicio]
    recorrido = []

    while pila:
        actual = pila.pop()

        if actual not in visitados:
            visitados.add(actual)
            recorrido.append(actual)

            for vecino in sorted(grafo[actual], reverse=True):
                if vecino not in visitados:
                    pila.append(vecino)

    return recorrido
