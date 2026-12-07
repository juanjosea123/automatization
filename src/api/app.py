"""API REST con Flask para la gestión CRUD de dispositivos de red."""

import ipaddress
import json
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False

# Localizar el archivo dispositivos.json en la raíz del proyecto
RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)

CAMPOS_OBLIGATORIOS = ("nombre", "tipo", "ip", "estado")


def cargar_dispositivos():
    """Lee los dispositivos almacenados en el archivo JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False,
        )


def validar_datos_dispositivo(datos):
    """Valida estructura JSON, campos obligatorios no vacíos y formato IPv4."""
    if not isinstance(datos, dict):
        return "Se requiere un objeto JSON válido"

    for campo in CAMPOS_OBLIGATORIOS:
        if campo not in datos:
            return f"Falta el campo obligatorio: {campo}"
        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return f"El campo {campo} no puede estar vacío"

    try:
        ipaddress.IPv4Address(datos["ip"].strip())
    except ValueError:
        return "La dirección IP no tiene un formato IPv4 válido"

    return None


@app.route("/", methods=["GET"])
def inicio():
    """Ruta principal para comprobar que el servidor Flask está en ejecución."""
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando",
    }), 200


@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    """READ: consulta todos los dispositivos registrados."""
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    """READ: consulta un dispositivo específico por su identificador."""
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200
    return jsonify({
        "error": "Dispositivo no encontrado",
    }), 404


@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    """CREATE: registra un nuevo dispositivo y conserva los cambios en JSON."""
    nuevo = request.get_json(silent=True)
    error = validar_datos_dispositivo(nuevo)
    if error:
        return jsonify({"error": error}), 400

    dispositivos = cargar_dispositivos()
    nuevo_registro = {
        "id": max([d["id"] for d in dispositivos], default=0) + 1,
        "nombre": nuevo["nombre"].strip(),
        "tipo": nuevo["tipo"].strip(),
        "ip": nuevo["ip"].strip(),
        "estado": nuevo["estado"].strip(),
    }

    dispositivos.append(nuevo_registro)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo_registro,
    }), 201


@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    """UPDATE: reemplaza los datos editables de un dispositivo existente."""
    datos = request.get_json(silent=True)
    error = validar_datos_dispositivo(datos)
    if error:
        return jsonify({"error": error}), 400

    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo["nombre"] = datos["nombre"].strip()
            dispositivo["tipo"] = datos["tipo"].strip()
            dispositivo["ip"] = datos["ip"].strip()
            dispositivo["estado"] = datos["estado"].strip()
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo,
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
    }), 404


@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    """DELETE: elimina un dispositivo existente del archivo JSON."""
    dispositivos = cargar_dispositivos()
    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)
            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente",
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado",
    }), 404


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
    )
