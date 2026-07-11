# Sistema de Restaurante

## Estudiante

Kimberly Barrigas Cando.

## Descripción del sistema

Este proyecto corresponde a un sistema de gestión básica para un restaurante desarrollado en Python mediante Programación Orientada a Objetos. El sistema permite registrar, listar y buscar productos y clientes utilizando un menú interactivo ejecutado desde la consola.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

## Constructor en la clase Producto

La clase Producto utiliza el constructor `__init__()` para crear objetos a partir de los datos ingresados por el usuario, inicializando sus atributos principales.

## Uso de @property y @setter

Se utilizan los decoradores `@property` y `@setter` para controlar el acceso a los atributos del producto y validar que el nombre, la categoría y el precio cumplan con las condiciones establecidas.

## Uso de @dataclass

La clase Cliente fue implementada con `@dataclass`, lo que facilita la creación de objetos y reduce la cantidad de código necesario para definir sus atributos.

## Menú interactivo

El sistema permite:

- Registrar productos.
- Listar productos.
- Buscar productos.
- Registrar clientes.
- Listar clientes.
- Buscar clientes.
- Salir del programa.

## Reflexión

El desarrollo de este proyecto permitió comprender cómo la Programación Orientada a Objetos facilita la organización del código mediante clases y objetos. Además, se evidenció la importancia de crear objetos dinámicamente a partir de datos ingresados por el usuario, utilizando constructores, propiedades y una estructura modular que mejora la legibilidad y el mantenimiento del sistema.