# Hacer un decorador que reintente una función cuando falla, hasta un máximo de 3 veces
# podéis hacer una función que falle usando números aleatorios, y raise
import random


def reintentar(funcion):
    def wrapper():
        for i in range(3):
            try:
                return funcion()
            except ValueError:
                print("La función ha fallado")
                if i == 2:
                    print("Se ha superado el número de reintentos")
    return wrapper

@reintentar
def ruleta():
    numero = random.randint(1, 10)
    if numero > 3:
        raise ValueError("Error")
    print(numero)
    return numero


ruleta()