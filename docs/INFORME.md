# Informe técnico — SistemaRural-PE

## 1. Contexto y objetivo
SistemaRural-PE es un prototipo local para registrar pacientes, programar y administrar citas, registrar atenciones y generar reportes semanales en un establecimiento de salud rural. El objetivo es organizar las operaciones esenciales sin depender de una conexión permanente.

## 2. Requisitos y restricciones
- RF-01: registrar y buscar pacientes.
- RF-02: validar el DNI y evitar duplicados.
- RF-03: programar, reprogramar y cancelar citas.
- RF-04: registrar atenciones asociadas a citas.
- RF-05: generar reportes semanales por especialidad.
- RD-01: operar localmente sin servidor.
- RD-02: no conservar el DNI en texto plano.

## 3. Paradigmas, diseño y patrones
El paradigma principal es POO; el sistema complementa con funciones de orden superior para filtrar y agrupar datos y un flujo orientado a eventos en el menú de consola. La comparación completa está en paradigmas.md. El UML se encuentra en uml/diagrama_clases.puml. Se aplican Singleton en CentroSalud y Factory en FabricaPersonas; su justificación y las relaciones están en uml/justificacion_patrones.md.

## 4. Implementación
modelos.py define Persona, Paciente, PersonalSalud, Cita, Atencion y EstadoCita. centro_salud.py concentra las reglas del servicio. seguridad.py deriva un hash PBKDF2-HMAC-SHA256 con sal persistente para identificar DNI. almacen.py persiste JSON mediante archivo temporal y reemplazo atómico. consola.py implementa el menú y delega las operaciones al servicio. excepciones.py define errores del dominio.

## 5. Privacidad y límites
El DNI original no se guarda en el JSON; se almacena su hash derivado. Esto no equivale a cifrar los datos clínicos: nombres y campos de atención serializados permanecen legibles. El prototipo no implementa autenticación por roles ni bloqueo multiusuario. Para una demostración se deben usar datos ficticios, proteger el directorio local y mantener copias de seguridad seguras.

## 6. Pruebas
Ejecutar desde la raíz: python -m pip install -r requirements-dev.txt y python -m pytest -q. La batería incluye pruebas de validación de DNI, hash, modelos, estados de cita, persistencia, reglas del servicio, consultas funcionales, consola y privacidad del JSON. La prueba de integración se encuentra en tests/test_integracion.py. No se afirma un resultado de ejecución hasta correrlo en el entorno del equipo.

## 7. Decisiones de diseño
1. JSON local: responde a RD-01; no requiere servidor.
2. PBKDF2 con sal: responde a RD-02; permite comparar DNI sin conservar el valor original.
3. Factory: centraliza creación de tipos de persona.
4. Singleton: ofrece un registro compartido durante una ejecución.
5. Escritura atómica: reduce el riesgo de dejar un JSON incompleto ante un fallo de escritura.

## 8. Conclusiones y mejoras
El prototipo cubre el flujo básico de pacientes, citas y atenciones. Sus limitaciones principales son la ausencia de cifrado integral de los datos clínicos y la falta de concurrencia/autenticación. Como siguientes mejoras se recomienda cifrado en reposo, control de acceso por roles, auditoría y migración a SQLite con transacciones.
