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
    utilizado = False

    def aplicar(self, precio):
        if not DescuentoVIP.utilizado:
            DescuentoVIP.utilizado = True
            return precio * 0.50

        return precio

class Producto:
    def __init__(self, nombre, precio, estrategia_descuento: Descuento = None):
        self.nombre = nombre
        self.precio = precio
        self.estrategia = estrategia_descuento if estrategia_descuento is not None else NoDescuento()


    def calcular_precio(self):
        return self.estrategia.aplicar(self.precio)
    
tomate = Producto("Tomate", 100)
patata = Producto("Patata", 80)
zanahoria = Producto("Zanahoria", 100, DescuentoNormal())
lechuga = Producto("Lechuga", 100, DescuentoNormal(15))
puerro = Producto("Puerro", 100, DescuentoEstudiante(True))
kiwi = Producto("kiwi", 100, DescuentoEstudiante(False))
manzana = Producto("Manzana", 100, DescuentoVIP())
pera = Producto("Pera", 100, DescuentoVIP())

lista = [tomate, patata, zanahoria, lechuga, puerro, kiwi, manzana, pera]

for i in lista: 
    print(i.calcular_precio())