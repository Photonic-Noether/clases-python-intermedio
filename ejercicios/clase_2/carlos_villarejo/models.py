from abc import ABC, abstractmethod


class Multimedia(ABC):

    def __init__(self, titulo, anio):
        self.titulo = titulo
        self.anio = anio

    def to_dict(self):
        return vars(self).copy()

    @abstractmethod
    def mostrar(self):
        pass


class Libro(Multimedia):

    def __init__(self, titulo, anio, autor):
        super().__init__(titulo, anio)
        self.autor = autor

    def mostrar(self):
        return f"{self.titulo} ({self.anio}) - {self.autor}"


class Musica(Multimedia):

    def __init__(self, titulo, anio, artista):
        super().__init__(titulo, anio)
        self.artista = artista

    def mostrar(self):
        return f"{self.titulo} ({self.anio}) - {self.artista}"


class Pelicula(Multimedia):

    def __init__(self, titulo, anio, director):
        super().__init__(titulo, anio)
        self.director = director

    def mostrar(self):
        return f"{self.titulo} ({self.anio}) - {self.director}"