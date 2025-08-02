# Ejercicio 1: "Fuerza de Manos"

# Descripción:
# Se modelará un sistema en el que una persona tiene dos manos, cada una con una capacidad de carga máxima. Además, la persona posee una fuerza total, que representa el peso máximo que puede levantar combinando ambas manos.

# El objetivo es determinar si una persona puede levantar un objeto de determinado peso usando una o ambas manos.

# Requisitos del programa:

# Crear una clase Mano

# Debe tener un atributo para almacenar el peso máximo que puede sostener.
# Debe contener un método para verificar si una mano puede sostener un objeto por sí sola.

# Crear una clase Persona

# Debe tener dos manos.
# Debe tener un atributo que represente su fuerza total (peso máximo que puede levantar sumando ambas manos).
# Debe incluir un método que reciba un peso y determine si la persona puede levantarlo con una sola mano o con ambas.
# Casos de prueba esperados:

# Una persona con suficiente fuerza total y con manos capaces de sostener el objeto, debe poder levantarlo.
# Si el objeto es demasiado pesado para una sola mano pero no para ambas juntas, debe levantarlo con ambas manos.
# Si el objeto excede la fuerza total de la persona, no podrá levantarlo.
# Pista:
# Usar POO para estructurar bien las clases y sus relaciones. Definir métodos que permitan tomar decisiones 
# sobre si el objeto puede levantarse o no.

print("Ejercicio 1: Fuerza de Manos")

class Mano:
    def __init__(self, pesoMaximo: float):
        self.pesoMaximo = pesoMaximo

    def puedeSostener(self, pesoObjeto: float):
        return self.pesoMaximo >= pesoObjeto
    
class Persona:
    def __init__(self, manoIzquierda: Mano, manoDerecha: Mano):
        self.manoIzquierda = manoIzquierda
        self.manoDerecha = manoDerecha
        self.fuerzaTotal = manoIzquierda.pesoMaximo + manoDerecha.pesoMaximo

    def puedeLevantar(self, pesoObjeto: float):
        if pesoObjeto <= self.fuerzaTotal:
            if self.manoIzquierda.puedeSostener(pesoObjeto) or self.manoDerecha.puedeSostener(pesoObjeto):
                return "Puede levantar el objeto con una sola mano."
            elif (self.manoIzquierda.pesoMaximo + self.manoDerecha.pesoMaximo) >= pesoObjeto:
                return "Puede levantar el objeto con ambas manos."
        return "No puede levantar el objeto."


mano1 = Mano(10.0)  
mano2 = Mano(15.0)  
persona = Persona(mano1, mano2)     
print(persona.puedeLevantar(8.0))  
print(persona.puedeLevantar(20.0))
print(persona.puedeLevantar(30.0))
print(persona.puedeLevantar(25.0))

    

