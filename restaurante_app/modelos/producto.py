
# Sistema de gestión de restaurante
# Modelo que representa un producto del restaurante

class Producto:

    # Constructor para inicializar los atributos
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Método especial para mostrar la información
    def __str__(self):
        return f"{self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"
