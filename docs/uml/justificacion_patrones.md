# Justificación de patrones y relaciones

## Relaciones UML
- **Herencia:** Paciente y PersonalSalud heredan de Persona y comparten nombre y el contrato descripcion().
- **Composición:** Cita contiene Atencion; la atención forma parte del ciclo de vida de la cita.
- **Agregación:** CentroSalud agrupa pacientes y citas que se gestionan como entidades del dominio.
- **Dependencia:** CentroSalud utiliza GestorSeguridad, AlmacenJSON y FabricaPersonas.

## Singleton — CentroSalud
La clase mantiene una instancia compartida del registro mediante obtener_instancia(). Evita crear varios registros independientes durante una ejecución. El costo es el estado global; reiniciar() permite aislar pruebas.

## Factory — FabricaPersonas
Centraliza la creación de Paciente y PersonalSalud mediante un registro de creadores. Separa la selección del tipo de persona de la lógica del servicio y facilita incorporar nuevos tipos.

## Inyección de dependencias
CentroSalud recibe seguridad y almacenamiento en el constructor, lo que permite sustituirlos en pruebas.
