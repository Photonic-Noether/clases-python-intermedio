import json


class Almacenamiento:

    def guardar(self, elementos, carpeta):
        for tipo, lista in elementos.items():
            datos = [e.trasf_diccionario() for e in lista]          
            ruta = f"{carpeta}/{tipo}.json"
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, ensure_ascii=False, indent=4)


