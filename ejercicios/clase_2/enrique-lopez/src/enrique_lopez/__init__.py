# Desarrollar mediante clases y orientación a objetos un gestor de biblioteca multimedia (libros, música, peliculas, videojuegos, ...)
# se debe de poder almacenar, consultar, eliminar, modificar, etc... cada uno de estos elementos mediante un gestor
# además deberíamos de poder guardar esta info en jsons (por ejemplo uno para música, otro para libros, etc...)
# todo mediante una única interfaz sencilla
# pull request a rama Clase_2
# recordad los principios SOLID!!
# Reto extra: al final cuando terminéis, usad la AI para hacer una review final para ver que puede mejorar (copilot es gratis en su modelo pequeñito)
# Reto extra: usar precommit con mypy, pytest y ruff
 

from pprint import pprint

from . import ficheros
from . import multimedia


def consultar():
    data = ""
    print("Las listas presentes son: libros; musica; peliculas; videojuegos")
    try:
        seleccion = input("Elige una opción: ")
    except ValueError:
        print("Introduce un valor válido.")
    else:
        data = ficheros.importar_fichero(seleccion) or ""

        if data == "":
            return seleccion, "-- NO HAY DATOS --"
        else:
            return seleccion, data

def agregar():
    cod, data = consultar()

    match cod:
        case "libros":
            nuevo_elem = multimedia.Libro()
        case "musica":
            nuevo_elem = multimedia.Musica()
        case "peliculas":
            nuevo_elem = multimedia.Pelicula()
        case "videojuegos":
            nuevo_elem = multimedia.Videojuego()

    data.append(nuevo_elem.to_collect())
    ficheros.exportar_fichero(cod, data)

    return cod, "-- ELEMENTO AGREGADO --"


def eliminar():
    cod, data = consultar()

    elemento_eliminar = input("Escribe el nombre del elemento a eliminar: ")

    for i, d in enumerate(data):
        if d["nombre"] == elemento_eliminar:
            data.pop(i)
            ficheros.exportar_fichero(cod, data)
            return cod, "-- ELEMENTO ELIMINADO --"

    return cod, "No se encontró ningún elemento para eliminar"

def modificar():
    cod, data = consultar()
    
    elemento_modificar = input("Escribe el nombre del elemento a modificar: ")

    for i, d in enumerate(data):
        if d["nombre"] == elemento_modificar:
            match cod:
                case "libros":
                    nuevo_elem = multimedia.Libro()
                case "musica":
                    nuevo_elem = multimedia.Musica()
                case "peliculas":
                    nuevo_elem = multimedia.Pelicula()
                case "videojuegos":
                    nuevo_elem = multimedia.Videojuego()
            data[i] = nuevo_elem.to_collect()

            ficheros.exportar_fichero(cod, data)

            return cod, "-- ELEMENTO MODIFICADO --"

    return cod, "No se encontró ningún elemento para modificar"

def main() -> None:
    opciones = {
        1: ("Consultar", consultar),
        2: ("Agregar elemento", agregar),
        3: ("Eliminar elemento", eliminar),
        4: ("Modificar elemento", modificar),
        5: ("Salir", None)
    }

    while True:
        print("\nMenú principal")

        for numero, (texto, accion) in opciones.items():
            print(f"{numero}. {texto}")

        try:
            seleccion = int(input("Elige una opción: "))
        except ValueError:
            print("Introduce un número válido.")
            continue

        if seleccion not in opciones:
            print("La opción no existe.")
            continue

        texto, accion = opciones[seleccion]

        if accion is None:
            print("Programa finalizado.")
            quit()

        cod, ret = accion()
        pprint(ret)

main()