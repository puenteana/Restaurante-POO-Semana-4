class Cliente:
    def __init__(self, nombre, mesa):
        self.nombre = nombre
        self.mesa = mesa
        # Cada cliente empieza con su propia lista vacía.
        self.pedido = []

    def calcular_total(self):
        total = 0
        for producto in self.pedido:
            total += producto.precio
        return total

    def __str__(self):
        return f"Mesa {self.mesa} | {self.nombre}"
