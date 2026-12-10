"""Ejercicio: decorador que reintenta una función cuando falla (máximo 3 veces)."""

import random


def reintentar(funcion):
    """Decorador que vuelve a llamar a la función si falla, hasta 3 veces.

    Args:
        funcion: La función que se quiere reintentar.

    Returns:
        La función wrapper (envoltorio).
    """

    def wrapper(*args, **kwargs):
        for intento in range(1, 4):  # intentos 1, 2 y 3
            try:
                resultado = funcion(*args, **kwargs)
                return resultado  # ha funcionado: no hace falta reintentar
            except ValueError as error:
                nombre_error = error.__class__.__name__
                print(f"Intento {intento}: Ha habido un error {nombre_error}: {error}")
                if intento == 3:  # era el último intento
                    print("La función ha fallado 3 veces")
                    raise  # relanza el mismo error

    return wrapper


@reintentar
def numero_aleatorio() -> int:
    """Saca un número del 1 al 10 y falla si es menor que 6.

    Returns:
        El número, si es 6 o mayor.
    """
    numero = random.randint(1, 10)
    if numero < 6:
        raise ValueError(f"ha salido {numero}, que es menor que 6")
    return numero


try:
    print(numero_aleatorio())
except ValueError as error:
    print(f"Ha habido un error {error.__class__.__name__}: {error}")
