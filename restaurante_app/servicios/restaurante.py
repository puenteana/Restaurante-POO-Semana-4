class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def agregar_al_pedido(self, cliente, producto):
        # Solo se aceptan clientes y productos registrados.
        if cliente in self.clientes and producto in self.productos:
            cliente.pedido.append(producto)
        else:
            print("Revise el registro del cliente y del producto.")

    def mostrar_productos(self):
        print("\nPRODUCTOS DISPONIBLES")
        for producto in self.productos:
            print(producto)

    def mostrar_cuentas(self):
        print("\nCUENTAS POR CLIENTE")
        for cliente in self.clientes:
            print(cliente)
            for producto in cliente.pedido:
                print(f"  {producto}")
            print(f"  Total: ${cliente.calcular_total():.2f}")

    def __str__(self):
        return f"RESTAURANTE {self.nombre.upper()}"
