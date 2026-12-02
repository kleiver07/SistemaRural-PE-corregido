# Banco de preguntas para la defensa

1. **¿Por qué se usa PBKDF2 y no un SHA-256 directo?** PBKDF2 permite derivar el hash con un costo computacional configurable y una sal persistente.
2. **¿El JSON está cifrado?** No. El DNI se representa mediante hash, pero nombres y datos clínicos siguen legibles.
3. **¿Qué hace Singleton?** Mantiene una instancia compartida de CentroSalud durante la ejecución.
4. **¿Qué hace Factory?** Centraliza la creación de Paciente y PersonalSalud.
5. **¿Dónde está la herencia?** Paciente y PersonalSalud heredan de Persona.
6. **¿Dónde se usa composición?** Cita contiene una Atencion.
7. **¿Qué funciones de orden superior se usan?** crear_filtro devuelve un predicado; también se usan filter, map y reduce.
8. **¿Cómo se protege el guardado?** AlmacenJSON escribe en un temporal y reemplaza el archivo destino.
9. **¿Qué pasa si se pierde la sal?** No se pueden reproducir los mismos hashes para localizar y comparar los DNI ya registrados.
10. **¿Qué limitaciones quedan?** Datos clínicos sin cifrado integral, sin autenticación por roles y sin bloqueo multiusuario.
11. **¿Cómo se mejoraría?** Cifrado en reposo, auditoría, roles y almacenamiento transaccional.
