
# Sistema de gestión de restaurante

## Datos del estudiante

- Nombre completo: Abigail Elizabeth Figueroa Villacreses
- Asignatura: Programación Orientada a Objetos
- Semana: 4
- Tema: Organización modular de un proyecto Python aplicando POO.

## Descripción del proyecto

El presente proyecto consiste en el desarrollo de un sistema básico de gestión de restaurante denominado "Sabores del Ecuador", utilizando el lenguaje de programación Python y los fundamentos de la Programación Orientada a Objetos.

El sistema permite registrar y mostrar la información de productos y clientes mediante clases, objetos, atributos y métodos. Su estructura se encuentra organizada en diferentes módulos, con la finalidad de separar las responsabilidades y facilitar la comprensión y el mantenimiento del código.

## Estructura del proyecto

Gestion_Restaurante_Semana_4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md

## Descripción de los módulos

### producto.py

Contiene la clase Producto, encargada de representar los productos del restaurante mediante los atributos nombre, categoria y precio. Utiliza el constructor __init__() y el método especial __str__() para presentar la información de cada producto.

### cliente.py

Contiene la clase Cliente, que representa a los clientes del restaurante mediante los atributos nombre y numero_mesa. También implementa el constructor __init__() y el método especial __str__().

### restaurante.py

Contiene la clase Restaurante, responsable de administrar los productos y clientes mediante listas y métodos que permiten agregar, registrar y mostrar la información almacenada.

### main.py

Es el archivo principal del programa. Realiza las importaciones de las clases, crea los objetos correspondientes, registra los productos y clientes y ejecuta los métodos necesarios para mostrar la información del restaurante.

## Conceptos de programación aplicados

- Clases y objetos.
- Atributos y métodos.
- Constructores mediante __init__().
- Método especial __str__().
- Abstracción.
- Listas y método append().
- Ciclos for.
- Importación de módulos.
- Separación de responsabilidades.
- Organización modular del código.

## Ejecución del programa

Para ejecutar el sistema, se debe disponer de Python instalado en el equipo.

Desde la carpeta principal del proyecto, ejecutar el siguiente comando:

    python restaurante_app/main.py

El programa mostrará en la terminal los productos y clientes registrados en el restaurante.

## Reflexión personal

Durante el desarrollo de esta actividad comprendí que la organización modular permite distribuir las responsabilidades de un programa en diferentes archivos, evitando concentrar todo el código en un solo lugar.

La creación de las clases Producto, Cliente y Restaurante me permitió aplicar los conceptos de Programación Orientada a Objetos en una situación relacionada con el mundo real. Además, mediante las importaciones pude relacionar los diferentes módulos y ejecutar sus funcionalidades desde el archivo principal.

Considero que esta forma de organizar un proyecto facilita la lectura, reutilización y mantenimiento del código, permitiendo realizar futuras modificaciones sin afectar innecesariamente a los demás componentes del sistema.
