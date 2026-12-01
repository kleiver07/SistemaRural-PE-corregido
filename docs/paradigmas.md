# Análisis comparativo de paradigmas

| Paradigma | Aplicación | Ventaja | Limitación | Ejemplo |
|---|---|---|---|---|
| Orientado a objetos | modelos.py y centro_salud.py | Encapsula entidades, estados y reglas; permite herencia y polimorfismo | Más clases y gestión de estado | Persona, Paciente, PersonalSalud, Cita y CentroSalud |
| Funcional | funcional.py | Consultas componibles y fáciles de probar | No es el enfoque principal para estado mutable | crear_filtro, filter, map y reduce |
| Orientado a eventos | consola.py | Cada opción del menú dispara un manejador desacoplado | El flujo depende de las acciones del usuario | Diccionario _manejadores |

## Cuatro criterios de selección
1. **Acoplamiento:** separar dominio, servicio, persistencia, seguridad e interfaz.
2. **Testeabilidad:** funciones puras e inyección de dependencias facilitan pruebas sin teclado ni datos reales.
3. **Mantenimiento:** mantener reglas de negocio en modelos y CentroSalud, no en la interfaz.
4. **Restricciones:** operación local sin conexión y minimización de exposición del DNI.

## Restricción de diseño RD-01
El establecimiento no dispone de servidor ni conexión confiable. Por ello se prioriza una aplicación local con persistencia JSON. Esta decisión simplifica el despliegue, pero limita concurrencia, control de acceso y escalabilidad.
