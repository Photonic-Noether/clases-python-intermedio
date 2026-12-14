# Tenemos que hacer un sistema de descuentos, por una parte tenemos la opción (normal) 
# de no tener ningún descuento aplicado, es un producto sin mas
# Por otra parte, podemos tener el descuento normal de la tienda, que suele ser un 5% 
# pero debe poder cambiarse, hasta un máximo de un 15% de descuento
# Por ultimo, tenemos dos descientos mas, un descuento estudiante del 20%, aplicable 
# solo a estudiantes, y un descuento VIP del 50% solo a un articulo, una vez utilizado no se puede usar mas!



from abc import ABC, abstractmethod


class IDescuento(ABC):
    @abstractmethod
    def valor_con_descuento(self, precio):
        pass

class DescuentoNormal(IDescuento):
    def valor_con_descuento(self, precio):
        return precio * 0.95

class DescuentoEstudiante(IDescuento):
    def valor_con_descuento(self, precio):
        return precio * 0.8

class DescuentoVIP(IDescuento):
    def valor_con_descuento(self, precio):
        return precio * 0.5


class Articulo:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio


class Compra:
    def __init__(self, carnet_estudiante = False):
        self.carnet_estudiante = carnet_estudiante
        self.articulos = []
        self.vip_aplicado = False
        self.gran_total = 0

    def anadir_articulo(self, nombre, precio):
        self.articulos.append(Articulo(nombre, precio))

    def total(self):
        t = 0
        for articulo in self.articulos:
            t += articulo.precio
        return t

    def aplicar_descuento(self, articulo_nombre, descuento: IDescuento = None):
        if descuento:
            if descuento.isinstance(DescuentoVIP) and not self.vip_aplicado:
                for articulo in self.articulos:
                    if articulo.nombre == articulo_nombre:
                        articulo.precio = descuento.valor_con_descuento(articulo.precio)
                        self.vip_aplicado = True
            elif not descuento.isinstance(DescuentoVIP) or (descuento.isinstance(DescuentoEstudiante) and self.carnet_estudiante):
                self.gran_total = descuento.valor_con_descuento(self.total())