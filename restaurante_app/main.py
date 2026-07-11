from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def registrar_producto(restaurante):
    try:
        nombre = input("Ingrese el nombre del producto: ")
        categoria = input("Ingrese la categoría del producto: ")
        precio = float(input("Ingrese el precio del producto: "))

        respuesta = input("¿El producto está disponible? (s/n): ").lower()
        disponible = respuesta == "s"

        producto = Producto(nombre, categoria, precio, disponible)
        restaurante.registrar_producto(producto)

    except ValueError as error:
        print(f"Error: {error}")


def buscar_producto(restaurante):
    nombre = input("Ingrese el nombre del producto que desea buscar: ")
    producto = restaurante.buscar_producto(nombre)

    if producto:
        print("\nProducto encontrado:")
        print(producto.mostrar_informacion())
    else:
        print("Producto no encontrado.")


def registrar_cliente(restaurante):
    try:
        nombre = input("Ingrese el nombre del cliente: ")
        correo = input("Ingrese el correo del cliente: ")
        id_cliente = int(input("Ingrese el identificador del cliente: "))

        cliente = Cliente(nombre, correo, id_cliente)
        restaurante.registrar_cliente(cliente)

    except ValueError:
        print("Error: el identificador debe ser un número entero.")


def buscar_cliente(restaurante):
    try:
        id_cliente = int(
            input("Ingrese el identificador del cliente que desea buscar: ")
        )

        cliente = restaurante.buscar_cliente(id_cliente)

        if cliente:
            print("\nCliente encontrado:")
            print(cliente.mostrar_informacion())
        else:
            print("Cliente no encontrado.")

    except ValueError:
        print("Error: el identificador debe ser un número entero.")


def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)

        elif opcion == "2":
            restaurante.listar_productos()

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            registrar_cliente(restaurante)

        elif opcion == "5":
            restaurante.listar_clientes()

        elif opcion == "6":
            buscar_cliente(restaurante)

        elif opcion == "7":
            print("Gracias por utilizar el sistema de restaurante.")
            break

        else:
            print("Opción inválida. Seleccione una opción del 1 al 7.")


if __name__ == "__main__":
    main()