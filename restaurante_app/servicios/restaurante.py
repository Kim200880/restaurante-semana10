from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self):
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        for producto_registrado in self._productos:
            if producto_registrado.codigo == producto.codigo:
                return False

        self._productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        for cliente_registrado in self._clientes:
            if cliente_registrado.identificacion == cliente.identificacion:
                return False

        self._clientes.append(cliente)
        return True

    def listar_productos(self) -> list[str]:
        return [
            producto.mostrar_informacion()
            for producto in self._productos
        ]

    def listar_clientes(self) -> list[str]:
        return [
            cliente.mostrar_informacion()
            for cliente in self._clientes
        ]