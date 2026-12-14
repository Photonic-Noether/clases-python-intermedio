"""Ejercicio difícil: decorador que guarda resultados para no recalcular."""

import functools


def cache(funcion):
    """Decorador que no vuelve a ejecutar la función si los argumentos se repiten.

    Args:
        funcion: la función que se va a decorar.

    Returns:
        La función wrapper, que consulta la memoria antes de calcular.
    """
    memoria = {}  # la "libreta": fuera del wrapper para que no se vacíe

    @functools.wraps(funcion)
    def wrapper(*args):
        if args in memoria:  # ¿ya lo sé?
            return memoria[args]  # sí → lo devuelvo sin calcular
        resultado = funcion(*args)  # no → calculo
        memoria[args] = resultado  # lo apunto en la libreta
        return resultado

    return wrapper


@cache
def sumar(n1, n2):
    """Suma dos números.

    Args:
        n1: primer número.
        n2: segundo número.

    Returns:
        La suma.
    """
    print(f"Calculando {n1} + {n2}...")  # para ver cuándo se calcula de verdad
    return n1 + n2


print(sumar(1, 2))  # 1.ª vez: sale "Calculando 1 + 2..." y 3
print(sumar(1, 2))  # 2.ª vez: solo 3 (no se calcula)
