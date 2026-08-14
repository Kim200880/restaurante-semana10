from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


restaurante = Restaurante()


def registrar_producto() -> None:
    try:
        codigo = input("Código del producto: ")
        nombre = input("Nombre del producto: ")
        categoria = input("Categoría del producto: ")
        precio = float(input("Precio del producto: "))

        producto = Producto(codigo, nombre, categoria, precio)

        if restaurante.registrar_producto(producto):
            print("Producto registrado correctamente.")
        else:
            print("Ya existe un producto con ese código.")

    except ValueError:
        print("El precio debe ser un número válido.")


def buscar_producto() -> None:
    codigo = input("Ingrese el código del producto: ")
    producto = restaurante.buscar_producto(codigo)

    if producto is not None:
        print(producto)
    else:
        print("Producto no encontrado.")


def actualizar_producto() -> None:
    codigo = input("Código del producto a actualizar: ")

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    try:
        nombre = input("Nuevo nombre: ")
        categoria = input("Nueva categoría: ")
        precio = float(input("Nuevo precio: "))

        if restaurante.actualizar_producto(
            codigo, nombre, categoria, precio
        ):
            print("Producto actualizado correctamente.")

    except ValueError:
        print("El precio debe ser un número válido.")


def eliminar_producto() -> None:
    codigo = input("Código del producto a eliminar: ")

    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("Producto no encontrado.")


def listar_productos() -> None:
    productos = restaurante.listar_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    print("\n--- PRODUCTOS REGISTRADOS ---")
    for producto in productos:
        print(producto)


def registrar_usuario() -> None:
    identificacion = input("Identificación: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    usuario = Usuario(identificacion, nombre, correo)

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("Ya existe un usuario con esa identificación.")


def listar_usuarios() -> None:
    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No hay usuarios registrados.")
        return

    print("\n--- USUARIOS REGISTRADOS ---")
    for usuario in usuarios:
        print(usuario)


def mostrar_categorias() -> None:
    categorias = restaurante.obtener_categorias()

    if not categorias:
        print("No existen categorías registradas.")
        return

    print("\n--- CATEGORÍAS ---")
    for categoria in sorted(categorias):
        print(categoria)


def salir() -> None:
    print("Gracias por utilizar el sistema.")


OPCIONES_MENU: tuple[str, ...] = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)


ACCIONES_MENU: dict[str, callable] = {
    "1": registrar_producto,
    "2": buscar_producto,
    "3": actualizar_producto,
    "4": eliminar_producto,
    "5": listar_productos,
    "6": registrar_usuario,
    "7": listar_usuarios,
    "8": mostrar_categorias,
    "9": salir
}


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")

    for numero, opcion in enumerate(OPCIONES_MENU, start=1):
        print(f"{numero}. {opcion}")

    print("========================================")


def main() -> None:
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        accion = ACCIONES_MENU.get(opcion)

        if accion is None:
            print("Opción no válida.")
            continue

        accion()

        if opcion == "9":
            break


if __name__ == "__main__":
    main()