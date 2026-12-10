class Interfaz:

    def __init__(self, Gestor):
        self.gestor = Gestor

        self.campos = {
            "libros": "autor",
            "musica": "artista",
            "peliculas": "director",
        }
    def seleccionar_tipo(self):
        print(''''
        1. Libros
        2. Música
        3. Películas''')

        opcion = input("Selecciona una categoría: ")

        tipos = {
            "1": "libros",
            "2": "musica",
            "3": "peliculas",
        }

        return tipos.get(opcion)

    def anadir(self, tipo):
        titulo = input("Título: ")
        anio = int(input("Año: "))

        campo = self.campos[tipo]
        valor = input(f"{campo.capitalize()}: ")

        clase = self.gestor.TIPOS_MULTIMEDIA[tipo]
        elemento = clase(titulo, anio, valor)

        if self.gestor.anadir(tipo, elemento):
            print("Elemento añadido correctamente")
        else:
            print("El elemento ya existe")

    def listar(self, tipo):
        elementos = self.gestor.listar(tipo)

        if not elementos:
            print("No hay elementos almacenados en la biblioteca")
        for elemento in elementos:
            print(elemento.mostrar())

    def consultar(self, tipo):
        titulo = input("Título: ")
        elemento = self.gestor.consultar(tipo, titulo)

        if elemento:
            print(elemento.mostrar())
        else:
            print("Elemento no encontrado")

    def eliminar(self, tipo):
        titulo = input("Título: ")

        if self.gestor.eliminar(tipo, titulo):
            print("Elemento eliminado")
        else:
            print("Elemento no encontrado")

    def modificar(self, tipo):
        titulo = input("Título del elemento: ")
        elemento = self.gestor.consultar(tipo, titulo)

        if elemento is None:
            print("Elemento no encontrado")
            return

        nuevos_datos = {}

        for atributo, valor in elemento.to_dict().items():
            nuevo = input(f"{atributo} [{valor}]: ")

            if nuevo:
                if atributo == "anio":
                    nuevo = int(nuevo)

                nuevos_datos[atributo] = nuevo

        if self.gestor.modificar(tipo, titulo, nuevos_datos):
            print("Elemento modificado")
        else:
            print("No se pudo modificar el elemento")

    def ejecutar(self):
        while True:
            print("""
            --- BIBLIOTECA MULTIMEDIA ---
            1. Añadir elemento
            2. Listar elementos
            3. Consultar elemento
            4. Eliminar elemento
            5. Modificar elemento
            0. Salir
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "0":
                break

            if opcion not in ["1", "2", "3", "4", "5"]:
                print("Opción incorrecta")
                continue

            tipo = self.seleccionar_tipo()

            if tipo is None:
                print("Categoría incorrecta")
                continue

            match opcion:
                case "1":
                    self.anadir(tipo)
                case "2":
                    self.listar(tipo)
                case "3":
                    self.consultar(tipo)
                case "4":
                    self.eliminar(tipo)
                case "5":
                    self.modificar(tipo)