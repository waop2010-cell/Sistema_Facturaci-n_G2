"""
Generador de reportes en PDF para el sistema de facturación
"""
from datetime import datetime
from typing import List
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from models import Factura, Producto, Usuario


class GeneradorReportesPDF:
    """Genera reportes del sistema en formato PDF"""
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._configurar_estilos()
    
    def _configurar_estilos(self):
        """Configura estilos personalizados para el PDF"""
        # Estilo para títulos
        self.styles.add(ParagraphStyle(
            name='TituloReporte',
            parent=self.styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#1a237e'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Estilo para subtítulos
        self.styles.add(ParagraphStyle(
            name='SubtituloReporte',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#283593'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Estilo para texto normal
        self.styles.add(ParagraphStyle(
            name='TextoNormal',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6
        ))
    
    def generar_reporte_general(self, usuarios: List[Usuario], productos: List[Producto], 
                               facturas: List[Factura], facturas_finalizadas: List[Factura],
                               nombre_archivo: str = None) -> str:
        """Genera un reporte general del sistema en PDF"""
        
        if nombre_archivo is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"reporte_general_{timestamp}.pdf"
        
        doc = SimpleDocTemplate(nombre_archivo, pagesize=letter)
        elementos = []
        
        # Título
        titulo = Paragraph("REPORTE GENERAL DEL SISTEMA", self.styles['TituloReporte'])
        elementos.append(titulo)
        
        fecha = Paragraph(
            f"Fecha de generación: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
            self.styles['TextoNormal']
        )
        elementos.append(fecha)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Sección de Usuarios
        elementos.append(Paragraph("1. GESTIÓN DE USUARIOS", self.styles['SubtituloReporte']))
        
        datos_usuarios = [['Username', 'Nombre', 'Rol', 'Estado']]
        for usuario in usuarios:
            estado = "Activo" if usuario.activo else "Inactivo"
            datos_usuarios.append([
                usuario.username,
                usuario.nombre,
                usuario.rol.value.title(),
                estado
            ])
        
        tabla_usuarios = Table(datos_usuarios, colWidths=[1.5*inch, 2.5*inch, 1.5*inch, 1*inch])
        tabla_usuarios.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))
        elementos.append(tabla_usuarios)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Estadísticas de usuarios
        stats_usuarios = f"Total de usuarios: {len(usuarios)} | " \
                        f"Activos: {sum(1 for u in usuarios if u.activo)} | " \
                        f"Inactivos: {sum(1 for u in usuarios if not u.activo)}"
        elementos.append(Paragraph(stats_usuarios, self.styles['TextoNormal']))
        elementos.append(Spacer(1, 0.3*inch))
        
        # Sección de Inventario
        elementos.append(Paragraph("2. INVENTARIO DE PRODUCTOS", self.styles['SubtituloReporte']))
        
        datos_productos = [['ID', 'Nombre', 'Precio', 'Stock', 'Estado']]
        for producto in productos:
            estado_stock = "⚠ Bajo" if producto.stock < 5 else "✓ OK"
            datos_productos.append([
                str(producto.id),
                producto.nombre[:30],
                f"${producto.precio:.2f}",
                str(producto.stock),
                estado_stock
            ])
        
        tabla_productos = Table(datos_productos, colWidths=[0.5*inch, 2.8*inch, 1*inch, 0.8*inch, 0.8*inch])
        tabla_productos.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('ALIGN', (2, 1), (2, -1), 'RIGHT'),
            ('ALIGN', (3, 1), (4, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))
        elementos.append(tabla_productos)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Estadísticas de inventario
        valor_total_inventario = sum(p.precio * p.stock for p in productos)
        productos_bajo_stock = sum(1 for p in productos if p.stock < 5)
        stats_inventario = f"Total de productos: {len(productos)} | " \
                          f"Valor total inventario: ${valor_total_inventario:.2f} | " \
                          f"Productos con stock bajo: {productos_bajo_stock}"
        elementos.append(Paragraph(stats_inventario, self.styles['TextoNormal']))
        elementos.append(Spacer(1, 0.3*inch))
        
        # Sección de Facturación
        elementos.append(Paragraph("3. FACTURACIÓN Y VENTAS", self.styles['SubtituloReporte']))
        
        if facturas_finalizadas:
            datos_facturas = [['N° Factura', 'Fecha', 'Cliente', 'Total', 'Estado']]
            for factura in facturas_finalizadas[-10:]:  # Últimas 10 facturas
                datos_facturas.append([
                    factura.numero_factura,
                    factura.fecha.strftime('%d/%m/%Y'),
                    factura.receptor.nombre[:25],
                    f"${factura.total:.2f}",
                    "Finalizada"
                ])
            
            tabla_facturas = Table(datos_facturas, colWidths=[1*inch, 1*inch, 2.5*inch, 1*inch, 1*inch])
            tabla_facturas.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
            ]))
            elementos.append(tabla_facturas)
            elementos.append(Spacer(1, 0.3*inch))
            
            # Estadísticas de ventas
            total_vendido = sum(f.total for f in facturas_finalizadas)
            base_imponible_total = sum(f.base_imponible_total for f in facturas_finalizadas)
            iva_total = sum(f.iva_total for f in facturas_finalizadas)
            promedio = total_vendido / len(facturas_finalizadas) if facturas_finalizadas else 0
            
            stats_ventas = [
                f"Total de facturas: {len(facturas)} (Finalizadas: {len(facturas_finalizadas)})",
                f"Total vendido: ${total_vendido:.2f}",
                f"Base imponible: ${base_imponible_total:.2f}",
                f"IVA recaudado: ${iva_total:.2f}",
                f"Promedio por factura: ${promedio:.2f}"
            ]
            
            for stat in stats_ventas:
                elementos.append(Paragraph(stat, self.styles['TextoNormal']))
        else:
            elementos.append(Paragraph("No hay facturas finalizadas registradas.", self.styles['TextoNormal']))
        
        elementos.append(Spacer(1, 0.3*inch))
        
        # Pie de página
        elementos.append(Spacer(1, 0.5*inch))
        pie = Paragraph(
            "--- Fin del Reporte ---<br/>"
            "Sistema de Facturación, Inventario y Gestión de Usuarios",
            self.styles['TextoNormal']
        )
        elementos.append(pie)
        
        # Generar PDF
        doc.build(elementos)
        return nombre_archivo
    
    def generar_reporte_factura(self, factura: Factura, nombre_archivo: str = None) -> str:
        """Genera un reporte detallado de una factura específica en PDF"""
        
        if nombre_archivo is None:
            nombre_archivo = f"factura_{factura.numero_factura}.pdf"
        
        doc = SimpleDocTemplate(nombre_archivo, pagesize=letter)
        elementos = []
        
        # Encabezado
        titulo = Paragraph(f"FACTURA N° {factura.numero_factura}", self.styles['TituloReporte'])
        elementos.append(titulo)
        elementos.append(Spacer(1, 0.2*inch))
        
        # Fecha de emisión
        fecha = Paragraph(
            f"<b>Fecha de emisión:</b> {factura.fecha.strftime('%d/%m/%Y %H:%M:%S')}",
            self.styles['TextoNormal']
        )
        elementos.append(fecha)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Datos del emisor
        elementos.append(Paragraph("DATOS DEL EMISOR", self.styles['SubtituloReporte']))
        datos_emisor = [
            f"<b>Razón Social:</b> {factura.emisor.razon_social}",
            f"<b>Número Identificación:</b> {factura.emisor.nif}",
            f"<b>Domicilio:</b> {factura.emisor.domicilio}",
        ]
        if factura.emisor.ciudad:
            datos_emisor.append(f"<b>Ciudad:</b> {factura.emisor.ciudad}")
        if factura.emisor.pais:
            datos_emisor.append(f"<b>País:</b> {factura.emisor.pais}")
        
        for dato in datos_emisor:
            elementos.append(Paragraph(dato, self.styles['TextoNormal']))
        
        elementos.append(Spacer(1, 0.3*inch))
        
        # Datos del receptor
        elementos.append(Paragraph("DATOS DEL RECEPTOR", self.styles['SubtituloReporte']))
        datos_receptor = [
            f"<b>Nombre/Razón Social:</b> {factura.receptor.nombre}",
            f"<b>Número Identificación:</b> {factura.receptor.nif}",
            f"<b>Domicilio:</b> {factura.receptor.domicilio}",
        ]
        if factura.receptor.ciudad:
            datos_receptor.append(f"<b>Ciudad:</b> {factura.receptor.ciudad}")
        if factura.receptor.pais:
            datos_receptor.append(f"<b>País:</b> {factura.receptor.pais}")
        
        for dato in datos_receptor:
            elementos.append(Paragraph(dato, self.styles['TextoNormal']))
        
        elementos.append(Spacer(1, 0.3*inch))
        
        # Detalle de productos
        elementos.append(Paragraph("DETALLE DE BIENES Y SERVICIOS", self.styles['SubtituloReporte']))
        
        datos_items = [['#', 'Descripción', 'Cant.', 'P. Unit.', 'Base Imp.', 'IVA', 'Subtotal']]
        for i, item in enumerate(factura.items, 1):
            datos_items.append([
                str(i),
                item.producto.nombre[:30],
                str(item.cantidad),
                f"${item.precio_unitario:.2f}",
                f"${item.base_imponible:.2f}",
                f"{item.tasa_iva*100:.0f}%",
                f"${item.subtotal:.2f}"
            ])
        
        tabla_items = Table(datos_items, colWidths=[0.3*inch, 2.5*inch, 0.6*inch, 0.9*inch, 1*inch, 0.6*inch, 1*inch])
        tabla_items.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#283593')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
            ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
            ('ALIGN', (4, 1), (4, -1), 'RIGHT'),
            ('ALIGN', (6, 1), (6, -1), 'RIGHT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))
        elementos.append(tabla_items)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Resumen de totales
        elementos.append(Paragraph("RESUMEN", self.styles['SubtituloReporte']))
        
        datos_totales = [
            ['Base Imponible:', f"${factura.base_imponible_total:.2f}"],
            ['IVA Total:', f"${factura.iva_total:.2f}"],
            ['', ''],
            ['IMPORTE TOTAL:', f"${factura.total:.2f}"]
        ]
        
        tabla_totales = Table(datos_totales, colWidths=[4.5*inch, 2*inch])
        tabla_totales.setStyle(TableStyle([
            ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
            ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('FONTNAME', (0, 3), (-1, 3), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 3), (-1, 3), 14),
            ('LINEABOVE', (0, 3), (-1, 3), 2, colors.black),
            ('TEXTCOLOR', (0, 3), (-1, 3), colors.HexColor('#1a237e')),
        ]))
        elementos.append(tabla_totales)
        elementos.append(Spacer(1, 0.3*inch))
        
        # Información adicional
        estado = "FINALIZADA" if factura.finalizada else "BORRADOR"
        info_adicional = [
            f"<b>Atendido por:</b> {factura.vendedor.nombre}",
            f"<b>Estado:</b> {estado}"
        ]
        
        for info in info_adicional:
            elementos.append(Paragraph(info, self.styles['TextoNormal']))
        
        # Generar PDF
        doc.build(elementos)
        return nombre_archivo
