# Clase hija Bebida que hereda de Producto

from modelos.producto import Producto


class Bebida(Producto):
    def __init__(self, nombre, precio, disponibilidad, tamanio):
        super().__init__(nombre, precio, disponibilidad)
        self.tamanio = tamanio

    def mostrar_informacion(self):
        return (f"Bebida: {self.nombre} | "
                f"Tamaño: {self.tamanio} | "
                f"Precio: ${self.obtener_precio()} | "
                f"Disponible: {self.disponibilidad}")