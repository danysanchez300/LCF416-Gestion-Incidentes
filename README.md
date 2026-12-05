# Gestión de Incidentes de Ciberseguridad

## 1. Objetivo

Proyecto académico desarrollado en Python para aplicar los conceptos de Programación Orientada a Objetos en un sistema de gestión de incidentes de ciberseguridad.

El sistema permite registrar, clasificar, asignar, priorizar y gestionar incidentes utilizando datos ficticios.

## 2. Tecnologías y requisitos

- Python 3.12 o superior.
- Git.
- GitHub.
- Visual Studio Code (recomendado).
- Biblioteca estándar de Python: `unittest`, `csv` y `tempfile`.

No se requieren dependencias externas para ejecutar las pruebas automatizadas actuales.

## 3. Preparación y ejecución

El proyecto puede ejecutarse desde la carpeta principal del repositorio, donde se encuentran los directorios `src/` y `tests/`.

Si se utiliza el paquete de entrega de Clase 13, primero se debe ingresar a la carpeta `02_codigo_y_tests/`, que contiene el código fuente y las pruebas.

### 3.1 Ejecutar el programa

```bash
python -m src.main
```

### 3.2 Ejecutar las pruebas automatizadas

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

El comando descubre y ejecuta las pruebas automatizadas ubicadas en la carpeta `tests/`.

## 4. Conceptos de Programación Orientada a Objetos

### 4.1 Asociación: Usuario - Incidente

La clase `Incidente` mantiene una referencia opcional a un objeto `Usuario` como responsable.

Un usuario puede ser responsable de varios incidentes.

### 4.2 Agregación: GestorIncidentes - Incidente

La clase `GestorIncidentes` administra una colección de objetos `Incidente`.

Los incidentes pueden seguir existiendo aunque sean retirados de la colección del gestor, ya que tienen una existencia independiente.

### 4.3 Dependencia: GestorIncidentes - Notificador

El gestor utiliza temporalmente un objeto `Notificador` para enviar avisos cuando se cierra un incidente.

### 4.4 Herencia y polimorfismo

La clase `Incidente` es la clase base.

Sus clases especializadas son:

- `IncidenteAcceso`
- `IncidenteMalware`

Cada subclase sobrescribe el método `generar_reporte()` para incorporar información específica de su tipo de incidente.

## 5. Unidad IV - Clase 11: Abstracción y ciclo de vida

### 5.1 Análisis y requisitos

Se identificó la necesidad de consultar los incidentes abiertos y ordenarlos de acuerdo con su nivel de gravedad.

Los requisitos funcionales y no funcionales se encuentran documentados en:

- `docs/requisitos_clase11.md`

### 5.2 Ciclo de vida del software

Se documentaron las etapas de análisis, requisitos, diseño, implementación, pruebas, entrega y mantenimiento.

Documento:

- `docs/ciclo_vida_clase11.md`

### 5.3 Consulta de incidentes pendientes

Se incorporó el método `pendientes_priorizados()` a la clase `GestorIncidentes`.

Esta funcionalidad:

- Consulta únicamente incidentes abiertos.
- Ordena por gravedad: Crítica, Alta, Media y Baja.
- Conserva el orden de registro cuando existen empates.
- Devuelve una lista nueva sin modificar la colección original.

### 5.4 Pruebas de Clase 11

Desde la carpeta principal del repositorio o desde `02_codigo_y_tests/` en el paquete de entrega, ejecutar:

```bash
python -m src.modelos.pruebas_priorizacion
python -m src.modelos.pruebas_clase11
```

## 6. Unidad IV - Clase 13: Pruebas, depuración y regresión

Durante esta unidad se desarrollaron pruebas automatizadas para verificar el funcionamiento del sistema.

Se trabajaron los siguientes casos:

- Validación de gravedad no permitida.
- Rechazo de identificadores duplicados.
- Exclusión de incidentes cerrados.
- Priorización de incidentes abiertos.
- Conservación del orden de la lista original.
- Exportación de incidentes a CSV.
- Exportación de una lista vacía.

También se reprodujeron dos defectos intencionales y se elaboró una versión corregida para comprobar las reparaciones mediante pruebas de regresión.

### 6.1 Ejecución de pruebas

Desde la carpeta principal del repositorio o desde `02_codigo_y_tests/` en el paquete de entrega, ejecutar:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Se ejecutaron satisfactoriamente ocho pruebas automatizadas.

## 7. Estructura del repositorio

La estructura principal del repositorio de GitHub es la siguiente:

```text
LCF416-Gestion-Incidentes/
│
├── docs/
│   ├── requisitos_clase11.md
│   └── ciclo_vida_clase11.md
│
├── src/
│   ├── main.py
│   ├── modelos/
│   │   ├── usuario.py
│   │   ├── incidente.py
│   │   ├── gestor_incidentes.py
│   │   ├── incidente_acceso.py
│   │   ├── incidente_malware.py
│   │   ├── pruebas_agregacion.py
│   │   ├── pruebas_clasificacion.py
│   │   ├── pruebas_polimorfismo.py
│   │   ├── pruebas_validaciones.py
│   │   ├── pruebas_priorizacion.py
│   │   └── pruebas_clase11.py
│   │
│   └── servicios/
│       ├── notificador.py
│       └── exportador_csv.py
│
├── tests/
│   └── test_incidentes.py
│
├── .gitignore
├── CHANGELOG.md
├── CHECKLIST_FINAL.md
├── incidentes.csv
├── incidentes_priorizados.csv
├── incidentes_vacio.csv
└── README.md
```

## 8. Organización de la entrega de Clase 13

Para la entrega académica, los archivos se organizan de acuerdo con la estructura solicitada:

```text
Sanchez_Daniel_Clase13/
│
├── 01_casos_de_prueba.pdf
│
├── 02_codigo_y_tests/
│   ├── docs/
│   ├── src/
│   ├── tests/
│   ├── incidentes.csv
│   ├── incidentes_priorizados.csv
│   ├── incidentes_vacio.csv
│   └── .gitignore
│
├── 03_reporte_defectos.pdf
│
├── 04_documentacion/
│   ├── README.md
│   ├── CHANGELOG.md
│   └── CHECKLIST_FINAL.md
│
├── 05_ejecucion_pruebas.pdf
│
└── 06_enlace_pull_request.txt
```

## 9. Datos de simulación y seguridad

El proyecto utiliza exclusivamente usuarios e incidentes ficticios.

Para ejemplos de redes se puede utilizar `192.0.2.0/24`, bloque reservado para documentación.

No se utilizan datos de incidentes reales, contraseñas ni información personal auténtica.

## 10. Control de versiones

El proyecto utiliza Git y GitHub para registrar los cambios del desarrollo.

Las modificaciones se organizan mediante ramas de trabajo y se preparan para revisión mediante Pull Requests.

## 11. Comprobaciones realizadas

- Asociación entre `Usuario` e `Incidente`.
- Agregación entre `GestorIncidentes` e `Incidente`.
- Conservación de referencias externas.
- Rechazo de identificadores duplicados.
- Clasificación y priorización por gravedad.
- Exclusión de incidentes cerrados.
- Conservación de la lista original.
- Exportación CSV con registros y sin registros.
- Ejecución de ocho pruebas automatizadas con `unittest`.