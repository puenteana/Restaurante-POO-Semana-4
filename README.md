# El Fogón de Otavalo

**Estudiante** · Ana Paula Proaño Puente  
**Asignatura** · Programación Orientada a Objetos  
**Semana 4** · Organización modular de un proyecto Python

## ¿Qué hace el programa?

El sistema registra productos y clientes de un restaurante, asigna los consumos a cada cliente y muestra el detalle de su cuenta en dólares. Cada producto agregado representa una unidad. El restaurante comprueba que el cliente y el producto estén registrados antes de aceptar el consumo.

Los datos de prueba se definen en `main.py` y se conservan en memoria mientras se ejecuta el programa. La demostración se realiza en consola y no requiere introducir datos.

## Organización del proyecto

| Archivo | Responsabilidad |
| --- | --- |
| `restaurante_app/modelos/producto.py` | La clase `Producto` guarda nombre, categoría y precio. Su método `__str__` muestra el precio con dos decimales. |
| `restaurante_app/modelos/cliente.py` | La clase `Cliente` guarda nombre, mesa y pedido. Calcula el total al sumar los precios de su lista. |
| `restaurante_app/servicios/restaurante.py` | La clase `Restaurante` registra productos y clientes, valida los consumos y muestra el catálogo y las cuentas. |
| `restaurante_app/main.py` | Importa las tres clases, crea los objetos y ejecuta la demostración. |
| `README.md` | Describe el sistema y explica cómo ejecutarlo. |

## Ejecución

Con Python 3.6 o superior, abrir la terminal en la carpeta que contiene este README y ejecutar lo siguiente.

```bash
python restaurante_app/main.py
```

En Windows también se puede usar `py restaurante_app/main.py`. El proyecto utiliza únicamente funciones incluidas en Python.

## Comprobación de los resultados

| Mesa | Cliente | Consumo | Total |
| --- | --- | --- | ---: |
| 1 | Lucía | Humita ($1.50) y café ($1.00) | $2.50 |
| 2 | Diego | Tamal ($2.00) y café ($1.00) | $3.00 |

Ambos clientes consumen café. El producto se registra una sola vez en el catálogo y se agrega a cada pedido por separado.

## Reflexión

Al organizar el proyecto entendí que registrar un producto y agregarlo a un pedido son acciones distintas. El café puede estar disponible para todos, pero solo se cobra a quien lo pide. Separar las responsabilidades me permite identificar dónde realizar un cambio. Por ejemplo, si quiero modificar la presentación del precio, puedo hacerlo en Producto sin tocar el cálculo de la cuenta en Cliente. Esta división también me facilita revisar errores y reutilizar las clases en otros ejercicios.
