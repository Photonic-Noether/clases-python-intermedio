"""Tests con pytest.

Se ejecutan con:  pytest ejercicios/clase_2/ines-golpe/test_descuentos.py
"""

import pytest
from descuentos import (
    Cliente,
    DescuentoEstudiante,
    DescuentoNoAplicable,
    DescuentoTienda,
    DescuentoVIP,
    Producto,
    SinDescuento,
)


@pytest.fixture
def estudiante() -> Cliente:
    return Cliente("Ana", es_estudiante=True)


@pytest.fixture
def cliente() -> Cliente:
    return Cliente("Luis")


# ── Sin descuento ────────────────────────────────────────────
def test_sin_descuento_no_cambia_el_precio(cliente):
    assert Producto("Camiseta", 20, SinDescuento()).precio_final(cliente) == 20


def test_producto_sin_descuento_por_defecto(cliente):
    assert Producto("Camiseta", 20).precio_final(cliente) == 20


# ── Descuento de tienda ──────────────────────────────────────
def test_tienda_es_un_5_por_ciento_por_defecto(cliente):
    assert Producto("Camiseta", 20, DescuentoTienda()).precio_final(cliente) == 19


def test_tienda_se_puede_cambiar_hasta_15(cliente):
    tienda = DescuentoTienda()
    tienda.porcentaje = 15
    assert Producto("Camiseta", 20, tienda).precio_final(cliente) == 17


@pytest.mark.parametrize("porcentaje", [16, 50, -1])
def test_tienda_fuera_de_rango_da_error(porcentaje):
    with pytest.raises(ValueError):
        DescuentoTienda(porcentaje)


def test_tienda_cambiar_a_mas_de_15_da_error_y_no_cambia():
    tienda = DescuentoTienda(10)
    with pytest.raises(ValueError):
        tienda.porcentaje = 20
    assert tienda.porcentaje == 10


# ── Descuento de estudiante ──────────────────────────────────
def test_estudiante_tiene_un_20_por_ciento(estudiante):
    assert Producto("Libro", 25, DescuentoEstudiante()).precio_final(estudiante) == 20


def test_no_estudiante_no_puede_usarlo(cliente):
    with pytest.raises(DescuentoNoAplicable):
        Producto("Libro", 25, DescuentoEstudiante()).precio_final(cliente)


# ── Descuento VIP ────────────────────────────────────────────
def test_vip_es_un_50_por_ciento_la_primera_vez(cliente):
    assert Producto("Zapatillas", 80, DescuentoVIP()).precio_final(cliente) == 40


def test_vip_solo_se_puede_usar_una_vez(cliente):
    vip = DescuentoVIP()
    Producto("Zapatillas", 80, vip).precio_final(cliente)
    with pytest.raises(DescuentoNoAplicable):
        Producto("Gorra", 10, vip).precio_final(cliente)  # otro artículo: ya gastado


def test_cada_vip_nuevo_se_puede_usar(cliente):
    assert Producto("Gorra", 10, DescuentoVIP()).precio_final(cliente) == 5
    assert Producto("Gorra", 10, DescuentoVIP()).precio_final(cliente) == 5


# ── Contexto: cambiar de estrategia ──────────────────────────
def test_cambiar_descuento(estudiante):
    libro = Producto("Libro", 25)
    assert libro.precio_final(estudiante) == 25
    libro.cambiar_descuento(DescuentoEstudiante())
    assert libro.precio_final(estudiante) == 20
