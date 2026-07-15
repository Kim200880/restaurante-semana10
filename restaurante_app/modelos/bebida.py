from modelos.producto import Producto


class Bebida(Producto):
    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamanio: str,
        tipo_envase: str
    ):
        super().__init__(codigo, nombre, categoria, precio)
        self.tamanio = tamanio
        self.tipo_envase = tipo_envase

    def mostrar_informacion(self) -> str:
        return (
            f"{super().mostrar_informacion()} | "
            f"Tamaño: {self.tamanio} | "
            f"Envase: {self.tipo_envase}"
        )