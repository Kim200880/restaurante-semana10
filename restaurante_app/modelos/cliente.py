class Cliente:
    def __init__(
        self,
        nombre: str,
        cedula: str,
        edad: int,
        cliente_frecuente: bool
    ):
        self.nombre = nombre
        self.cedula = cedula
        self.edad = edad
        self.cliente_frecuente = cliente_frecuente

    def mostrar_informacion(self) -> str:
        tipo = "Cliente frecuente" if self.cliente_frecuente else "Cliente ocasional"
        return (
            f"Nombre: {self.nombre}\n"
            f"Cédula: {self.cedula}\n"
            f"Edad: {self.edad}\n"
            f"Tipo: {tipo}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()