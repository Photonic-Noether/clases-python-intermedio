import json
from pathlib import Path
from models import Libro, Musica, Pelicula


class Gestor:
    TIPOS_MULTIMEDIA = {
        "libros": Libro,
        "musica": Musica,
        "peliculas": Pelicula,
    }

    def __init__(self, carpeta="datos"):
        self.carpeta = Path(carpeta)
        self.carpeta.mkdir(exist_ok=True, parents=True)

        self.elementos = {
            tipo: [] for tipo in self.TIPOS_MULTIMEDIA
        }

        self.cargar()

    def anadir(self, tipo, elemento):
        if self.consultar(tipo, elemento.titulo):
            return False

        self.elementos[tipo].append(elemento)
        self.guardar(tipo)
        return True

    def listar(self, tipo):
        return self.elementos[tipo]

    def consultar(self, tipo, titulo):
        for elemento in self.elementos[tipo]:
            if elemento.titulo.lower() == titulo.lower():
                return elemento

        return None

    def eliminar(self, tipo, titulo):
        elemento = self.consultar(tipo, titulo)

        if elemento is None:
            return False

        self.elementos[tipo].remove(elemento)
        self.guardar(tipo)
        return True

    def modificar(self, tipo, titulo, nuevos_datos):
        elemento = self.consultar(tipo, titulo)

        if elemento is None:
            return False

        nuevo_titulo = nuevos_datos.get("titulo", titulo)
        existente = self.consultar(tipo, nuevo_titulo)

        if existente and existente != elemento:
            return False

        for atributo, valor in nuevos_datos.items():
            if hasattr(elemento, atributo):
                setattr(elemento, atributo, valor)

        self.guardar(tipo)
        return True

    def guardar(self, tipo):
        ruta = self.carpeta / f"{tipo}.json"

        datos = [
            elemento.to_dict()
            for elemento in self.elementos[tipo]
        ]

        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    def cargar(self):
        for tipo, clase in self.TIPOS_MULTIMEDIA.items():
            ruta = self.carpeta / f"{tipo}.json"

            if ruta.exists():
                with open(ruta, "r", encoding="utf-8") as archivo:
                    datos = json.load(archivo)

                self.elementos[tipo] = [
                    clase(**elemento) for elemento in datos
                ]