# Restaurante App - Semana 9

## Descripción

Este proyecto corresponde a la Semana 9 de la asignatura Programación Orientada a Objetos. Consiste en un sistema básico para la administración de productos y usuarios de un restaurante mediante Python.

El programa permite registrar, buscar, actualizar, eliminar y listar productos. También permite registrar y listar usuarios, además de mostrar las categorías de productos sin elementos repetidos.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Componentes

* **producto.py:** contiene la clase `Producto`, con los atributos código, nombre, categoría y precio.
* **usuario.py:** contiene la clase `Usuario`, con identificación, nombre y correo.
* **restaurante.py:** contiene la clase `Restaurante`, encargada de administrar las colecciones de productos y usuarios.
* **main.py:** contiene el menú interactivo y permite al usuario utilizar las diferentes funciones del sistema.
* **README.md:** contiene la documentación general del proyecto.

## Estructuras de datos utilizadas

### Lista (list)

Se utilizan listas para almacenar los productos y usuarios registrados. Esta estructura permite agregar, buscar, actualizar y eliminar elementos durante la ejecución del programa.

### Tupla (tuple)

Se utiliza una tupla para almacenar las opciones del menú principal, debido a que estas opciones permanecen estables durante la ejecución.

### Diccionario (dict)

Se utiliza un diccionario para relacionar cada número del menú con la función correspondiente. Esto permite organizar las acciones del programa y evitar una cadena extensa de condicionales.

### Conjunto (set)

Se utiliza un conjunto para obtener las categorías de los productos registrados sin valores duplicados.

## Funcionalidades

1. Registrar producto.
2. Buscar producto.
3. Actualizar producto.
4. Eliminar producto.
5. Listar productos.
6. Registrar usuario.
7. Listar usuarios.
8. Mostrar categorías únicas.
9. Salir del sistema.

## Ejecución

Para ejecutar el proyecto se debe tener Python instalado. Desde la carpeta `restaurante_app` se ejecuta:

```bash
python main.py
```

Después se mostrará el menú principal en la consola y se podrá seleccionar cualquiera de las opciones disponibles.

## Reflexión

La selección adecuada de estructuras de datos permite organizar mejor la información y facilita el desarrollo de un programa. En este proyecto, cada estructura cumple una función específica según las necesidades del sistema. El uso de listas, tuplas, diccionarios y conjuntos permite administrar los datos de manera ordenada y mantener una mejor organización del código.

## Autor

**Nombre completo:** Kimberly Barrigas Cando.
