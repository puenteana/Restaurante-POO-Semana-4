class Producto:
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        # El precio se muestra con dos decimales en la consola.
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
