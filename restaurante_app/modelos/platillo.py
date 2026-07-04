# Clase hija Platillo que hereda de Producto

from modelos.producto import Producto


class Platillo(Producto):
    def __init__(self, nombre, precio, disponibilidad, tipo_platillo):
        super().__init__(nombre, precio, disponibilidad)
        self.tipo_platillo = tipo_platillo

    def mostrar_informacion(self):
        return (f"Platillo: {self.nombre} | "
                f"Tipo: {self.tipo_platillo} | "
                f"Precio: ${self.obtener_precio()} | "
                f"Disponible: {self.disponibilidad}")