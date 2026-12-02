# Historial de cambios

Este archivo registra las modificaciones realizadas en el proyecto **Gestión de Incidentes de Ciberseguridad**.

## [0.13] - Clase 13

### Añadido
- Pruebas automatizadas utilizando la biblioteca `unittest`.
- Prueba de validación de niveles de gravedad no permitidos.
- Prueba para detectar identificadores de incidentes duplicados.
- Prueba para verificar la exclusión de incidentes cerrados.
- Prueba para comprobar la priorización de incidentes por gravedad.
- Prueba para verificar que la lista original no sea modificada.
- Prueba de exportación CSV con dos incidentes.
- Prueba de exportación CSV con una lista vacía.

### Corregido
- Defecto que permitía incluir incidentes cerrados en la consulta de incidentes pendientes.
- Defecto que modificaba la lista original durante el proceso de priorización.

### Mejorado
- Documentación del proyecto mediante la actualización de `README.md`.
- Verificación del funcionamiento mediante pruebas de regresión.
- Uso de archivos temporales para comprobar la exportación CSV sin alterar los archivos originales.

### Documentación
- Se actualizaron las instrucciones de instalación, ejecución y pruebas.
- Se documentaron los requisitos y la estructura del proyecto.
- Se registraron las modificaciones correspondientes a la Clase 13.

### Validación
- Se ejecutaron ocho pruebas automatizadas mediante `unittest`.
- Las ocho pruebas finalizaron satisfactoriamente.
- Se comprobó que las correcciones no afectaran las funcionalidades verificadas.