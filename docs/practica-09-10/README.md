# Practica 9-10: Desarrollo de API REST con Flask para dispositivos de red

**Asignatura:** Automatizacion de Infraestructura Digital I  
**Grupo:** 3IRI3V  
**Equipo:**
- Emilio Adrian Estrada Arenas
- Fernando Alejandro Hernandez Martinez
- Juan Jose Aviles Gutierrez
- Angel Emiliano Castillo Carreon
- Victor Yael Lazcano Zuniga

**Repositorio:** https://github.com/Rubijwihek/automatizacion-redes

---

## 1. Objetivo de la API
Hacer una API REST funcional usando **Flask** en Python para poder consultar, agregar, modificar y borrar los dispositivos de red del proyecto `automatizacion-redes`, guardando todos los cambios en el archivo `data/dispositivos.json`.

## 2. Tecnologias utilizadas
- **Python 3.11.9** para programar el servidor y las pruebas.
- **Flask 3.1.3** para crear las rutas HTTP y responder en JSON.
- **JSON** para guardar y mandar la informacion de los dispositivos.
- **`unittest`** para correr las pruebas unitarias.
- **Visual Studio Code y GitHub** para programar y llevar control de versiones.

## 3. Estructura de archivos
```text
automatizacion-redes/
├── src/
│   ├── api/
│   │   └── app.py
│   ├── gestion_datos.py
│   └── prueba_gestion.py
├── data/
│   └── dispositivos.json
├── tests/
│   ├── test_gestion_datos.py
│   └── test_api.py
├── docs/
│   ├── practica-03/
│   ├── practica-07/
│   └── practica-08/
│       └── README.md
└── requirements.txt
```

- `app.py`: tiene el servidor Flask, los endpoints y las operaciones CRUD.
- `gestion_datos.py`: tiene las funciones de lectura, busqueda y validacion de la practica pasada.
- `dispositivos.json`: guarda la lista de dispositivos de red.
- `requirements.txt`: guarda las librerias instaladas en el entorno virtual (incluyendo Flask).

## 4. Como instalar dependencias
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -c "import flask; print('Flask instalado correctamente')"
```

## 5. Como ejecutar Flask
Desde la raiz del proyecto con el `.venv` activado:
```powershell
python src/api/app.py
```
Luego se abre en `http://127.0.0.1:5000/`.

Para correr las pruebas unitarias:
```powershell
python -m unittest discover -s tests -v
```

## 6. Descripcion de los endpoints

| Metodo | Endpoint | Operacion | Codigos | Descripcion |
| :--- | :--- | :--- | :--- | :--- |
| GET | `/` | Prueba | 200 | Revisa que la API este corriendo |
| GET | `/api/dispositivos` | Read | 200 | Regresa todos los dispositivos del JSON |
| GET | `/api/dispositivos/<id>` | Read | 200 / 404 | Busca un solo dispositivo por su ID |
| POST | `/api/dispositivos` | Create | 201 / 400 | Valida el JSON y registra un dispositivo nuevo |
| PUT | `/api/dispositivos/<id>` | Update | 200 / 400 / 404 | Actualiza los datos de un dispositivo por ID |
| DELETE | `/api/dispositivos/<id>` | Delete | 200 / 404 | Elimina un dispositivo del archivo JSON |

## 7. Explicacion de las operaciones CRUD
- **Create (POST):** recibe el JSON con `request.get_json()`, revisa que vengan `nombre`, `tipo`, `ip` y `estado` sin estar vacios y que la IP sea valida, calcula el siguiente `id` y lo guarda en `dispositivos.json`.
- **Read (GET):** lee el archivo con `cargar_dispositivos()` y lo manda con `jsonify()`. Si piden un ID que no existe regresa `404`.
- **Update (PUT):** busca el dispositivo por su ID, valida que el JSON venga completo y reemplaza sus datos guardando el cambio en el archivo.
- **Delete (DELETE):** busca el registro por ID, lo quita de la lista y guarda el archivo actualizado.

## 8. Ejemplos de solicitudes y respuestas

**GET `/`** (`200 OK`):
```json
{
    "estado": "Funcionando",
    "mensaje": "API de automatizacion de redes"
}
```

**POST `/api/dispositivos`** (`201 Created`):
```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Activo"
}
```
Respuesta:
```json
{
    "mensaje": "Dispositivo registrado correctamente",
    "dispositivo": {
        "id": 4,
        "nombre": "Router-R3",
        "tipo": "Router",
        "ip": "192.168.1.5",
        "estado": "Activo"
    }
}
```

**PUT `/api/dispositivos/4`** (`200 OK`):
```json
{
    "nombre": "Router-R3",
    "tipo": "Router",
    "ip": "192.168.1.5",
    "estado": "Inactivo"
}
```

**DELETE `/api/dispositivos/5`** (`200 OK`):
```json
{
    "mensaje": "Dispositivo eliminado correctamente"
}
```

## 9. Evidencias de ejecucion
- Se instalo Flask 3.1.3 en `.venv` y se genero `requirements.txt`.
- Se probaron todas las rutas (`GET`, `POST`, `PUT` y `DELETE`), los errores `400` y `404`, y se reinicio Flask comprobando que `Router-R3` (`id: 4`, `Inactivo`) siguio guardado en `data/dispositivos.json`.
- Se ejecutaron las pruebas unitarias con `python -m unittest discover -s tests -v` y pasaron las 19 pruebas (`OK`).

## 10. Conclusiones del equipo
Con Flask pudimos convertir el diseño que teniamos en una API real que responde peticiones HTTP y guarda los cambios en `dispositivos.json`. Nos ayudo a entender bien la diferencia entre GET, POST, PUT y DELETE, porque es importante validar los datos antes de guardarlos y como esto facilita administrar equipos de red desde scripts o herramientas como Postman.
