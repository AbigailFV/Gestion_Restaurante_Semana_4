
# Sistema de gestión de restaurante
# Servicio encargado de administrar productos y clientes

class Restaurante:

    # Constructor para inicializar el restaurante
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Método para agregar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Método para registrar clientes
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para mostrar los productos registrados
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Método para mostrar los clientes registrados
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)
