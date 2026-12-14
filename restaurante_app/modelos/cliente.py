
# Sistema de gestión de restaurante
# Modelo que representa un cliente del restaurante

class Cliente:

    # Constructor para inicializar los atributos
    def __init__(self, nombre, numero_mesa):
        self.nombre = nombre
        self.numero_mesa = numero_mesa

    # Método especial para mostrar la información
    def __str__(self):
        return f"Cliente: {self.nombre} | Mesa: {self.numero_mesa}"
