"""
Modelos de datos para el sistema de facturación, inventario y gestión de usuarios
"""
from datetime import datetime
from typing import List, Optional
from enum import Enum


class DatosEmisor:
    """Datos fiscales del emisor de la factura"""
    
    def __init__(self, razon_social: str, nif: str, domicilio: str, 
                 ciudad: str = "", pais: str = ""):
        self.razon_social = razon_social
        self.nif = nif  # Número Identificación
        self.domicilio = domicilio
        self.ciudad = ciudad
        self.pais = pais
    
    def __str__(self):
        direccion = f"{self.domicilio}"
        if self.ciudad:
            direccion += f", {self.ciudad}"
        if self.pais:
            direccion += f", {self.pais}"
        return f"{self.razon_social}\nNúmero Identificación: {self.nif}\n{direccion}"


class DatosReceptor:
    """Datos fiscales del receptor/cliente de la factura"""
    
    def __init__(self, nombre: str, nif: str, domicilio: str,
                 ciudad: str = "", pais: str = ""):
        self.nombre = nombre
        self.nif = nif  # Número Identificación
        self.domicilio = domicilio
        self.ciudad = ciudad
        self.pais = pais
    
    def __str__(self):
        direccion = f"{self.domicilio}"
        if self.ciudad:
            direccion += f", {self.ciudad}"
        if self.pais:
            direccion += f", {self.pais}"
        return f"{self.nombre}\nNúmero Identificación: {self.nif}\n{direccion}"


class Rol(Enum):
    """Roles disponibles en el sistema"""
    ADMINISTRADOR = "administrador"
    VENDEDOR = "vendedor"


class Usuario:
    """Modelo de usuario con control de roles"""
    
    def __init__(self, username: str, password: str, nombre: str, rol: Rol):
        self.username = username
        self.password = password  # En producción usar hash
        self.nombre = nombre
        self.rol = rol
        self.activo = True
    
    def puede_gestionar_inventario(self) -> bool:
        """Verifica si el usuario puede gestionar inventario"""
        return self.rol == Rol.ADMINISTRADOR
    
    def puede_facturar(self) -> bool:
        """Verifica si el usuario puede crear facturas"""
        return self.rol in [Rol.ADMINISTRADOR, Rol.VENDEDOR]
    
    def puede_gestionar_usuarios(self) -> bool:
        """Verifica si el usuario puede gestionar usuarios"""
        return self.rol == Rol.ADMINISTRADOR
    
    def __str__(self):
        return f"Usuario: {self.username} ({self.nombre}) - Rol: {self.rol.value}"


class Producto:
    """Modelo de producto para inventario"""
    
    contador_id = 1
    
    def __init__(self, nombre: str, descripcion: str, precio: float, stock: int):
        self.id = Producto.contador_id
        Producto.contador_id += 1
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
        self.fecha_registro = datetime.now()
    
    def hay_stock(self, cantidad: int) -> bool:
        """Verifica si hay stock suficiente"""
        return self.stock >= cantidad
    
    def reducir_stock(self, cantidad: int) -> bool:
        """Reduce el stock del producto"""
        if self.hay_stock(cantidad):
            self.stock -= cantidad
            return True
        return False
    
    def aumentar_stock(self, cantidad: int):
        """Aumenta el stock del producto"""
        self.stock += cantidad
    
    def __str__(self):
        return f"[{self.id}] {self.nombre} - Precio: ${self.precio:.2f} - Stock: {self.stock}"


class ItemFactura:
    """Item individual de una factura"""
    
    def __init__(self, producto: Producto, cantidad: int, tasa_iva: float = 0.15):
        self.producto = producto
        self.descripcion = producto.descripcion
        self.cantidad = cantidad
        self.precio_unitario = producto.precio
        self.tasa_iva = tasa_iva  # Por defecto 15%
        
        # Cálculos
        self.base_imponible = self.precio_unitario * cantidad
        self.importe_iva = self.base_imponible * self.tasa_iva
        self.subtotal = self.base_imponible + self.importe_iva
    
    def __str__(self):
        return (f"{self.producto.nombre}\n"
                f"  Descripción: {self.descripcion}\n"
                f"  Cantidad: {self.cantidad} x ${self.precio_unitario:.2f} = ${self.base_imponible:.2f}\n"
                f"  IVA ({self.tasa_iva*100:.0f}%): ${self.importe_iva:.2f}\n"
                f"  Subtotal: ${self.subtotal:.2f}")


class Factura:
    """Modelo de factura con datos fiscales completos"""
    
    contador_id = 1
    serie = "A"  # Serie de la factura
    
    def __init__(self, vendedor: Usuario, emisor: DatosEmisor, receptor: DatosReceptor):
        self.numero_factura = f"{Factura.serie}{Factura.contador_id:06d}"  # Ej: A000001
        self.id = Factura.contador_id
        Factura.contador_id += 1
        
        # Datos del vendedor y partes
        self.vendedor = vendedor
        self.emisor = emisor
        self.receptor = receptor
        
        # Datos de la factura
        self.fecha = datetime.now()
        self.items: List[ItemFactura] = []
        
        # Totales
        self.base_imponible_total = 0.0
        self.iva_total = 0.0
        self.total = 0.0
        self.finalizada = False
    
    def agregar_item(self, producto: Producto, cantidad: int, tasa_iva: float = 0.15) -> bool:
        """Agrega un producto a la factura"""
        if not producto.hay_stock(cantidad):
            return False
        
        item = ItemFactura(producto, cantidad, tasa_iva)
        self.items.append(item)
        self.calcular_total()
        return True
    
    def calcular_total(self):
        """Calcula los totales de la factura (base imponible, IVA y total)"""
        self.base_imponible_total = sum(item.base_imponible for item in self.items)
        self.iva_total = sum(item.importe_iva for item in self.items)
        self.total = self.base_imponible_total + self.iva_total
    
    def finalizar(self) -> bool:
        """Finaliza la factura y actualiza el stock"""
        if self.finalizada or len(self.items) == 0:
            return False
        
        # Verificar stock de todos los productos
        for item in self.items:
            if not item.producto.hay_stock(item.cantidad):
                return False
        
        # Reducir stock de todos los productos
        for item in self.items:
            item.producto.reducir_stock(item.cantidad)
        
        self.finalizada = True
        return True
    
    def __str__(self):
        lineas = [
            f"\n{'='*70}",
            f"FACTURA Nº {self.numero_factura}",
            f"{'='*70}",
            f"Fecha de emisión: {self.fecha.strftime('%d/%m/%Y %H:%M:%S')}",
            "",
            "DATOS DEL EMISOR:",
            f"{self.emisor}",
            "",
            "DATOS DEL RECEPTOR:",
            f"{self.receptor}",
            "",
            f"{'-'*70}",
            "DETALLE DE BIENES Y SERVICIOS:",
            f"{'-'*70}"
        ]
        
        for i, item in enumerate(self.items, 1):
            lineas.append(f"\n{i}. {item}")
        
        lineas.extend([
            "",
            f"{'-'*70}",
            "RESUMEN:",
            f"  Base Imponible: ${self.base_imponible_total:.2f}",
            f"  IVA Total: ${self.iva_total:.2f}",
            f"  {'='*66}",
            f"  IMPORTE TOTAL: ${self.total:.2f}",
            f"{'='*70}",
            f"\nAtendido por: {self.vendedor.nombre}",
            f"Estado: {'FINALIZADA' if self.finalizada else 'BORRADOR'}"
        ])
        
        return "\n".join(lineas)
