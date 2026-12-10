# Hacer un decorador que sea limitar_valor(valor)
# de forma que limite el valor que una función devuelve, a ese maximo
# por ejemplo, si limitamos a 100, y la función devuelve 1000, entonces el return debería ser de 100
import random


def limitar_valor(valor):
    def decorator(funcion):
        def wrapper():
            f = funcion()
            if f > valor:
                return valor
            else:
                return f
        return wrapper
    return decorator


@limitar_valor(100)
def numeros():
    return random.randint(98, 110)

print(numeros())