# Historial de cambios

Este archivo registra las modificaciones realizadas en el proyecto Gestión de Incidentes de Ciberseguridad.

## [0.13] - Clase 13

### Añadido
- Pruebas automatizadas utilizando `unittest`.
- Pruebas de validación de gravedad.
- Pruebas para detectar identificadores duplicados.
- Pruebas para verificar la exclusión de incidentes cerrados.
- Pruebas para comprobar la priorización de incidentes.
- Pruebas para verificar que la lista original no sea modificada.
- Pruebas de exportación CSV con dos incidentes.
- Pruebas de exportación CSV con una lista vacía.

### Corregido
- Defecto que permitía incluir incidentes cerrados en los pendientes.
- Defecto que modificaba la lista original durante la priorización.

### Mejorado
- Documentación del proyecto mediante README.md.
- Verificación del funcionamiento mediante pruebas de regresión.
- Uso de archivos temporales para comprobar la exportación CSV.

### Documentación
- Se actualizaron las instrucciones de ejecución.
- Se documentaron los requisitos y la estructura del proyecto.
- Se registraron los cambios correspondientes a la versión 0.13.