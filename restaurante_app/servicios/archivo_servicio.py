import json
import os

from modelos.producto import Producto


class ArchivoServicio:
    def __init__(self):
        base_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        self.ruta_archivo = os.path.join(
            base_dir,
            "datos",
            "productos.json"
        )

    def guardar_productos(
        self,
        productos: list[Producto]
    ) -> None:
        try:
            datos = [
                producto.a_diccionario()
                for producto in productos
            ]

            with open(
                self.ruta_archivo,
                "w",
                encoding="utf-8"
            ) as archivo:
                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except PermissionError:
            print(
                "Error: no se tienen permisos "
                "para guardar productos.json."
            )

    def cargar_productos(self) -> list[Producto]:
        productos: list[Producto] = []

        try:
            with open(
                self.ruta_archivo,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                print(
                    "El contenido de productos.json "
                    "no tiene el formato esperado."
                )
                return productos

            for registro in datos:
                try:
                    producto = Producto(
                        codigo=registro["codigo"],
                        nombre=registro["nombre"],
                        categoria=registro["categoria"],
                        precio=float(registro["precio"])
                    )

                    productos.append(producto)

                except KeyError:
                    print(
                        "Se encontró un producto "
                        "con información incompleta."
                    )

                except ValueError as error:
                    print(
                        f"Se encontró un producto inválido: {error}"
                    )

        except FileNotFoundError:
            print(
                "No existe productos.json. "
                "Se iniciará con una lista vacía."
            )

        except json.JSONDecodeError:
            print(
                "El archivo productos.json "
                "no contiene un JSON válido."
            )

        except PermissionError:
            print(
                "No se tienen permisos "
                "para leer productos.json."
            )

        return productos