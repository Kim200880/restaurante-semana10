# RESTAURANTE APP – SEMANA 10

**Estudiante:** KIMBERLY ABIGAIL BARRIGAS CANDO
**Asignatura:** Programación Orientada a Objetos
**Semana:** 10

## Descripción del proyecto

Este proyecto corresponde a la evolución de **restaurante_app**, un sistema desarrollado en Python para administrar productos y usuarios de un restaurante. En la Semana 10 se incorporó la persistencia de productos mediante un archivo JSON, permitiendo conservar la información aunque el programa sea cerrado.

El sistema permite registrar, buscar, actualizar, eliminar y listar productos. También conserva las funcionalidades relacionadas con los usuarios y permite visualizar las categorías de los productos registrados.

## Estructura del proyecto

```text
restaurante_app/
├── datos/
│   └── productos.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Responsabilidad de los componentes

* **producto.py:** contiene la clase `Producto`, sus atributos, validaciones y el método utilizado para convertir cada producto en un diccionario.
* **usuario.py:** contiene la clase `Usuario` y la información correspondiente a los usuarios del sistema.
* **restaurante.py:** administra las operaciones de registro, búsqueda, actualización, eliminación y listado.
* **archivo_servicio.py:** realiza la lectura y escritura de los productos mediante el archivo JSON.
* **productos.json:** almacena permanentemente la información de los productos registrados.
* **main.py:** contiene el menú principal y coordina la interacción entre el usuario, el restaurante y el servicio de archivos.

## Persistencia con JSON

La persistencia se implementó mediante el archivo `datos/productos.json`. Cuando se registra, actualiza o elimina un producto, la colección actual se convierte en una lista de diccionarios y se guarda utilizando `json.dump()`.

Al iniciar nuevamente el programa, se utiliza `json.load()` para recuperar la información almacenada. Posteriormente, cada registro válido es convertido nuevamente en un objeto de la clase `Producto`.

De esta manera, los productos no se pierden cuando finaliza la ejecución del programa.

## Flujo de carga

1. Se inicia `main.py`.
2. Se crea el servicio encargado del archivo.
3. Se lee `productos.json`.
4. Se recuperan los datos almacenados.
5. Los registros válidos se convierten nuevamente en objetos `Producto`.
6. Los productos son incorporados al servicio `Restaurante`.
7. El sistema muestra el menú y permite trabajar normalmente con los productos recuperados.

## Flujo de guardado

Cuando se registra, actualiza o elimina correctamente un producto, el sistema obtiene la colección actual de productos. Cada objeto se convierte en un diccionario y posteriormente la información se almacena en `productos.json`.

Esto permite mantener actualizado el archivo de acuerdo con los cambios realizados durante la ejecución.

## Manejo de excepciones

Para evitar que errores relacionados con los archivos o con los datos provoquen el cierre inesperado del programa, se implementó el control de diferentes excepciones:

* `FileNotFoundError`: permite iniciar con una colección vacía si el archivo todavía no existe.
* `json.JSONDecodeError`: controla un archivo que no contiene un formato JSON válido.
* `PermissionError`: controla problemas de permisos durante la lectura o escritura.
* `KeyError`: identifica registros que no contienen todos los datos requeridos.
* `ValueError`: controla valores incorrectos durante la creación o modificación de productos.

## Ejecución del programa

Para ejecutar el sistema se debe iniciar el archivo:

```bash
python restaurante_app/main.py
```

Al ejecutarlo se presenta un menú con las siguientes opciones:

1. Registrar producto.
2. Buscar producto.
3. Actualizar producto.
4. Eliminar producto.
5. Listar productos.
6. Registrar usuario.
7. Listar usuarios.
8. Mostrar categorías.
9. Salir.

## Comprobación de persistencia

Para comprobar el funcionamiento de la persistencia se registró un producto desde el menú y se verificó que su información apareciera correctamente en `productos.json`.

Posteriormente, se cerró el programa y se volvió a ejecutar. Al seleccionar la opción de listar productos, el producto registrado anteriormente continuaba disponible, demostrando que la información había sido recuperada desde el archivo JSON.

También se realizaron pruebas de actualización y eliminación. Después de cada operación se verificó que `productos.json` reflejara correctamente los cambios realizados.

## Conclusión

La implementación realizada en la Semana 10 permitió incorporar persistencia al sistema sin reemplazar el uso de objetos de la clase `Producto`. La separación entre la lógica del restaurante y el manejo del archivo JSON mantiene una estructura modular y facilita la organización del programa.

Además, el manejo de excepciones permite responder de manera controlada ante problemas relacionados con archivos o datos inválidos, logrando que el sistema sea más estable durante su ejecución.
