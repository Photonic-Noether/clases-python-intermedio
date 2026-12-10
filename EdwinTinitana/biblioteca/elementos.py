from abc import ABC, abstractmethod


class Elemento(ABC):
    def __init__(self, titulo, anio):
        self.titulo = titulo
        self.anio = anio
        self.id = None
    @abstractmethod
    def trasf_diccionario(self):
        pass


   
class Libro(Elemento):
    def __init__(self, titulo, anio, autor):
        super().__init__(titulo, anio)   
        self.autor = autor   

    def trasf_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio
        }

class Pelicula(Elemento):
    def __init__(self, titulo, anio, director):
        super().__init__(titulo, anio)   
        self.director = director
        
    def trasf_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "director": self.director,
            "anio": self.anio
        }
class Cancion(Elemento):
    def __init__(self, titulo, anio, artista):
        super().__init__(titulo, anio)   
        self.artista = artista
        
    def trasf_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "artista": self.artista,
            "anio": self.anio
        }
