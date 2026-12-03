"""Tests con pytest. Se ejecutan con:  pytest ejercicios/clase_2/ines-golpe"""

import pytest
from biblioteca import Biblioteca
from elementos import Libro, Musica, Pelicula
from gestor import Gestor
from repositorios import RepositorioJSON, RepositorioMemoria


@pytest.fixture
def gestor():
    """Gestor de libros en memoria con dos libros (sin tocar archivos)."""
    g = Gestor(RepositorioMemoria())
    g.anadir(Libro("El Quijote", 1605, autor="Cervantes", paginas=1300))
    g.anadir(Libro("La Regenta", 1884, autor="Clarín", paginas=900))
    return g


# ── Elementos ────────────────────────────────────────────────
def test_to_dict_y_from_dict_ida_y_vuelta():
    libro = Libro("Dune", 1965, id=7, autor="Herbert", paginas=600)
    assert Libro.from_dict(libro.to_dict()) == libro


def test_anio_negativo_da_error():
    with pytest.raises(ValueError):
        Pelicula("Mala", -5, director="X", duracion_min=90)


def test_anio_escrito_como_texto_se_convierte():
    assert Musica("Disco", "1999", artista="A", genero="pop").anio == 1999


# ── Gestor (CRUD) ────────────────────────────────────────────
def test_anadir_pone_ids_seguidos(gestor):
    assert [e.id for e in gestor.listar()] == [1, 2]


def test_buscar_por_id(gestor):
    assert gestor.buscar(1).titulo == "El Quijote"
    assert gestor.buscar(99) is None


def test_buscar_por_titulo_sin_mayusculas(gestor):
    assert len(gestor.buscar_por_titulo("quijote")) == 1


def test_modificar(gestor):
    libro = gestor.modificar(2, titulo="La Regenta (ed. 2)", anio="1885")
    assert libro.titulo == "La Regenta (ed. 2)"
    assert libro.anio == 1885


def test_modificar_campo_inexistente(gestor):
    with pytest.raises(AttributeError):
        gestor.modificar(1, color="rojo")


def test_eliminar(gestor):
    assert gestor.eliminar(1) is True
    assert gestor.eliminar(1) is False
    assert len(gestor) == 1


def test_ids_no_se_repiten_tras_eliminar(gestor):
    gestor.eliminar(1)
    assert gestor.anadir(Libro("Nuevo", 2020, autor="Yo", paginas=1)).id == 3


# ── JSON (tmp_path: carpeta temporal que pytest borra sola) ──
def test_json_guarda_y_vuelve_a_cargar(tmp_path):
    ruta = tmp_path / "libros.json"
    Gestor(RepositorioJSON(ruta, Libro)).anadir(
        Libro("Dune", 1965, autor="Herbert", paginas=600)
    )
    recargado = Gestor(RepositorioJSON(ruta, Libro))  # como al abrir otra vez la app
    assert recargado.buscar(1).titulo == "Dune"


def test_biblioteca_un_json_por_tipo(tmp_path):
    biblioteca = Biblioteca(tmp_path)
    biblioteca.gestor("libros").anadir(Libro("A", 2000, autor="X", paginas=1))
    biblioteca.gestor("musica").anadir(Musica("B", 2001, artista="Y", genero="rock"))
    assert (tmp_path / "libros.json").exists()
    assert (tmp_path / "musica.json").exists()
    assert not (tmp_path / "peliculas.json").exists()  # aún vacío: no se crea
