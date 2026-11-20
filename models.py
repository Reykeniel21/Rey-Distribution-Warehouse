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
        #se asegura que se un numero real utilizable 
        elif not math.isfinite(precio):
            raise ValueError("El precio debe ser un numero finito")
        elif precio < 0:
            raise ValueError("El precio no puede ser negativo")
        else:
            self.precio = precio

        #Valido la cantidad
        if type(cantidad) is not int:
            raise ValueError("La cantidad debe ser una valor int")
        elif cantidad < 0:
            print("La cantidad no puede ser negativa")
        else:
            self.cantidad = cantidad
    #funcion paea agregar stock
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

    #funcion para eliminar stock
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
    #funcion dentro de la clase Cliente para registrar pedido
    def registrar_pedido(self, id_pedido):

        if type(id_pedido) is not str:
            raise ValueError("El ID_pedido debe ser texto")
        elif id_pedido.strip() =="":
            raise ValueError("El ID_pedido no puede estar vacio")
        
        id_pedido = id_pedido.strip()

        if id_pedido in self.historial_pedidos:
            raise ValueError("El ID del pedido ya esta registrado")
        
        self.historial_pedidos.append(id_pedido)

class Almacen:
    def __init__(self,id_almacen, nombre,ubicacion):

        if type(id_almacen) is not str:
            raise ValueError("El ID_almacen debe ser texto")
        elif id_almacen.strip() == "":
            raise ValueError("El ID_almacen no puede estar vacio")
        
        self.id_almacen = id_almacen.strip()

        if type(nombre) is not str:
            raise ValueError("El nombre debe ser texto")
        elif nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacio")
        
        self.nombre = nombre.strip()

        if type(ubicacion) is not str:
            raise ValueError("La ubiacion debe ser texto")
        elif ubicacion.strip() == "":
            raise ValueError("LA ubicacion no puede estar vacia")
        
        self.ubicacion = ubicacion.strip()


if __name__ == "__main__":
    print()