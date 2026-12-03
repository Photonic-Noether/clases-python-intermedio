"""La biblioteca: un gestor por tipo, cada uno con su archivo JSON."""

from pathlib import Path

from elementos import Elemento, Libro, Musica, Pelicula, Videojuego
from gestor import Gestor
from repositorios import RepositorioJSON

TIPOS: list[type[Elemento]] = [Libro, Musica, Pelicula, Videojuego]


class Biblioteca:
    """Agrupa los gestores: libros.json, musica.json, peliculas.json...

    Attributes:
        tipos: Diccionario nombre del tipo → su clase (Libro, Musica...).
        gestores: Diccionario nombre del tipo → su Gestor.
    """

    def __init__(self, carpeta: str | Path, tipos: list[type[Elemento]] = TIPOS):
        carpeta = Path(carpeta)
        self.tipos = {clase.TIPO: clase for clase in tipos}
        self.gestores = {
            clase.TIPO: Gestor(RepositorioJSON(carpeta / f"{clase.TIPO}.json", clase))
            for clase in tipos
        }

    def gestor(self, tipo: str) -> Gestor:
        """Devuelve el gestor de un tipo (KeyError si el tipo no existe)."""
        return self.gestores[tipo]
