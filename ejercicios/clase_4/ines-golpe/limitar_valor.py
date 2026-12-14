"""Ejercicio: decorador que limita el valor que devuelve una función a un máximo."""

import functools


def limitar_valor(valor):
    """Decorador con argumento: limita lo que devuelve una función a un máximo.

    Args:
        valor: el máximo que puede devolver la función decorada.

    Returns:
        El decorador que se aplica a la función.
    """

    def decorador(funcion):
        @functools.wraps(funcion)
        def wrapper(*args, **kwargs):
            resultado = funcion(*args, **kwargs)  # la función calcula normal
            if resultado > valor:  # ¿se pasa del máximo?
                return valor  # sí → devuelvo el máximo
            return resultado  # no → devuelvo lo que salió

        return wrapper

    return decorador


@limitar_valor(100)
def multiplicar(n1, n2):
    """Multiplica dos números.

    Args:
        n1: primer número.
        n2: segundo número.

    Returns:
        El producto.
    """
    return n1 * n2


print(multiplicar(10, 100))  # tiene que salir 100 (sin límite sería 1000)
print(multiplicar(6, 7))  # tiene que salir 42
