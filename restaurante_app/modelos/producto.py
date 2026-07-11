class Producto:
    def __init__(self, nombre, categoria, precio, disponible):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if nuevo_nombre.strip() == "":
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = nuevo_nombre

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, nueva_categoria):
        if nueva_categoria.strip() == "":
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = nueva_categoria

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = nuevo_precio

    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, nuevo_estado):
        if not isinstance(nuevo_estado, bool):
            raise ValueError("La disponibilidad debe ser True o False.")
        self._disponible = nuevo_estado

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Estado: {estado}"
        )