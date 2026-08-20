from collections.abc import Callable

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


restaurante = Restaurante()
archivo_servicio = ArchivoServicio()


def guardar_productos() -> None:
    productos = restaurante.listar_productos()
    archivo_servicio.guardar_productos(productos)


def registrar_producto() -> None:
    codigo = input("Código del producto: ").strip()
    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría del producto: ").strip()

    try:
        precio = float(input("Precio del producto: "))
    except ValueError:
        print("El precio debe ser un número válido.")
        return

    try:
        producto = Producto(
            codigo,
            nombre,
            categoria,
            precio
        )

        if restaurante.registrar_producto(producto):
            guardar_productos()
            print("Producto registrado correctamente.")
        else:
            print("Ya existe un producto con ese código.")

    except ValueError as error:
        print(f"Error: {error}")


def buscar_producto() -> None:
    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is not None:
        print("\nProducto encontrado:")
        print(producto)
    else:
        print("Producto no encontrado.")


def actualizar_producto() -> None:
    codigo = input("Código del producto a actualizar: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()

    try:
        precio = float(input("Nuevo precio: "))
    except ValueError:
        print("El precio debe ser un número válido.")
        return

    try:
        if restaurante.actualizar_producto(
            codigo,
            nombre,
            categoria,
            precio
        ):
            guardar_productos()
            print("Producto actualizado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")


def eliminar_producto() -> None:
    codigo = input("Código del producto a eliminar: ").strip()

    if restaurante.eliminar_producto(codigo):
        guardar_productos()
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
    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    usuario = Usuario(
        identificacion,
        nombre,
        correo
    )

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


ACCIONES_MENU: dict[str, Callable[[], None]] = {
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

    for numero, opcion in enumerate(
        OPCIONES_MENU,
        start=1
    ):
        print(f"{numero}. {opcion}")

    print("========================================")


def main() -> None:
    productos_guardados = archivo_servicio.cargar_productos()
    restaurante.cargar_productos(productos_guardados)

    if productos_guardados:
        print(
            f"Se cargaron {len(productos_guardados)} "
            "producto(s) desde productos.json."
        )

    while True:
        mostrar_menu()

        opcion = input(
            "Seleccione una opción: "
        ).strip()

        accion = ACCIONES_MENU.get(opcion)

        if accion is None:
            print("Opción no válida.")
            continue

        accion()

        if opcion == "9":
            break


if __name__ == "__main__":
    main()