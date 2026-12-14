
# Sistema de gestión de restaurante
# Archivo principal de ejecución del programa

# Importación de las clases
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creación del objeto restaurante
restaurante = Restaurante("Sabores del Ecuador")

# Creación de objetos de la clase Producto
producto1 = Producto("Encebollado", "Plato principal", 3.50)
producto2 = Producto("Bolón de verde", "Desayuno", 2.50)
producto3 = Producto("Jugo de mora", "Bebida", 1.50)

# Creación de objetos de la clase Cliente
cliente1 = Cliente("María", 1)
cliente2 = Cliente("Carlos", 2)

# Registro de los productos en el restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Registro de los clientes en el restaurante
restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)

# Presentación del sistema
print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")
print("Restaurante:", restaurante.nombre)

# Mostrar la información registrada
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
