import json
import tempfile
import unittest

from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    def setUp(self):
        """Prepara datos de prueba para cada caso."""

        self.dispositivos = [
            {
                "id": 1,
                "nombre": "Router-R1",
                "tipo": "Router",
                "ip": "192.168.1.1",
                "estado": "Activo"
            },
            {
                "id": 2,
                "nombre": "Switch-S1",
                "tipo": "Switch",
                "ip": "192.168.1.2",
                "estado": "Activo"
            }
        ]

    def test_buscar_dispositivo_existente(self):

        resultado = buscar_dispositivo(
            self.dispositivos, 1
        )

        self.assertEqual(
            resultado["nombre"], "Router-R1"
        )

    def test_buscar_dispositivo_inexistente(self):

        resultado = buscar_dispositivo(
            self.dispositivos, 99
        )

        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):

        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.3",
            "estado": "Activo"
        }

        self.assertTrue(
            validar_dispositivo(dispositivo)
        )

    def test_validar_dispositivo_incompleto(self):

        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.3"
        }

        self.assertFalse(
            validar_dispositivo(dispositivo)
        )

    def test_cargar_dispositivos(self):

        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"

            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(
                    self.dispositivos,
                    archivo
                )

            resultado = cargar_dispositivos(ruta)

            self.assertEqual(
                len(resultado), 2
            )

            self.assertEqual(
                resultado[0]["nombre"], "Router-R1"
            )


if __name__ == "__main__":
    unittest.main()
