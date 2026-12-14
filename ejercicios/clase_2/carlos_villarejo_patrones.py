from abc import ABC, abstractmethod

class Descuento(ABC):
    @abstractmethod
    def aplicar(self, precio):
        pass
    
class NoDescuento(Descuento):
    def aplicar(self, precio):
        return precio

class DescuentoNormal(Descuento):
    def __init__(self, porcentaje=5):
        if porcentaje > 15:
            raise ValueError("El descuento debe ser menor que 15.")
        self.porcentaje = porcentaje

    def aplicar(self, precio):
        return precio * (1 - self.porcentaje / 100)


class DescuentoEstudiante(Descuento):
    def __init__(self, es_estudiante):
        self.es_estudiante = es_estudiante

    def aplicar(self, precio):
        if self.es_estudiante:
            return precio * 0.80
        return precio


class DescuentoVIP(Descuento):
    def __init__(self):
        self.utilizado = False

    def aplicar(self, precio):
        if not self.utilizado:
            self.utilizado = True
            return precio * 0.50

        return precio

class Producto:
    def __init__(self, nombre, precio, estrategia_descuento: Descuento = None):
        self.nombre = nombre
        self.precio = precio
        self.estrategia = estrategia_descuento if estrategia_descuento is not None else NoDescuento()


    def calcular_precio(self, descuento):
        return descuento.aplicar(self.precio)
    
tomate = Producto("Tomate", 100)
patata = Producto("Patata", 80)