from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime

class GeneradorReportesPDF_DAAC:
    def __init__(self):
        self.styles = getSampleStyleSheet()

    def generar_reporte_prestamos_DAAC(self, prestamos, nombre_archivo='reporte_prestamos.pdf'):
        doc = SimpleDocTemplate(nombre_archivo, pagesize=letter)
        elementos = []

        titulo = Paragraph(
            "REPORTE DE PRÉSTAMOS\nSENA Mosquera - CBA",
            self.styles['Title']
        )
        elementos.append(titulo)
        elementos.append(Spacer(1, 0.3*inch))

        fecha = Paragraph(
            f"Fecha del reporte: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            self.styles['Normal']
        )
        elementos.append(fecha)
        elementos.append(Spacer(1, 0.3*inch))

        datos_tabla = [['ID', 'Libro', 'Usuario', 'Fecha', 'Estado']]
        for prestamo in prestamos:
            fila = [
                prestamo['id'],
                prestamo['libro'][:30],
                prestamo['usuario'][:20],
                prestamo['fecha'].strftime('%d/%m/%Y'),
                '✓ Devuelto' if prestamo['devuelto'] else '✗ Pendiente'
            ]
            datos_tabla.append(fila)

        tabla = Table(datos_tabla, colWidths=[50, 150, 100, 80, 80])
        tabla.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.gray),
            ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold')
        ]))

        elementos.append(tabla)
        doc.build(elementos)
        return f"Reporte PDF generado: {nombre_archivo}"

if __name__ == "__main__":
    prestamos_demo = [
        {'id': 1, 'libro': 'Python Avanzado', 'usuario': 'Juan', 'fecha': datetime(2025,10,19), 'devuelto': True},
        {'id': 2, 'libro': 'Data Science', 'usuario': 'Maria', 'fecha': datetime(2025,10,20), 'devuelto': False}
    ]
    generador_daac = GeneradorReportesPDF_DAAC()
    print(generador_daac.generar_reporte_prestamos_DAAC(prestamos_demo))
