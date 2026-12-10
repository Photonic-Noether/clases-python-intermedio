import unittest
import tempfile

from gestor import Gestor
from models import Libro


class TestGestor(unittest.TestCase):

    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.gestor = Gestor(self.carpeta.name)
        self.libro = Libro("Consider Phlebas", 1987, "Banks")


    def test_anadir(self):
        self.gestor.anadir("libros", self.libro)
        self.assertEqual(len(self.gestor.listar("libros")), 1)

    def test_eliminar(self):
        self.gestor.anadir("libros", self.libro)
        self.gestor.eliminar("libros", "Consider Phlebas")
        self.assertEqual(len(self.gestor.listar("libros")), 0)


unittest.main()