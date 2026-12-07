"""Pruebas de integración para los endpoints CRUD de la API Flask (src/api/app.py)."""

import json
import tempfile
import unittest
from pathlib import Path

from src.api import app as api_module


class TestApiDispositivos(unittest.TestCase):
    """Comprueba todas las rutas CRUD y validaciones sobre un JSON temporal."""

    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.ruta_original = api_module.RUTA_DATOS
        self.ruta_tmp = Path(self.tmp_dir.name) / "dispositivos.json"
        datos_iniciales = [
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
        ]
        self.ruta_tmp.write_text(
            json.dumps(datos_iniciales, indent=4, ensure_ascii=False),
            encoding="utf-8",
        )
        api_module.RUTA_DATOS = self.ruta_tmp
        api_module.app.config["TESTING"] = True
        self.client = api_module.app.test_client()

    def tearDown(self):
        api_module.RUTA_DATOS = self.ruta_original
        self.tmp_dir.cleanup()

    def test_inicio(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()["estado"], "Funcionando")

    def test_obtener_todos_los_dispositivos(self):
        resp = self.client.get("/api/dispositivos")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.get_json()), 2)

    def test_obtener_dispositivo_por_id_existente_y_404(self):
        resp_ok = self.client.get("/api/dispositivos/1")
        self.assertEqual(resp_ok.status_code, 200)
        self.assertEqual(resp_ok.get_json()["nombre"], "Router-R1")

        resp_404 = self.client.get("/api/dispositivos/999")
        self.assertEqual(resp_404.status_code, 404)

    def test_crear_dispositivo_y_persistencia(self):
        nuevo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "192.168.1.5",
            "estado": "Activo",
        }
        resp = self.client.post("/api/dispositivos", json=nuevo)
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(resp.get_json()["dispositivo"]["id"], 3)

        persistidos = json.loads(self.ruta_tmp.read_text(encoding="utf-8"))
        self.assertEqual(len(persistidos), 3)
        self.assertEqual(persistidos[-1]["nombre"], "Router-R3")

    def test_crear_dispositivo_invalido_retorna_400(self):
        resp = self.client.post("/api/dispositivos", json={"nombre": "Incompleto"})
        self.assertEqual(resp.status_code, 400)

        resp_ip = self.client.post(
            "/api/dispositivos",
            json={
                "nombre": "Router-Bad",
                "tipo": "Router",
                "ip": "no-es-ip",
                "estado": "Activo",
            },
        )
        self.assertEqual(resp_ip.status_code, 400)

    def test_actualizar_dispositivo_y_errores(self):
        actualizado = {
            "nombre": "Router-R2",
            "tipo": "Router",
            "ip": "10.1.1.2",
            "estado": "Inactivo",
        }
        resp = self.client.put("/api/dispositivos/2", json=actualizado)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()["dispositivo"]["estado"], "Inactivo")

        resp_404 = self.client.put("/api/dispositivos/999", json=actualizado)
        self.assertEqual(resp_404.status_code, 404)

        resp_400 = self.client.put("/api/dispositivos/2", json={"nombre": "SoloNombre"})
        self.assertEqual(resp_400.status_code, 400)

    def test_eliminar_dispositivo_y_404(self):
        resp = self.client.delete("/api/dispositivos/1")
        self.assertEqual(resp.status_code, 200)

        resp_check = self.client.get("/api/dispositivos/1")
        self.assertEqual(resp_check.status_code, 404)

        resp_404 = self.client.delete("/api/dispositivos/999")
        self.assertEqual(resp_404.status_code, 404)


if __name__ == "__main__":
    unittest.main()
