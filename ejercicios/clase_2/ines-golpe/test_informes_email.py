"""Tests del constructor de informes de email."""

import pytest
from informes_email import CInformeEmail, InformeEmail


@pytest.fixture
def constructor():
    """Constructor con lo obligatorio: asunto, un enviado, título y firma."""
    return (
        CInformeEmail()
        .crear_asunto("Informe")
        .agregar_enviado("ana@empresa.com")
        .crear_titulo("Resumen")
        .crear_firma("Ana")
    )


def test_los_metodos_devuelven_el_mismo_constructor():
    c = CInformeEmail()
    assert c.crear_asunto("Hola") is c
    assert c.agregar_parrafo("Uno") is c


def test_construir_devuelve_un_informe(constructor):
    assert isinstance(constructor.construir(), InformeEmail)


def test_valores_por_defecto(constructor):
    informe = constructor.construir()
    assert informe.introduccion is None
    assert informe.telefono is None
    assert informe.despedida == "Un saludo"
    assert informe.parrafos == []


def test_listas_con_varios(constructor):
    informe = (
        constructor.agregar_enviado("luis@empresa.com")
        .agregar_cc("a@b.com")
        .construir()
    )
    assert informe.enviados == ["ana@empresa.com", "luis@empresa.com"]
    assert informe.cc == ["a@b.com"]


@pytest.mark.parametrize("cantidad", [0, 1, 3])
def test_parrafos_variables(constructor, cantidad):
    for numero in range(cantidad):
        constructor.agregar_parrafo(f"Parrafo {numero}")
    assert len(constructor.construir().parrafos) == cantidad


def test_introduccion_opcional(constructor):
    assert "Hola" not in constructor.construir().a_html()
    assert "<p>Hola</p>" in constructor.crear_introduccion("Hola").construir().a_html()


def test_telefono_opcional(constructor):
    assert "Tel" not in constructor.construir().a_html()
    html = constructor.crear_firma("Ana", telefono="600").construir().a_html()
    assert "<p>Tel: 600</p>" in html


def test_sin_asunto_da_error():
    with pytest.raises(ValueError):
        sin_asunto = CInformeEmail().agregar_enviado("a@b.com").crear_titulo("T")
        sin_asunto.crear_firma("Ana").construir()


def test_sin_enviados_da_error():
    with pytest.raises(ValueError):
        sin_enviados = CInformeEmail().crear_asunto("A").crear_titulo("T")
        sin_enviados.crear_firma("Ana").construir()
