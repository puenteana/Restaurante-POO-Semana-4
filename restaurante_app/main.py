from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Crear los objetos con datos de ejemplo.
    restaurante = Restaurante("El Fogón de Otavalo")
    humita = Producto("Humita", "Comida", 1.50)
    tamal = Producto("Tamal", "Comida", 2.00)
    cafe = Producto("Café", "Bebida", 1.00)
    lucia = Cliente("Lucía", 1)
    diego = Cliente("Diego", 2)

    # Registrar los productos disponibles y los clientes atendidos.
    restaurante.registrar_producto(humita)
    restaurante.registrar_producto(tamal)
    restaurante.registrar_producto(cafe)
    restaurante.registrar_cliente(lucia)
    restaurante.registrar_cliente(diego)

    # Cada llamada agrega una unidad al pedido de un cliente.
    restaurante.agregar_al_pedido(lucia, humita)
    restaurante.agregar_al_pedido(lucia, cafe)
    restaurante.agregar_al_pedido(diego, tamal)
    restaurante.agregar_al_pedido(diego, cafe)

    # Mostrar el catálogo y el detalle de cada cuenta.
    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_cuentas()


if __name__ == "__main__":
    main()
