# Sistema de Restaurante

## Estudiante

Kimberly Abigail Barrigas Cando

## Descripción

Este proyecto corresponde a la Semana 8 de la asignatura Programación Orientada a Objetos. El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo ejecutado por consola. Se desarrolló utilizando una arquitectura modular y aplicando los principios SOLID.

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
│
└── README.md
```

## Responsabilidad de cada clase

### Producto
Representa la información general de los productos del restaurante e implementa el método `mostrar_informacion()`.

### Bebida
Hereda de la clase Producto y añade información específica como el tamaño y el tipo de envase.

### Cliente
Representa los datos de los clientes registrados en el sistema.

### Restaurante
Administra el registro, validación y listado de productos y clientes.

### main.py
Controla la interacción con el usuario mediante un menú por consola.

## Relación entre Producto y Bebida

La clase Bebida hereda de Producto porque una bebida es un tipo de producto. Gracias a esta relación ambos objetos pueden almacenarse en la misma colección y utilizar el método `mostrar_informacion()` mediante polimorfismo.

## Principios SOLID aplicados

### SRP (Responsabilidad Única)
Cada clase tiene una única responsabilidad.

### OCP (Abierto/Cerrado)
La clase Bebida amplía el comportamiento de Producto sin modificar la lógica principal del sistema.

### LSP (Sustitución de Liskov)
Los objetos Bebida pueden utilizarse como objetos Producto sin afectar el funcionamiento del programa.

## Ejecución

1. Abrir el proyecto en Visual Studio Code.
2. Ejecutar el archivo `main.py`.
3. Utilizar el menú para registrar y listar productos, bebidas y clientes.

## Reflexión

La aplicación de los principios SOLID permite desarrollar programas más organizados, fáciles de mantener y ampliar. Además, una estructura modular mejora la reutilización del código y facilita futuras modificaciones sin afectar el funcionamiento general del sistema.