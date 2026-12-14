"""Ejercicio: sistema de descuentos con el patrón Estrategia.

- Sin descuento: el producto cuesta lo que cuesta.
- Descuento de tienda: 5 % por defecto, se puede cambiar hasta un máximo del 15 %.
- Descuento de estudiante: 20 %, solo para estudiantes.
- Descuento VIP: 50 % en un solo artículo; una vez usado, no se puede usar más.
"""

from abc import ABC, abstractmethod


class DescuentoNoAplicable(Exception):
    """El descuento no se puede aplicar (no es estudiante o el VIP ya se usó)."""


class Cliente:
    """Quien compra: los descuentos pueden depender de quién es."""

    def __init__(self, nombre: str, es_estudiante: bool = False) -> None:
        """Guarda los datos del cliente.

        Args:
            nombre: nombre del cliente.
            es_estudiante: True si el cliente es estudiante.
        """
        self.nombre = nombre
        self.es_estudiante = es_estudiante


# ── Interfaz ─────────────────────────────────────────────────
class IDescuento(ABC):
    """Contrato: todo descuento sabe calcular el precio final."""

    @abstractmethod
    def aplicar(self, precio: float, cliente: Cliente) -> float:
        """Devuelve el precio después de aplicar el descuento.

        Args:
            precio: precio del producto sin descuento.
            cliente: quien compra (algunos descuentos lo necesitan).

        Returns:
            El precio con el descuento aplicado.
        """


# ── Estrategias ──────────────────────────────────────────────
class SinDescuento(IDescuento):
    """Opción normal: el precio no cambia."""

    def aplicar(self, precio: float, cliente: Cliente) -> float:
        return precio


class DescuentoTienda(IDescuento):
    """Descuento de la tienda: 5 % por defecto, cambiable hasta el 15 %."""

    MAXIMO = 15

    def __init__(self, porcentaje: float = 5) -> None:
        """Crea el descuento con el porcentaje indicado.

        Args:
            porcentaje: porcentaje de descuento (de 0 a 15).
        """
        self.porcentaje = porcentaje  # pasa por el setter: se valida

    @property
    def porcentaje(self) -> float:
        """Porcentaje de descuento actual."""
        return self._porcentaje

    @porcentaje.setter
    def porcentaje(self, valor: float) -> None:
        """Cambia el porcentaje, comprobando que está entre 0 y 15.

        Args:
            valor: el nuevo porcentaje.

        Raises:
            ValueError: si es negativo o mayor que el máximo.
        """
        if not 0 <= valor <= self.MAXIMO:
            raise ValueError(
                f"El descuento de tienda debe estar entre 0 y {self.MAXIMO} %"
            )
        self._porcentaje = valor

    def aplicar(self, precio: float, cliente: Cliente) -> float:
        return precio * (1 - self.porcentaje / 100)


class DescuentoEstudiante(IDescuento):
    """Descuento del 20 %, solo para estudiantes."""

    PORCENTAJE = 20

    def aplicar(self, precio: float, cliente: Cliente) -> float:
        if not cliente.es_estudiante:
            raise DescuentoNoAplicable(
                f"{cliente.nombre} no es estudiante: no puede usar este descuento"
            )
        return precio * (1 - self.PORCENTAJE / 100)


class DescuentoVIP(IDescuento):
    """Descuento del 50 % en un solo artículo: se gasta al usarlo."""

    PORCENTAJE = 50

    def __init__(self) -> None:
        """Crea el descuento sin usar."""
        self.usado = False  # estado propio: recuerda si ya se gastó

    def aplicar(self, precio: float, cliente: Cliente) -> float:
        if self.usado:
            raise DescuentoNoAplicable("El descuento VIP ya se ha utilizado")
        self.usado = True
        return precio * (1 - self.PORCENTAJE / 100)


# ── Contexto ─────────────────────────────────────────────────
class Producto:
    """Un producto con un descuento intercambiable (inyección de dependencias)."""

    def __init__(
        self, nombre: str, precio: float, descuento: IDescuento | None = None
    ) -> None:
        """Guarda el producto y su descuento.

        Args:
            nombre: nombre del producto.
            precio: precio sin descuento.
            descuento: la estrategia de descuento; si no se da, sin descuento.
        """
        self.nombre = nombre
        self.precio = precio
        # None y se crea aquí: así cada producto tiene su propio objeto
        self.descuento = descuento if descuento is not None else SinDescuento()

    def cambiar_descuento(self, descuento: IDescuento) -> None:
        """Cambia la estrategia de descuento.

        Args:
            descuento: el nuevo descuento.
        """
        self.descuento = descuento

    def precio_final(self, cliente: Cliente) -> float:
        """Calcula el precio delegando en el descuento.

        Args:
            cliente: quien compra.

        Returns:
            El precio con el descuento, redondeado a 2 decimales.
        """
        return round(self.descuento.aplicar(self.precio, cliente), 2)


if __name__ == "__main__":
    ana = Cliente("Ana", es_estudiante=True)
    luis = Cliente("Luis")

    camiseta = Producto("Camiseta", 20)
    print("Sin descuento:", camiseta.precio_final(luis))

    tienda = DescuentoTienda()
    camiseta.cambiar_descuento(tienda)
    print("Tienda 5 %:", camiseta.precio_final(luis))
    tienda.porcentaje = 15
    print("Tienda 15 %:", camiseta.precio_final(luis))
    try:
        tienda.porcentaje = 30
    except ValueError as error:
        print(f"Ha habido un error {error.__class__.__name__}: {error}")

    camiseta.cambiar_descuento(DescuentoEstudiante())
    print("Estudiante (Ana):", camiseta.precio_final(ana))
    try:
        camiseta.precio_final(luis)
    except DescuentoNoAplicable as error:
        print(f"Ha habido un error {error.__class__.__name__}: {error}")

    vip = DescuentoVIP()
    zapatillas = Producto("Zapatillas", 80, vip)
    print("VIP 1.ª vez:", zapatillas.precio_final(luis))
    try:
        zapatillas.precio_final(luis)
    except DescuentoNoAplicable as error:
        print(f"Ha habido un error {error.__class__.__name__}: {error}")
