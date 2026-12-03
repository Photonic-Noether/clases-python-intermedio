"""Modelos: los tipos de elemento de la biblioteca (libro, música, película...).

SOLID:
- S (responsabilidad única): aquí solo se describen los datos;
  no se guarda ni se pide nada.
- O (abierto/cerrado): un tipo nuevo = una subclase nueva; no se toca el resto.
- L (sustitución de Liskov): cualquier subclase sirve donde se espera un Elemento.
"""


class Elemento:
    """Clase base de todo lo que se guarda en la biblioteca.

    Attributes:
        TIPO: Nombre del tipo (también da nombre a su archivo JSON).
        CAMPOS: Campos propios de cada tipo, además de id, titulo y anio.
        id: Número único dentro de su tipo (lo pone el gestor).
        titulo: Título del elemento.
        anio: Año de publicación o estreno.
    """

    TIPO = "elemento"
    CAMPOS: tuple[str, ...] = ()

    def __init__(self, titulo: str, anio: int, id: int | None = None, **extra):
        self.id = id
        self.titulo = titulo
        self.anio = anio
        for campo in self.CAMPOS:  # cada subclase dice qué campos tiene
            setattr(self, campo, extra.get(campo, ""))

    @property
    def anio(self) -> int:
        """Año del elemento (se valida al asignarlo)."""
        return self._anio

    @anio.setter
    def anio(self, valor) -> None:
        valor = int(valor)  # admite "1999" escrito por el usuario
        if valor < 0:
            raise ValueError("El año no puede ser negativo")
        self._anio = valor

    def to_dict(self) -> dict:
        """Convierte el elemento en diccionario (para guardarlo en JSON).

        Returns:
            Diccionario con id, titulo, anio y los campos propios.
        """
        datos = {"id": self.id, "titulo": self.titulo, "anio": self.anio}
        for campo in self.CAMPOS:
            datos[campo] = getattr(self, campo)
        return datos

    @classmethod
    def from_dict(cls, datos: dict) -> "Elemento":
        """Crea un elemento a partir de un diccionario (al leer el JSON).

        Args:
            datos: Diccionario con los campos del elemento.

        Returns:
            Un objeto de la clase desde la que se llama (Libro, Musica...).
        """
        return cls(**datos)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id}, titulo={self.titulo!r})"

    def __str__(self) -> str:
        extras = ", ".join(f"{c}: {getattr(self, c)}" for c in self.CAMPOS)
        return f"[{self.id}] {self.titulo} ({self.anio}) — {extras}"

    def __eq__(self, otro) -> bool:
        if not isinstance(otro, Elemento):
            return NotImplemented
        return self.to_dict() == otro.to_dict() and type(self) is type(otro)


class Libro(Elemento):
    TIPO = "libros"
    CAMPOS = ("autor", "paginas")


class Musica(Elemento):
    TIPO = "musica"
    CAMPOS = ("artista", "genero")


class Pelicula(Elemento):
    TIPO = "peliculas"
    CAMPOS = ("director", "duracion_min")


class Videojuego(Elemento):
    TIPO = "videojuegos"
    CAMPOS = ("plataforma", "genero")
