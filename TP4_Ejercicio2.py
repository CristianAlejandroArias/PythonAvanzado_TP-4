# Ejercicio 2: "Sistema de Compra y Envío de Productos"

# Descripción:
# Se requiere un sistema de compra y venta de productos, donde los usuarios puedan elegir entre diferentes métodos de entrega.

# Cada tipo de servicio de entrega tiene sus propias características, como el costo del envío y el tiempo estimado de entrega.

# Objetivo:
# Diseñar un sistema flexible donde, si en el futuro se agregan nuevos métodos de entrega, no sea necesario modificar el código existente.

# Requisitos del programa:

# Crear una clase Producto

# Debe contener atributos como nombre y precio.
# Crear una clase Pedido

# Debe permitir asociar un producto con un método de envío.
# Debe poder calcular el costo total sumando el precio del producto y el costo del envío.
# Debe poder mostrar el tiempo estimado de entrega según el tipo de envío seleccionado.
# Debe implementar un método especial (__str__) que dé formato legible al pedido para su almacenamiento.
# Persistencia de datos:

# Se debe usar un método estático para registrar los pedidos en un archivo externo.

# Puede ser un archivo .txt o .json (a elección del programador).

# El método debe recibir un pedido y guardar sus datos utilizando el __str__ o convertirlos a formato adecuado para JSON.


# Diferentes tipos de envío

# Crear al menos tres métodos de entrega distintos, por ejemplo:
# Envío estándar: Económico, pero demora más.
# Envío express: Más caro, pero entrega rápida.
# Envío personalizado: Puede tener un costo variable dependiendo de la distancia.
# Casos de prueba esperados:

# Un usuario debe poder elegir el tipo de envío.
# El sistema debe calcular el costo total correctamente.
# Si en el futuro se agregan nuevos métodos de envío, el código debe seguir funcionando sin cambios.
# Pista:
# Organizar el código usando clases y herencia para estructurar los distintos tipos de envío. Asegurar que el sistema sea escalable, permitiendo agregar más opciones sin alterar las clases existentes.
from abc import ABC, abstractmethod
import json

print("Ejercicio 2: Sistema de Compra y Envío de Productos")

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

class MetodoEnvio(ABC):
    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def tiempo_entrega(self):
        pass

    @abstractmethod
    def nombre(self):
        pass

class EnvioEstandar(MetodoEnvio):
    def calcular_costo(self):
        return 5000.0

    def tiempo_entrega(self):
        return "5-7 días"

    def nombre(self):
        return "Envío Estándar"

class EnvioExpress(MetodoEnvio):
    def calcular_costo(self):
        return 15000.0

    def tiempo_entrega(self):
        return "1-2 días"

    def nombre(self):
        return "Envío Express"

class EnvioPersonalizado(MetodoEnvio):
    def __init__(self, distancia_km):
        self.distancia_km = distancia_km

    def calcular_costo(self):
        return 75 * self.distancia_km

    def tiempo_entrega(self):
        return f"{self.distancia_km // 50 + 1} días aprox."

    def nombre(self):
        return "Envío Personalizado"


class Pedido:
    def __init__(self, producto, metodo_envio):
        self.producto = producto
        self.metodo_envio = metodo_envio

    def costo_total(self):
        return self.producto.precio + self.metodo_envio.calcular_costo()

    def tiempo_est_entrega(self):
        return self.metodo_envio.tiempo_entrega()

    def __str__(self):
        return (
            f"Producto: {self.producto.nombre}\n"
            f"Precio: ${self.producto.precio:.2f}\n"
            f"Método de envío: {self.metodo_envio.nombre()}\n"
            f"Costo envío: ${self.metodo_envio.calcular_costo():.2f}\n"
            f"Costo total: ${self.costo_total():.2f}\n"
            f"Tiempo estimado de entrega: {self.tiempo_est_entrega()}"
        )



    @staticmethod
    def guardar_en_json(pedido, archivo='pedidos.json'):
        try:
            with open(archivo, 'r') as f:
                datos = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            datos = []

        datos.append({
            'producto': pedido.producto.nombre,
            'precio_producto': pedido.producto.precio,
            'metodo_envio': pedido.metodo_envio.nombre(),
            'costo_envio': pedido.metodo_envio.calcular_costo(),
            'costo_total': pedido.costo_total(),
            'tiempo_entrega': pedido.tiempo_est_entrega()
        })

        with open(archivo, 'w') as f:
            json.dump(datos, f, indent=4)


producto1 = Producto("Auriculares Bluetooth", 50000.0)
producto2 = Producto("Monitor 24''", 150000.0)

envio1 = EnvioEstandar()
envio2 = EnvioExpress()
envio3 = EnvioPersonalizado(distancia_km=120)

pedido1 = Pedido(producto1, envio1)
pedido2 = Pedido(producto2, envio3)

print(pedido1)
print("\n---\n")
print(pedido2)

Pedido.guardar_en_json(pedido1)
Pedido.guardar_en_json(pedido2)
