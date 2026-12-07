"""Pruebas unitarias para el módulo src/gestion_datos.py (Práctica 7-8)."""

import json
import tempfile
import unittest
from pathlib import Path

from src.gestion_datos import (
    buscar_dispositivo,
    buscar_dispositivos_por_estado,
    cargar_dispositivos,
    guardar_dispositivos,
    validar_dispositivo,
)


class TestGestionDatos(unittest.TestCase):
    """Comprueba la lectura JSON, búsqueda y validación de dispositivos de red."""

    def setUp(self):
        """Prepara datos de prueba aislados para cada caso."""
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "Router-R1",
                "tipo": "Router",
                "ip": "10.1.1.1",
                "estado": "Activo",
            },
            {
                "id": 2,
                "nombre": "Router-R2",
                "tipo": "Router",
                "ip": "10.1.1.2",
                "estado": "Activo",
            },
            {
                "id": 3,
                "nombre": "Switch-S1",
                "tipo": "Switch",
                "ip": "10.1.1.3",
                "estado": "Inactivo",
            },
        ]

    # --- 5 pruebas base (Parte 4) ---

    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado["nombre"], "Router-R1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.5",
            "estado": "Activo",
        }
        self.assertTrue(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.5",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo)

            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 3)
            self.assertEqual(resultado[0]["nombre"], "Router-R1")

    # --- Pruebas adicionales (Parte 6: mínimo 8 pruebas en total; aquí 12) ---

    def test_validar_nombre_vacio(self):
        dispositivo = {
            "nombre": "   ",
            "tipo": "Router",
            "ip": "192.168.1.5",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_vacia(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_campo_tipo_incorrecto(self):
        dispositivo = {
            "nombre": 12345,
            "tipo": "Router",
            "ip": "192.168.1.5",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_formato_invalido(self):
        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "999.168.1.5",
            "estado": "Activo",
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_no_diccionario(self):
        self.assertFalse(validar_dispositivo(["Router-R1", "10.1.1.1"]))

    def test_cargar_archivo_inexistente_lanza_error(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "inexistente.json"
            with self.assertRaises(FileNotFoundError):
                cargar_dispositivos(ruta)

    def test_guardar_y_filtrar_y_archivo_real_valido(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "copia.json"
            guardar_dispositivos(self.dispositivos, ruta)
            activos = buscar_dispositivos_por_estado(cargar_dispositivos(ruta), "Activo")
            self.assertEqual(len(activos), 2)

        reales = cargar_dispositivos()
        ids = [d["id"] for d in reales]
        self.assertEqual(len(ids), len(set(ids)), "Los IDs en dispositivos.json deben ser únicos")
        for dispositivo in reales:
            self.assertTrue(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()
