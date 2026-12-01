"""Pruebas de integración de privacidad y flujo completo del sistema."""
import json
from datetime import date, timedelta

import pytest

from sistemarural.almacen import AlmacenJSON
from sistemarural.centro_salud import CentroSalud
from sistemarural.excepciones import DatoInvalidoError
from sistemarural.modelos import Cita, ESPECIALIDADES
from sistemarural.seguridad import GestorSeguridad


def test_el_dni_no_se_guarda_en_texto_plano(tmp_path):
    gestor = GestorSeguridad(tmp_path / "sal.bin", iteraciones=1)
    centro = CentroSalud(gestor, AlmacenJSON(tmp_path / "centro.json"))
    centro.registrar_paciente("Ana Quispe", "12345678", date(1990, 5, 4))

    contenido = (tmp_path / "centro.json").read_text(encoding="utf-8")
    datos = json.loads(contenido)

    assert "12345678" not in contenido
    assert datos["pacientes"][0]["dni_hash"] == gestor.proteger_dni("12345678")


def test_flujo_completo_registra_atencion_y_reporte(tmp_path):
    gestor = GestorSeguridad(tmp_path / "sal.bin", iteraciones=1)
    centro = CentroSalud(gestor, AlmacenJSON(tmp_path / "centro.json"))
    centro.registrar_paciente("Ana Quispe", "12345678", date(1990, 5, 4))
    cita = centro.programar_cita("12345678", ESPECIALIDADES[0], date.today())
    centro.registrar_atencion(cita.id, "Control", "Sin novedades", date.today())

    reporte = centro.reporte_semanal(date.today())
    assert reporte["total"] == 1
    assert reporte["atenciones_por_especialidad"] == {ESPECIALIDADES[0]: 1}


def test_no_permite_atender_antes_de_la_fecha_programada():
    cita = Cita(1, "hash", ESPECIALIDADES[0], date.today() + timedelta(days=5))
    with pytest.raises(DatoInvalidoError):
        cita.registrar_atencion("Control", "Anticipada", date.today())
