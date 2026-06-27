class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, cantidad_disponible: int, disponible: bool):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.cantidad_disponible = cantidad_disponible
        self.disponible = disponible

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio} | Cantidad: {self.cantidad_disponible} | Estado: {estado}"

    def __str__(self):
        return self.mostrar_informacion()