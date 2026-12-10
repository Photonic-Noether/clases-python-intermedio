from almacenamiento import Almacenamiento
from biblioteca import Biblioteca
from elementos import Cancion, Libro, Pelicula

biblioteca = Biblioteca(Almacenamiento())


biblioteca.agregar(Libro("El Quijote", 1605, "Cervantes"))                  
biblioteca.agregar(Libro("Dune", 1965, "Frank Herbert"))                    
biblioteca.agregar(Pelicula("Dune", 2021, "Denis Villeneuve"))               
biblioteca.agregar(Pelicula("Matrix", 1999, "Wachowski"))                   
biblioteca.agregar(Cancion("Bohemian Rhapsody", 1975, "Queen"))              


print("********** BIBLIOTECA INICIAL **********")
biblioteca.lista()


print("\n********** BUSCAR 'Dune' **********")
biblioteca.buscar_titulo("Dune")      

print("\n********** BUSCAR 'Titanic' **********")
biblioteca.buscar_titulo("Titanic")  

print("\n********** BUSCAR id 5 **********")
elemento = biblioteca.buscar_id(5)
print(f"  {elemento.trasf_diccionario()}")


print("\n********** MODIFICAR **********")
biblioteca.modificar(1, "autor", "Miguel de Cervantes")
biblioteca.modificar(4, "director", "Lana y Lilly Wachowski")
biblioteca.modificar(99, "titulo", "No existe")   
biblioteca.lista()

print("\n********** ELIMINAR id 2 (libro Dune) **********")
biblioteca.eliminar(2)
biblioteca.eliminar(99)   
biblioteca.lista()

print("\n********** GUARDAR **********")
biblioteca.guardar("F:/Python_Curso/Python_Intermedio/clases-python-intermedio/EdwinTinitana/biblioteca/datos")
print("Guardado en la carpeta 'datos'")