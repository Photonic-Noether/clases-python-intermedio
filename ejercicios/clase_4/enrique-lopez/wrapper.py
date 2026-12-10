# Hacer un decorador que reintente una función cuando falla, hasta un máximo de 3 veces
# podéis hacer una función que falle usando números aleatorios, y raise
import random


def reintentar(reintentos):
    def decorator(funcion):
        def wrapper():
            for i in range(reintentos):
                try:
                    return funcion()
                except ValueError:
                    print("La función ha fallado")
                    if i == reintentos - 1:
                        print("Se ha superado el número de reintentos")
        return wrapper
    return decorator

@reintentar(4)
def ruleta():
    numero = random.randint(1, 10)
    if numero > 3:
        raise ValueError("Error")
    print(numero)
    return numero


ruleta()