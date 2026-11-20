#de esra manera importo del archivo "models" la clase "Producto"
from models import Producto

def buscar_producto(catalogo, nombre_buscado):
    for producto in catalogo:
        if producto.nombre.strip().lower() == nombre_buscado.strip().lower():
            pass
            return producto



