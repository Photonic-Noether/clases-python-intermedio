import random


def reintentar(funcion):
    def wrapper(*args, **kwargs):
        for i in range(3):
            try:
                return funcion(*args, **kwargs)          
            except Exception as e:
                print(f"Intento {i+ 1} falló: {e}")  
        raise ValueError("Falló 3 veces")                  
    return wrapper


@reintentar
def prueba_inestable():
    if random.random() < 0.5:
        raise ValueError("Mala suerte")
    return "¡Funcionó!"


print(prueba_inestable())