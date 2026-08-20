from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    def __init__(self):
        self.productos: list[Producto] = []
        self.usuarios: list[Usuario] = []

    # ---------------- PRODUCTOS ----------------

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            print("Ya existe un producto con ese código.")
            return False

        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        for producto in self.productos:
            if producto.codigo.lower() == codigo.lower():
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        if not categoria.strip():
            raise ValueError("La categoría no puede estar vacía.")

        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio

        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self.productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self.productos.copy()

    def obtener_categorias(self) -> set[str]:
        return {
            producto.categoria
            for producto in self.productos
        }

    def cargar_productos(
        self,
        productos: list[Producto]
    ) -> None:
        self.productos = productos.copy()

    # ---------------- USUARIOS ----------------

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            print("Ya existe un usuario con esa identificación.")
            return False

        self.usuarios.append(usuario)
        return True

    def buscar_usuario(
        self,
        identificacion: str
    ) -> Usuario | None:
        for usuario in self.usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None

    def listar_usuarios(self) -> list[Usuario]:
        return self.usuarios.copy()