# Importa las herramientas para realizar pruebas automatizadas.
import unittest
import csv
import tempfile

# Importa las clases originales del proyecto.
from src.modelos.incidente import Incidente
from src.modelos.gestor_incidentes import GestorIncidentes

# Importa el exportador CSV.
from src.servicios.exportador_csv import ExportadorCSV

# Clase que contiene las pruebas de los incidentes.
class TestIncidentes(unittest.TestCase):

    # Comprueba que una gravedad inválida genere ValueError.
    def test_gravedad_invalida(self):
        with self.assertRaisesRegex(ValueError, "Gravedad no permitida"):
            Incidente(1, "Incidente de prueba", "Urgente")

    # Comprueba que no se permita registrar un ID duplicado.
    def test_folio_duplicado(self):
        gestor = GestorIncidentes()

        incidente1 = Incidente(101, "Primer incidente", "Alta")
        incidente2 = Incidente(101, "Segundo incidente", "Media")

        gestor.agregar(incidente1)

        with self.assertRaisesRegex(ValueError, "ID duplicado: 101"):
            gestor.agregar(incidente2)



    # Comprueba la priorización de incidentes utilizando el patrón AAA.
    def test_pendientes_priorizados(self):

        # ARRANGE: prepara tres incidentes ficticios.
        gestor = GestorIncidentes()

        incidente1 = Incidente(201, "Acceso no autorizado", "Alta")
        incidente2 = Incidente(202, "Ataque crítico", "Critica")
        incidente3 = Incidente(203, "Falla de seguridad", "Alta")

        gestor.agregar(incidente1)
        gestor.agregar(incidente2)
        gestor.agregar(incidente3)

        # ACT: consulta los incidentes pendientes priorizados.
        resultado = gestor.pendientes_priorizados()

        # ASSERT: verifica el orden exacto de las gravedades.
        gravedades_obtenidas = [
            incidente.gravedad for incidente in resultado
        ]

        self.assertEqual(
            gravedades_obtenidas,
            ["Critica", "Alta", "Alta"]
        )

        # Comprueba que se conserven los identificadores originales.
        ids_obtenidos = [
            incidente.id for incidente in resultado
        ]

        self.assertEqual(ids_obtenidos, [202, 201, 203])



    # Comprueba que un incidente Cerrado no aparezca entre los pendientes.
    def test_excluir_incidente_cerrado(self):

        # ARRANGE: crea tres incidentes.
        gestor = GestorIncidentes()

        incidente1 = Incidente(301, "Acceso sospechoso", "Alta")
        incidente2 = Incidente(302, "Malware detectado", "Critica")
        incidente3 = Incidente(303, "Intento de intrusión", "Media")

        gestor.agregar(incidente1)
        gestor.agregar(incidente2)
        gestor.agregar(incidente3)

        # Cierra el incidente que está entre los registros.
        incidente2.cerrar()

        # ACT: consulta los incidentes pendientes.
        resultado = gestor.pendientes_priorizados()

        # ASSERT: comprueba que el incidente cerrado no aparezca.
        self.assertNotIn(incidente2, resultado)

    # Comprueba que solamente se devuelvan los IDs de incidentes abiertos.
    def test_solo_devolver_incidentes_abiertos(self):

        # ARRANGE: prepara incidentes abiertos y cerrados.
        gestor = GestorIncidentes()

        incidente1 = Incidente(401, "Fuga de información", "Alta")
        incidente2 = Incidente(402, "Equipo infectado", "Critica")
        incidente3 = Incidente(403, "Acceso no autorizado", "Baja")

        gestor.agregar(incidente1)
        gestor.agregar(incidente2)
        gestor.agregar(incidente3)

        incidente2.cerrar()

        # ACT: obtiene la lista priorizada.
        resultado = gestor.pendientes_priorizados()

        # ASSERT: verifica exactamente los IDs que deben aparecer.
        ids_obtenidos = [incidente.id for incidente in resultado]

        self.assertEqual(ids_obtenidos, [401, 403])



    # Comprueba que las consultas no modifiquen la lista original.
    def test_integridad_lista_original(self):

        # ARRANGE: prepara tres incidentes en un orden determinado.
        gestor = GestorIncidentes()

        incidente1 = Incidente(501, "Acceso sospechoso", "Alta")
        incidente2 = Incidente(502, "Ataque crítico", "Critica")
        incidente3 = Incidente(503, "Falla de seguridad", "Media")

        gestor.agregar(incidente1)
        gestor.agregar(incidente2)
        gestor.agregar(incidente3)

        # Guarda el orden original antes de realizar consultas.
        orden_antes = [i.id for i in gestor.listar()]

        # ACT: consulta los incidentes priorizados.
        gestor.pendientes_priorizados()

        # Consulta nuevamente la lista del gestor.
        orden_despues = [i.id for i in gestor.listar()]

        # ASSERT: comprueba que el orden original se conserva.
        self.assertEqual(orden_antes, [501, 502, 503])
        self.assertEqual(orden_despues, orden_antes)

        # Comprueba que listar() devuelve una copia independiente.
        copia = gestor.listar()
        copia.clear()

        # La lista interna debe conservar sus tres incidentes.
        self.assertEqual(
            [i.id for i in gestor.listar()],
            [501, 502, 503]
        )

        print("Orden antes de consultar:", orden_antes)
        print("Orden después de consultar:", orden_despues)



    # Comprueba la exportación CSV de dos incidentes.
    def test_exportacion_csv_dos_incidentes(self):

        # ARRANGE: prepara dos incidentes ficticios.
        incidente1 = Incidente(
            601, "Acceso no autorizado", "Alta"
        )
        incidente2 = Incidente(
            602, "Detección de malware", "Critica"
        )

        incidentes = [incidente1, incidente2]
        exportador = ExportadorCSV()

        # ACT: crea un archivo CSV temporal y lo exporta.
        with tempfile.TemporaryDirectory() as carpeta:
            destino = f"{carpeta}/reporte.csv"

            ruta = exportador.exportar(incidentes, destino)

            # Lee el contenido mediante csv.DictReader.
            with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
                lector = csv.DictReader(archivo)

                encabezados = lector.fieldnames
                filas = list(lector)

        # ASSERT: verifica los encabezados.
        self.assertEqual(
            encabezados,
            ["id", "descripcion", "gravedad", "estado"]
        )

        # Comprueba que existan exactamente dos registros.
        self.assertEqual(len(filas), 2)

        # Comprueba el contenido del primer incidente.
        self.assertEqual(filas[0]["id"], "601")
        self.assertEqual(filas[0]["descripcion"], "Acceso no autorizado")
        self.assertEqual(filas[0]["gravedad"], "Alta")
        self.assertEqual(filas[0]["estado"], "Abierto")

        # Comprueba el contenido del segundo incidente.
        self.assertEqual(filas[1]["id"], "602")
        self.assertEqual(filas[1]["descripcion"], "Detección de malware")
        self.assertEqual(filas[1]["gravedad"], "Critica")
        self.assertEqual(filas[1]["estado"], "Abierto")

    # Comprueba la exportación CSV cuando no existen incidentes.
    def test_exportacion_csv_lista_vacia(self):

        # ARRANGE: prepara una lista vacía y el exportador.
        incidentes = []
        exportador = ExportadorCSV()

        # ACT: crea un archivo CSV temporal.
        with tempfile.TemporaryDirectory() as carpeta:
            destino = f"{carpeta}/reporte_vacio.csv"

            ruta = exportador.exportar(incidentes, destino)

            # Comprueba que el archivo existe.
            self.assertTrue(ruta.exists())

            # Lee el archivo CSV.
            with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
                lector = csv.DictReader(archivo)

                encabezados = lector.fieldnames
                filas = list(lector)

        # ASSERT: verifica que solo existan los encabezados.
        self.assertEqual(
            encabezados,
            ["id", "descripcion", "gravedad", "estado"]
        )

        # Comprueba que no existan filas de datos.
        self.assertEqual(len(filas), 0)


# Permite ejecutar las pruebas directamente desde este archivo.
if __name__ == "__main__":
    unittest.main()
