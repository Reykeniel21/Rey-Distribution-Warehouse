import math
from email_validator import validate_email, EmailNotValidError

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



    # producto1 = Producto("P001", "Arroz 5 lb", 6.50, 100)

    # print("Porducto:", producto1.nombre)
    # print(f"Precio: ${producto1.precio:.2f}")
    # print("Inventario inicial:", producto1.cantidad)

    # resultado1 = producto1.agregar_stock(50)
    # resultado2 = producto1.retirar_stock(30)
    # resultado3 = producto1.retirar_stock(200)

    # print("Entrad:", resultado1)
    # print("Primera salida:", resultado2)
    # print("Segunda salida:", resultado3)

    
class Pedido:
        def __init__(self, id_pedido, id_cliente, productos, prioridad,estado):
            if type(id_pedido) is not str:
                raise ValueError("El ID del pedido debe ser texto")
            elif id_pedido.strip() == "":
                raise ValueError("El ID del pedido no puede estar vacio")
            else:
                self.id_pedido = id_pedido.strip()

            if type(id_cliente) is not str:
                raise ValueError("El ID del cliente debe ser texto")
            elif id_cliente.strip() == "":
                raise ValueError("El ID del cliente no puede estar vacio")
            else:
                self.id_cliente = id_cliente.strip()


            if type(productos) is not list:
                raise ValueError("Los productos deben estar en una lista")
            elif len(productos) == 0:
                raise ValueError("El pedido debe contener al menos un producto")
            else:
                productos_validos = []

                for producto in productos:
                    
                    if type(producto) is not tuple:
                        raise ValueError("Cada producto debe ser una tupla")
                    elif len(producto) != 2:
                        raise ValueError("Cada producto debe contener el ID y una cantidad")
                    
                    id_producto = producto [0]
                    cantidad = producto[1]
                    #De esta manera obervo el valor que recibe antes de que un posible ValueError detenga la ejecucion del programa
                    print(f"DEBUG → ID: {id_producto}, cantidad: {cantidad}")
                    print(f"DEBUG → cantidad={cantidad}, tipo={type(cantidad)}, es_menor_o_igual_a_cero={cantidad <= 0}")
                    print(f"DEBUG: cantidad={cantidad}, tipo={type(cantidad)}")
                    
                    if type(id_producto) is not str:
                        raise ValueError("El ID del producto debe ser texto")
                    
                    elif id_producto.strip() == "":
                        raise ValueError("El ID del producto no puede estar vacio")

                    id_producto = id_producto.strip()

                    if type(cantidad) is not int:
                        raise ValueError("La cantidad del producto debe ser un numero entero")
                    
                    elif cantidad <= 0:
                        raise ValueError("La cantidad del producto debe ser mayor a 0")
                    
                    productos_validos.append((id_producto, cantidad))

                #Se realiza la asignacion una sola vez, despues de validar todos los elementos de la lista
                self.productos = productos_validos

            if type(prioridad) is not str:
                raise ValueError("La prioridad debe ser texto")
            
            else: 
                prioridad  = prioridad.strip().lower()

                if prioridad not in ("normal", "urgente"):
                    raise ValueError("La prioridad debe ser 'normal' o 'urgente'")
                
                self.prioridad = prioridad

            if type(estado) is not str:
                raise ValueError("El estado debe ser texto")
            
            else:
                estado = estado.strip().lower()

                if estado not in("pendiente", "procesado", "cancelado"):
                    raise ValueError("El estado debe ser 'pendiente', 'procesado' o 'cancelado'")
                
                self.estado = estado

class Cliente:
    def __init__(self,id_cliente,nombre,email):

        if type(id_cliente) is not str:
            raise ValueError("El ID cliente debe ser texto")
        
        elif id_cliente .strip =="":
            raise ValueError("El ID cliente no puede estar vacio")
        else:
            self.id_cliente = id_cliente.strip()

        if type(nombre) is not str:
            raise ValueError("El nombre debe ser texto")

        elif nombre.strip() =="":
            raise ValueError("El nombre no puede estar vacio")
        
        self.nombre = nombre.strip()

        if type(email) is not str:
            raise ValueError("El email debe ser texto")
        
        elif email.strip()== "":
            raise ValueError("El mail no puede estar vacio")

        #bloque de codigo del email validator
        try:
            resultado = validate_email(email, check_deliverability=False)

        except EmailNotValidError as error:
            raise ValueError(f"Email invalido: {error}") from error

        else:
            self.email = resultado.normalized

        self.historial_pedidos =[]

    def registrar_pedido(self, id_pedido):

        if type(id_pedido) is not str:
            raise ValueError("El ID_pedido debe ser texto")
        
        elif id_pedido.strip() =="":
            raise ValueError("El ID_pedido no puede estar vacio")
        
        id_pedido = id_pedido.strip()

        if id_pedido in self.historial_pedidos:
            raise ValueError("El ID del pedido ya esta registrado")
        self.historial_pedidos.append(id_pedido)

        

        
        



if __name__ == "__main__":

    # producto1 = Producto("P001", "Arroz 5 lb", 6.50, 100)


    # print("=== ReyDistributor ===")

    # print("Producto:", producto1.nombre)
    # print("Inventario inicial:", producto1.cantidad)

    # producto1.agregar_stock(50)
    # producto1.retirar_stock(30)
    # producto1.agregar_stock(-10)


    # print("\n=== Prueba de Pedido ===")

    # pedido1 = Pedido(
    #     "ORD001",
    #     "C001",
    #     [("  P001  ", 3), ("P002", 2)],
    #     " URGENTE ",
    #     " PENDIENTE "
    # )

    # print("ID del pedido:", pedido1.id_pedido)
    # print("ID del cliente:", pedido1.id_cliente)
    # print("Productos:", pedido1.productos)
    # print("Prioridad:", pedido1.prioridad)
    # print("Estado:", pedido1.estado)

    # print("\n=== Prueba de ID de producto invalido ===")

    # try:
    #     pedido_error_id = Pedido(
    #         "ORD003",
    #         "C001",
    #         [(123, 3)],
    #         "normal",
    #         "pendiente"
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)


    # print("\n=== Lista vacia ===")
    # try:
    #     pedido_lista_vacia = Pedido(
    #         "ORD004",
    #         "C001",
    #         [],
    #         "normal",
    #         "pendiente"
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)


    # print("\n === Prueba de cliente ===")

    # cliente1 = Cliente(
    #     "  C015  ",
    #     "  Yoselis Marrero  ",
    #     "yoselis@example.com"
    # )

    # print("Nombre:", cliente1.nombre)
    # print("Email:", cliente1.email)
    # print("ID del cliente", cliente1.id_cliente)

    # print("\n ===Prueba de email invalido ===")

    # try:
    #     cliente_error = Cliente(
    #         "C002",
    #         "Yoselis Marrero",
    #         "yoselisgmail.com"
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)


    # print("n\=== Prueba de nombre numerico ===")

    # try:
    #     cliente_error_nombre = Cliente(
    #         "C002",
    #         123,
    #         "yoselis@example.com"
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)

    # print("n\=== Prueba de nombre  vacio ===")

    # try:
    #     cliente_error_nombre = Cliente(
    #         "C002",
    #         "    ",
    #         "yoselis@example.com"
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)

    # print("n\=== Prueba de email vacio ===")

    # try:
    #     cliente_error_nombre = Cliente(
    #         "C002",
    #         "Yoselis Marrero",
    #         "  "
    #     )
    # except ValueError as error:
    #     print("Error detectado:", error)

    # print("Historial de pedidos:", cliente1.historial_pedidos)

    # print("\n === Prueba de cliente ===")

    cliente1 = Cliente(
        "  C015  ",
        "  Yoselis Marrero  ",
        "yoselis@example.com"
    )

    # print("Nombre:", cliente1.nombre)
    # print("Email:", cliente1.email)
    # print("ID del cliente", cliente1.id_cliente)
    # print("Historial de Pedidos:", cliente1.historial_pedidos)


    # cliente1.registrar_pedido(" ORD001  ")
    # print("Historial actualizado:", cliente1.historial_pedidos)

    # print("\n === Prueba de ID de pedido invalido ===")

    # try:
    #     cliente1.registrar_pedido(123)
    # except ValueError as error:
    #     print("Error detectado:", error)

    # print("Histroial despues del error:", cliente1.historial_pedidos)

    # print("\n === Prueba de ID pedido vacio")

    # try:
    #     cliente1.registrar_pedido(" ")
    # except ValueError as error:
    #     print("Error detectado:", error)

    # print("Historial despues del error:", cliente1.historial_pedidos)


    print("\n=== Prueba de pedido duplicado ===")

    cliente1.registrar_pedido("ORD001")
    
    try:
        cliente1.registrar_pedido("ORD002")
    except ValueError as error:
        print("Error detectado:", error)
    
    print("Historial:", cliente1.historial_pedidos)

    print("\n Prueba de historiales independinete ===")

    cliente2 = Cliente("C011", "John Doe", "johndoe@example.com")
    cliente2.registrar_pedido("ORD003")
    print("Historial de Yoselis:",cliente1.historial_pedidos)
    print("Historial John:",cliente2.historial_pedidos)

    print("\n=== Final duplicados ===")
    try:
        cliente1.registrar_pedido(" ORD001  ")
    except ValueError as error:
        print("Error detectado:", error)

    print("Historia de Yoselia:",cliente1.historial_pedidos)
    

