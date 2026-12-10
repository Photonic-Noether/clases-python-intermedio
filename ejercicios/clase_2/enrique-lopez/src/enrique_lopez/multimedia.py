import abc
import json

class Multimedia(abc.ABC):
    def __init__(self, nombre: str = None):
        if nombre is None:
            self.nombre = input("Introduce el nombre: ")
        else:
            self.nombre = nombre

    @abc.abstractmethod
    def to_collect(self):
        pass

    @abc.abstractmethod
    def to_string(self):
        pass

class Libro(Multimedia):
    def __init__(self, nombre: str = None, autor: str = None, num_paginas: int = None):
        super().__init__(nombre)
        if autor is None:
            self.autor = input("Introduce el autor del libro: ")
        else:
            self.autor = autor

        if num_paginas is None:
            self.num_paginas = input("Introduce el número de páginas del libro: ")
        else:
            self.num_paginas = num_paginas

    def to_collect(self):
        return {
            "nombre": self.nombre,
            "autor": self.autor,
            "num_paginas": self.num_paginas
        }

    def to_string(self):
        return f"Nombre: {self.nombre} | Autor: {self.autor} | {self.num_paginas} páginas"

class Pelicula(Multimedia):
    def __init__(self, nombre: str, director: str, duracion: int):
        super().__init__(nombre)

        if director is None:
            self.director = input("Introduce el director de la película: ")
        else:
            self.director = director

        if duracion is None:
            self.duracion = input("Introduce la duración de la película: ")
        else:
            self.duracion = duracion

    def to_collect(self):
        return {
            "nombre": self.nombre,
            "director": self.director,
            "duracion": self.duracion
        }

    def to_string(self):
        return f"Nombre: {self.nombre} | Director: {self.director} | {self.duración}'"

class Musica(Multimedia):
    def __init__(self, nombre: str, artista: str, duracion: int):
        super().__init__(nombre)

        if artista is None:
            self.artista = input("Introduce el nombre del artista: ")
        else:
            self.artista = artista

        if duracion is None:
            self.duracion = input("Introduce la duración de la canción: ")
        else:
            self.duracion = duracion

    def to_collect(self):
        return {
            "nombre": self.nombre,
            "artista": self.artista,
            "duracion": self.duracion
        }

    def to_string(self):
        return f"Nombre: {self.nombre} | Artista: {self.artista} | {self.duración}'"

class Videojuego(Multimedia):
    def __init__(self, nombre: str, desarrollador: str, plataforma: str):
        super().__init__(nombre)

        if desarrollador is None:
            self.desarrollador = input("Introduce el nombre del desarrollador del videjuego: ")
        else:
            self.desarrollador = desarrollador

        if plataforma is None:
            self.plataforma = input("Introduce el nombre de la videoconsola: ")
        else:
            self.plataforma = plataforma

    def to_collect(self):
        return {
            "nombre": self.nombre,
            "desarrollador": self.desarrollador,
            "plataforma": self.plataforma
        }

    def to_string(self):
        return f"Nombre: {self.nombre} | Desarrollador: {self.desarrollador} | Consola: {self.plataforma}'"