import math

class Producto:
    def __init__(self, id_producto, nombre, precio, cantidad):

        #validar ID
        if type(id_producto) is not str:
            raise ValueError("El ID debe ser texto")
        elif id_producto.strip()=="":
            raise ValueError("El ID no puede estar vacio")
        else:
            self.id_producto = id_producto

        #Validar nombre
        if type(nombre) is not str:
            raise ValueError("El nombre debe ser texto")
        elif nombre.strip() =="":
            raise ValueError("El nombre no puede estar vacio")
        else:
            self.nombre = nombre

        #Valido el precio
        if type(precio) not in(int, float):
            raise ValueError("El precio debe ser un numero")
        elif not math.isfinite(precio):
            raise ValueError("El precio debe ser un numero finito")
        elif precio < 0:
            print("El precio no puede ser negativo")
        else:
            self.precio = precio

        #Valido la cantidad
        if type(cantidad) is not int:
            raise ValueError("La cantidad debe ser una valor int")
        elif cantidad < 0:
            print("La cantidad no puede ser negativa")
        else:
            self.cantidad = cantidad

    def agregar_stock(self, cantidad):
        if type(cantidad) is not int:
            print("La cantidad debe ser un numero entero")
        elif cantidad <=0:
            print("La cantidad debe ser mayor que 0")
            return False
        else:
            self.cantidad += cantidad
            print("Inventario actualizado")
            return True


    def retirar_stock(self, cantidad):
        if type(cantidad) is not int:
            print("La cantidad debe de ser un numnero entero")
            return False
        elif cantidad <= 0:
            print("La cantidad debe ser mayor a 0")
            return False
        elif cantidad > self.cantidad:
            print("No hay suficiente inventario")
            return False
        else:
            self.cantidad -= cantidad
            print("Inventario actualizado")
            return True

# producto1 = Producto("P001", "Arroz 5 lb", 6.50, 100)


# print("=== YosiDistributor ===")

# print("Producto:", producto1.nombre)
# print("Inventario inicial:", producto1.cantidad)

# producto1.agregar_stock(50)
# producto1.retirar_stock(30)
# producto1.agregar_stock(-10)

# print("Inventario final:", producto1.cantidad)



# print("=== Prueba de ID vacio ===")

# try: 
#     producto1 = Producto("", "Arroz 5 lb", 6.50, 100)
# except ValueError as error:
#     print("Error destacado:", error)


# print("=== Prueba de nombre vacio ===")

# try: 
#     producto2 = Producto("P002", "", 6.50, 100)
# except ValueError as error:
#     print("Error destacado:", error)

# print("=== Prueba de nombre vacio ===")

# try: 
#     producto4 = Producto("P004", "Cafe Molido", -6.50, 100)
# except ValueError as error:
#     print("Error destacado:", error)


# print("=== Prueba de cantidad ===")

# try: 
#     producto10 = Producto("P010", "Cafe Molido", 6.50, 0)
#     print("Producto:", producto10.nombre)
#     print("Cantidad disponible:", producto10.cantidad)
# except ValueError as error:
#     print("Error destacado:", error)

# print("=== Prueba producto agotado ===")
# producto12 = Producto("P012", "M&M", 1.30, 0)

# producto12.retirar_stock(10)
# print("Inventario final:", producto12.cantidad)

# print("=== Agregar stock ===")
# producto12 = Producto("P012", "M&M", 1.30, 0)
# producto12.agregar_stock(20)
# print("Inventario final:", producto12.cantidad)



# print("=== Prueba Constructor ===")

# try:
#     producto11 = Producto("P0011", "Carne Molida", 6.99, 2)
#     print("ID", producto11.id_producto)
#     print("Nombre", producto11.nombre)
#     print("Precio",producto11.precio)
#     print("Cantidad", producto11.cantidad)

# except ValueError as error:
#     print("Error destacado:", error)

# producto13 = Producto("P0013", "Leche", 2.50, 100)
# resultado = producto13.retirar_stock(40)
# print("Resultado", resultado)
# print("Inventario final:", producto13.cantidad)

# producto1 = Producto("P001", "Arroz 5 lb", 6.50, 100)
# resultado1 = producto1.agregar_stock(50)
# resultado2 = producto1.agregar_stock(30)
# resultado3 = producto1.retirar_stock(200)

# print("Resultado 1:", resultado1)
# print("Resultado 2:", resultado2)
# print("Resultado 3:", resultado3)
# print("Inventario final:", producto1.cantidad)


if __name__ == "__main__":
    producto1 = Producto("P001", "Arroz 5 lb", 6.50, 100)

    print("Porducto:", producto1.nombre)
    print(f"Precio: ${producto1.precio:.2f}")
    print("Inventario inicial:", producto1.cantidad)

    resultado1 = producto1.agregar_stock(50)
    resultado2 = producto1.retirar_stock(30)
    resultado3 = producto1.retirar_stock(200)

    print("Entrad:", resultado1)
    print("Primera salida:", resultado2)
    print("Segunda salida:", resultado3)