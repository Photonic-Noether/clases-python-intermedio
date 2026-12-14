def cache(func):
    cache = {}
    def wrapper(*args):
        if args in cache:
            print("Resultado en cache, recuperando y saliendo")
            return cache[args]
        resultado = func(*args)
        cache[args] = resultado
        return resultado

    return wrapper

@cache
def suma(a, b):
    return a + b


print(suma(1, 1))
print(suma(1, 2))
print(suma(1, 1))
print(suma(1, 2))