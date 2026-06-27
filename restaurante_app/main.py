from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante("Restaurante Sol de Oriente")
# Crear productos
producto1 = Producto("Encebollado", "Plato fuerte", 5.50, 20, True)
producto2 = Producto("Jugo de tamarindo", "Bebida", 2.00, 15, True)

# Crear clientes
cliente1 = Cliente("Aylany Cando", "2250069511", 24, True)
cliente2 = Cliente("Snayder Cando", "2250069503", 30, False)

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
print("=" * 40)
print("SISTEMA DE GESTIÓN DEL RESTAURANTE")
print("=" * 40)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()