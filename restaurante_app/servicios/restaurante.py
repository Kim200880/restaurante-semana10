from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    # Agregar un producto a la lista
    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    # Agregar un cliente a la lista
    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    # Mostrar todos los productos
    def mostrar_productos(self):
        print(f"\nProductos de {self.nombre}")
        for producto in self.productos:
            print(producto)

    # Mostrar todos los clientes
    def mostrar_clientes(self):
        print(f"\nClientes registrados en {self.nombre}")
        for cliente in self.clientes:
            print(cliente)