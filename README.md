# SistemaRural-PE

Sistema local para gestionar pacientes, citas y atenciones de un establecimiento de salud rural. Funciona sin conexión y persiste los registros en JSON.

## Funcionalidades
- Registro y búsqueda de pacientes.
- Programación, reprogramación y cancelación de citas.
- Registro de atenciones y reporte semanal por especialidad.
- Interfaz de consola.

## Requisitos
- Python 3.10 o superior.
- pytest y pytest-cov para desarrollo y pruebas.

## Instalación (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

## Ejecución
```powershell
python -m sistemarural
python main.py
```

Los datos se guardan en datos/ dentro del proyecto. La ubicación se puede cambiar con SISTEMARURAL_DATOS.

## Pruebas
```powershell
python -m pytest -q
python -m pytest --cov=sistemarural --cov-report=term
```

## Privacidad y límites
El DNI se deriva mediante PBKDF2-HMAC-SHA256 con una sal persistente; el DNI original no se guarda en el JSON. Los datos personales y clínicos que sí se serializan en JSON no están cifrados: usar exclusivamente datos ficticios en demostraciones, restringir permisos del equipo y mantener respaldos protegidos. No es un sistema multiusuario.

## Estructura
- sistemarural/: dominio, servicio, seguridad, persistencia y consola.
- tests/: pruebas automatizadas.
- docs/: UML, paradigmas, informe, presentación y defensa.
- scripts/: preparación de datos ficticios para la demostración.
