# Archivo principal del sistema restaurante

from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


# Crear restaurante
mi_restaurante = Restaurante("Sabores Bolivarences")


# Crear objetos Platillo
platillo1 = Platillo("Fritada", 3.50, True, "Comida principal")
platillo2 = Platillo("Chiguil", 2.75, True, "Entrada")


# Crear objetos Bebida
bebida1 = Bebida("Jugo natural", 1.50, True, "Mediano")
bebida2 = Bebida("Café", 1.25, True, "Pequeño")


# Agregar productos al restaurante
mi_restaurante.agregar_producto(platillo1)
mi_restaurante.agregar_producto(platillo2)
mi_restaurante.agregar_producto(bebida1)
mi_restaurante.agregar_producto(bebida2)


# Mostrar productos registrados
mi_restaurante.mostrar_productos()