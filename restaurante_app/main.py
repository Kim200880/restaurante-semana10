from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_precio() -> float:
    while True:
        try:
            precio = float(input("Ingrese el precio: "))
            if precio <= 0:
                print("El precio debe ser mayor que cero.")
                continue
            return precio
        except ValueError:
            print("Ingrese un valor numérico válido.")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- REGISTRO DE PRODUCTO ---")
    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    precio = solicitar_precio()

    producto = Producto(codigo, nombre, categoria, precio)

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("No se pudo registrar: el código ya existe.")


def registrar_bebida(restaurante: Restaurante) -> None:
    print("\n--- REGISTRO DE BEBIDA ---")
    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    precio = solicitar_precio()
    tamanio = input("Tamaño: ").strip()
    tipo_envase = input("Tipo de envase: ").strip()

    bebida = Bebida(
        codigo,
        nombre,
        categoria,
        precio,
        tamanio,
        tipo_envase
    )

    if restaurante.registrar_producto(bebida):
        print("Bebida registrada correctamente.")
    else:
        print("No se pudo registrar: el código ya existe.")


def registrar_cliente(restaurante: Restaurante) -> None:
    print("\n--- REGISTRO DE CLIENTE ---")
    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    cliente = Cliente(identificacion, nombre, correo)

    if restaurante.registrar_cliente(cliente):
        print("Cliente registrado correctamente.")
    else:
        print("No se pudo registrar: la identificación ya existe.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE PRODUCTOS ---")
    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for posicion, producto in enumerate(productos, start=1):
        print(f"{posicion}. {producto}")


def listar_clientes(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE CLIENTES ---")
    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No existen clientes registrados.")
        return

    for posicion, cliente in enumerate(clientes, start=1):
        print(f"{posicion}. {cliente}")


def main() -> None:
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("Gracias por utilizar el sistema.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()