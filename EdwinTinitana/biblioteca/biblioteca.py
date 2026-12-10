from collections import defaultdict

from almacenamiento import Almacenamiento


class Biblioteca:
    def __init__(self, almacenamiento: Almacenamiento):
        self.elementos = defaultdict(list)
        self.siguiente_id = 1
        self.almacenamiento = almacenamiento

    def agregar(self, elemento):
        tipo = type(elemento).__name__
        elemento.id = self.siguiente_id
        self.elementos[tipo].append(elemento)
        self.siguiente_id += 1

    
    def lista(self):
        for tipo , elementos in self.elementos.items():
            print(f"\n{tipo}:")
            for elemento in elementos:
                print(f"  {elemento.trasf_diccionario()}")
    def buscar_titulo (self, titulo):
        encontrado = False
        for elementos in self.elementos.values():
            for elemento in elementos:
                if elemento.titulo == titulo:
                    encontrado = True
                    print(f"  {elemento.trasf_diccionario()}")
        if not encontrado:
            print(f"No se a encontrado ningun elemento con el título {titulo}")

    def buscar_id (self, id):
        for elementos in self.elementos.values():
            for elemento in elementos:
                if elemento.id == id:
                    return elemento
        return None

    def modificar(self, id, campo, valor):
        elemento = self.buscar_id(id)
        if elemento:
            setattr(elemento, campo, valor)
        else:
            print(f"No se ha encontrado ningún elemento con el id {id}")
    
    def eliminar(self, id):
        elemento = self.buscar_id(id)
        if elemento:
            tipo = type(elemento).__name__
            self.elementos[tipo].remove(elemento)
        else:
            print(f"No se ha encontrado ningún elemento con el id {id}")

    def guardar(self, carpeta):
        self.almacenamiento.guardar(self.elementos,carpeta)