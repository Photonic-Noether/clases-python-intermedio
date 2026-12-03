"""Lógica: almacenar, consultar, modificar y eliminar elementos.

El mismo Gestor sirve para libros, música, películas... (O de SOLID):
no sabe qué tipo maneja, solo que son Elementos y que tiene un Repositorio.
"""

from elementos import Elemento
from repositorios import Repositorio


class Gestor:
    """CRUD de elementos de un tipo, sobre un repositorio.

    Attributes:
        repositorio: Dónde se guardan (JSON, memoria...): se recibe desde fuera.
        elementos: Lista de elementos cargados.
    """

    def __init__(self, repositorio: Repositorio):
        self.repositorio = repositorio  # inyección de dependencias
        self.elementos = repositorio.cargar()

    def _siguiente_id(self) -> int:
        return max((e.id or 0 for e in self.elementos), default=0) + 1

    def anadir(self, elemento: Elemento) -> Elemento:
        """Guarda un elemento nuevo y le asigna su id.

        Args:
            elemento: El elemento a guardar (sin id).

        Returns:
            El mismo elemento, ya con id.
        """
        elemento.id = self._siguiente_id()
        self.elementos.append(elemento)
        self.repositorio.guardar(self.elementos)
        return elemento

    def listar(self) -> list[Elemento]:
        """Devuelve todos los elementos."""
        return list(self.elementos)

    def buscar(self, id: int) -> Elemento | None:
        """Busca por id.

        Args:
            id: Número del elemento.

        Returns:
            El elemento, o None si no existe.
        """
        for elemento in self.elementos:
            if elemento.id == id:
                return elemento
        return None

    def buscar_por_titulo(self, texto: str) -> list[Elemento]:
        """Busca los elementos cuyo título contiene el texto (sin mayúsculas).

        Args:
            texto: Trozo del título.

        Returns:
            Lista de coincidencias (vacía si no hay ninguna).
        """
        return [e for e in self.elementos if texto.lower() in e.titulo.lower()]

    def modificar(self, id: int, **cambios) -> Elemento | None:
        """Cambia los campos indicados de un elemento.

        Args:
            id: Número del elemento.
            **cambios: Campo=valor nuevo (por ejemplo titulo="Otro").

        Returns:
            El elemento modificado, o None si no existe.

        Raises:
            AttributeError: Si se intenta cambiar un campo que no existe.
        """
        elemento = self.buscar(id)
        if elemento is None:
            return None
        permitidos = ("titulo", "anio", *elemento.CAMPOS)
        for campo, valor in cambios.items():
            if campo not in permitidos:
                raise AttributeError(f"Campo desconocido: {campo}")
            setattr(elemento, campo, valor)
        self.repositorio.guardar(self.elementos)
        return elemento

    def eliminar(self, id: int) -> bool:
        """Elimina un elemento.

        Args:
            id: Número del elemento.

        Returns:
            True si se eliminó, False si no existía.
        """
        elemento = self.buscar(id)
        if elemento is None:
            return False
        self.elementos.remove(elemento)
        self.repositorio.guardar(self.elementos)
        return True

    def __len__(self) -> int:
        return len(self.elementos)
