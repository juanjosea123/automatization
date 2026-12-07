"""Módulo de gestión de datos para los dispositivos de red (lectura, consulta y validación)."""

import ipaddress
import json
from pathlib import Path
from typing import Any

RUTA_DATOS = Path(__file__).resolve().parents[1] / "data" / "dispositivos.json"
CAMPOS_OBLIGATORIOS = ("nombre", "tipo", "ip", "estado")


def cargar_dispositivos(ruta: Path | str = RUTA_DATOS) -> list[dict[str, Any]]:
    """Lee y devuelve la información almacenada en el archivo JSON de dispositivos."""
    ruta_archivo = Path(ruta)
    if not ruta_archivo.exists():
        raise FileNotFoundError(f"No se encontró el archivo de datos: {ruta_archivo}")
    with ruta_archivo.open("r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, list):
        raise ValueError("El archivo de dispositivos debe contener una lista JSON.")
    return datos


def guardar_dispositivos(
    dispositivos: list[dict[str, Any]],
    ruta: Path | str = RUTA_DATOS,
) -> None:
    """Guarda la lista de dispositivos en el archivo JSON con formato legible."""
    ruta_archivo = Path(ruta)
    ruta_archivo.parent.mkdir(parents=True, exist_ok=True)
    with ruta_archivo.open("w", encoding="utf-8") as archivo:
        json.dump(dispositivos, archivo, indent=4, ensure_ascii=False)


def buscar_dispositivo(
    dispositivos: list[dict[str, Any]],
    identificador: int,
) -> dict[str, Any] | None:
    """Busca un dispositivo por su ID numérico y lo retorna (o None si no existe)."""
    for dispositivo in dispositivos:
        if dispositivo.get("id") == identificador:
            return dispositivo
    return None


# Alias compatible con módulos posteriores
buscar_dispositivo_por_id = buscar_dispositivo


def buscar_dispositivos_por_estado(
    dispositivos: list[dict[str, Any]],
    estado: str,
) -> list[dict[str, Any]]:
    """Filtra los dispositivos cuyo estado coincide (sin distinguir mayúsculas)."""
    estado_normalizado = estado.strip().lower()
    return [
        dispositivo
        for dispositivo in dispositivos
        if str(dispositivo.get("estado", "")).strip().lower() == estado_normalizado
    ]


def validar_dispositivo(dispositivo: Any) -> bool:
    """Comprueba que el dispositivo sea un diccionario válido con campos obligatorios e IPv4."""
    if not isinstance(dispositivo, dict):
        return False

    for campo in CAMPOS_OBLIGATORIOS:
        if campo not in dispositivo:
            return False
        if not isinstance(dispositivo[campo], str):
            return False
        if not dispositivo[campo].strip():
            return False

    try:
        ipaddress.IPv4Address(dispositivo["ip"].strip())
    except ValueError:
        return False

    return True
