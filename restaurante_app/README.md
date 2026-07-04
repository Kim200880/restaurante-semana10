# Sistema Restaurante - Semana 6 POO

## Datos del estudiante
Nombre: Kimberly Barrigas Cando

## Descripción del proyecto
Este proyecto corresponde a un sistema básico de restaurante desarrollado en Python aplicando los principios de la Programación Orientada a Objetos.

El sistema permite registrar diferentes productos de un restaurante mediante una estructura modular, utilizando clases, objetos, herencia, encapsulación y polimorfismo.

## Estructura del proyecto

restaurante_app/
- modelos/
  - producto.py
  - platillo.py
  - bebida.py
- servicios/
  - restaurante.py
- main.py

## Herencia aplicada

Se implementó una clase padre llamada Producto, la cual contiene los atributos generales como nombre, precio y disponibilidad.

A partir de esta clase se crearon dos clases hijas:

- Platillo
- Bebida

Estas clases reutilizan los atributos principales mediante el uso de super() y agregan características propias.

## Encapsulación

El atributo precio fue protegido utilizando encapsulación:

__precio

Para acceder y modificar este valor se implementaron los métodos:

- obtener_precio()
- cambiar_precio()

El método cambiar_precio() valida que el precio ingresado sea mayor a cero.

## Polimorfismo

El polimorfismo se aplicó mediante el método:

mostrar_informacion()

Este método tiene diferentes comportamientos dependiendo si el objeto corresponde a un Platillo o una Bebida.

## Reflexión

La aplicación de los principios de la Programación Orientada a Objetos permite desarrollar proyectos mejor organizados y fáciles de mantener. La herencia ayuda a reutilizar código, la encapsulación protege la información y el polimorfismo permite crear sistemas más flexibles.