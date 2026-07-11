class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)
        print("Producto registrado correctamente.")

    def listar_productos(self):
        if not self.productos:
            print("No hay productos registrados.")
            return

        print("\nLISTA DE PRODUCTOS")
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)
        print("Cliente registrado correctamente.")

    def listar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        print("\nLISTA DE CLIENTES")
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def buscar_cliente(self, id_cliente):
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente

        return None