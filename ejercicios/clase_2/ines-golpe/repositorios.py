"""Persistencia: dónde y cómo se guardan los elementos.

SOLID:
- S: guardar/leer es una responsabilidad aparte del gestor.
- I (segregación de interfaces): la interfaz solo pide dos métodos, cargar y guardar.
- D (inversión de dependencias): el gestor depende de Repositorio (la abstracción),
  no de RepositorioJSON. Por eso en los tests se usa RepositorioMemoria.
"""

import json
from abc import ABC, abstractmethod
from pathlib import Path

from elementos import Elemento


class Repositorio(ABC):
    """Interfaz: cualquier forma de guardar elementos tiene que cumplir esto."""

    @abstractmethod
    def cargar(self) -> list[Elemento]:
        """Devuelve todos los elementos guardados."""

    @abstractmethod
    def guardar(self, elementos: list[Elemento]) -> None:
        """Guarda todos los elementos."""


class RepositorioJSON(Repositorio):
    """Guarda los elementos de UN tipo en su propio archivo JSON.

    Attributes:
        ruta: Ruta del archivo (por ejemplo, datos/libros.json).
        clase: Clase de los elementos (Libro, Musica...) para reconstruirlos.
    """

    def __init__(self, ruta: str | Path, clase: type[Elemento]):
        self.ruta = Path(ruta)
        self.clase = clase

    def cargar(self) -> list[Elemento]:
        if not self.ruta.exists():
            return []
        with open(self.ruta, encoding="utf-8") as archivo:
            return [self.clase.from_dict(d) for d in json.load(archivo)]

    def guardar(self, elementos: list[Elemento]) -> None:
        self.ruta.parent.mkdir(parents=True, exist_ok=True)  # crea datos/ si falta
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            json.dump(
                [e.to_dict() for e in elementos], archivo, ensure_ascii=False, indent=4
            )


class RepositorioMemoria(Repositorio):
    """Guarda en una lista (sin archivos). Útil para los tests."""

    def __init__(self) -> None:
        self._elementos: list[Elemento] = []

    def cargar(self) -> list[Elemento]:
        return list(self._elementos)

    def guardar(self, elementos: list[Elemento]) -> None:
        self._elementos = list(elementos)
