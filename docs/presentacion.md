# Guion de presentación — SistemaRural-PE

## 1. Problema
Un establecimiento rural requiere registrar pacientes y citas sin depender de internet.

## 2. Funciones
Registrar y buscar pacientes, programar/reprogramar/cancelar citas, registrar atenciones y consultar un reporte semanal.

## 3. Arquitectura
Explicar modelos, CentroSalud, GestorSeguridad, AlmacenJSON y consola. Mostrar el diagrama UML de docs/uml.

## 4. Decisiones de diseño
- JSON local por la restricción de conectividad.
- PBKDF2 y sal persistente para no almacenar el DNI original.
- Singleton para mantener un registro central durante la ejecución.
- Factory para centralizar la creación de personas.
- Escritura temporal y reemplazo para persistencia más robusta.

## 5. Demostración
Ejecutar python -m sistemarural; registrar paciente ficticio, programar una cita, consultar pendientes, registrar atención y generar el reporte semanal. Mostrar el JSON con datos de prueba y comprobar que no aparece el DNI original.

## 6. Pruebas y cierre
Ejecutar python -m pytest -q y explicar las pruebas de privacidad, duplicados, estados, persistencia y reportes. Mencionar limitaciones y mejoras futuras.
