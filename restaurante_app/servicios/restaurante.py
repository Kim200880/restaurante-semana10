from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    def __init__(self):
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []

    # ---------- PRODUCTOS ----------

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        for producto in self._productos:
            if producto.codigo == codigo:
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

        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    # ---------- USUARIOS ----------

    def registrar_usuario(self, usuario: Usuario) -> bool:
        for usuario_registrado in self._usuarios:
            if usuario_registrado.identificacion == usuario.identificacion:
                return False

        self._usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    # ---------- CATEGORÍAS ----------

    def obtener_categorias(self) -> set[str]:
        return {producto.categoria for producto in self._productos}