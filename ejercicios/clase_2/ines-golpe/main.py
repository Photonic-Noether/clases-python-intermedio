"""Interfaz única por consola: elegir tipo y acción.

Solo esta parte usa input() y print(); el resto no sabe que existe la consola.
"""

from pathlib import Path

from biblioteca import Biblioteca
from gestor import Gestor

CARPETA_DATOS = Path(__file__).parent / "datos"

MENU = """
==== BIBLIOTECA MULTIMEDIA ====
1. Añadir
2. Listar
3. Buscar por título
4. Modificar
5. Eliminar
0. Cambiar de tipo / salir
"""


def elegir_tipo(biblioteca: Biblioteca) -> str | None:
    """Pide el tipo (libros, musica...). Devuelve None para salir."""
    nombres = list(biblioteca.tipos)
    for numero, nombre in enumerate(nombres, start=1):
        print(f"{numero}. {nombre}")
    print("0. Salir")
    opcion = input("Tipo: ").strip()
    if opcion == "0":
        return None
    return nombres[int(opcion) - 1]  # ValueError / IndexError si no es válido


def anadir(biblioteca: Biblioteca, tipo: str, gestor: Gestor) -> None:
    clase = biblioteca.tipos[tipo]
    elemento = clase(input("Título: "), int(input("Año: ")))
    for campo in clase.CAMPOS:  # el formulario sale de los campos del tipo
        setattr(elemento, campo, input(f"{campo}: "))
    print("Añadido:", gestor.anadir(elemento))


def listar(gestor: Gestor) -> None:
    if not gestor.listar():
        print("No hay elementos")
    for elemento in gestor.listar():
        print(elemento)


def buscar(gestor: Gestor) -> None:
    encontrados = gestor.buscar_por_titulo(input("Texto del título: "))
    if not encontrados:
        print("Sin resultados")
    for elemento in encontrados:
        print(elemento)


def modificar(biblioteca: Biblioteca, tipo: str, gestor: Gestor) -> None:
    id = int(input("Id: "))
    elemento = gestor.buscar(id)
    if elemento is None:
        print("No existe ese id")
        return
    print(elemento)
    cambios = {}
    for campo in ("titulo", "anio", *biblioteca.tipos[tipo].CAMPOS):
        valor = input(f"{campo} (Intro = igual): ").strip()
        if valor:
            cambios[campo] = valor
    print("Modificado:", gestor.modificar(id, **cambios))


def eliminar(gestor: Gestor) -> None:
    if gestor.eliminar(int(input("Id: "))):
        print("Elemento eliminado")
    else:
        print("No existe ese id")


def main() -> None:
    biblioteca = Biblioteca(CARPETA_DATOS)
    while True:
        try:
            tipo = elegir_tipo(biblioteca)
        except (ValueError, IndexError):
            print("Tipo no válido")
            continue
        if tipo is None:
            print("¡Hasta luego!")
            return
        gestor = biblioteca.gestor(tipo)
        acciones = {
            "1": lambda: anadir(biblioteca, tipo, gestor),
            "2": lambda: listar(gestor),
            "3": lambda: buscar(gestor),
            "4": lambda: modificar(biblioteca, tipo, gestor),
            "5": lambda: eliminar(gestor),
        }
        while True:
            print(f"\n--- {tipo} ---", MENU)
            opcion = input("Opción: ").strip()
            if opcion == "0":
                break
            if opcion not in acciones:
                print("Opción no válida")
                continue
            try:
                acciones[opcion]()
            except ValueError as error:
                print(f"Ha habido un error {error.__class__.__name__}: {error}")


if __name__ == "__main__":
    main()
