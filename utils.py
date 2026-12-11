

# UTILS - FUNCIONES AUXILIARES
# Caribbean Distribution Warehouse



def mostrar_titulo(titulo):
    """Muestra un encabezado organizado en consola."""
    print("\n" + "=" * 45)
    print(titulo)
    print("=" * 45)


def leer_texto(mensaje):
    """Solicita texto y evita entradas vacias."""

    while True:
        valor = input(mensaje).strip()

        if valor:
            return valor

        print("Error: este campo no puede estar vacio.")


def leer_entero(mensaje, minimo=None, maximo=None):
    """Solicita un entero y valida los limites indicados."""

    while True:
        entrada = input(mensaje).strip()

        try:
            numero = int(entrada)
        except ValueError:
            print("Error: debes ingresar un numero entero.")
            continue

        if minimo is not None and numero < minimo:
            print(f"Error: el valor minimo permitido es {minimo}.")
            continue

        if maximo is not None and numero > maximo:
            print(f"Error: el valor maximo permitido es {maximo}.")
            continue

        return numero

