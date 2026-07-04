# Clase padre Producto

class Producto:
    def __init__(self, nombre, precio, disponibilidad):
        self.nombre = nombre
        self.__precio = precio
        self.disponibilidad = disponibilidad

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("El precio debe ser mayor a cero")

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} - Precio: ${self.__precio}"