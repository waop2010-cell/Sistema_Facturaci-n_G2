"""
Gestor de facturación para el sistema
"""
from typing import List, Optional
from models import Factura, Usuario, Producto, DatosEmisor, DatosReceptor
from gestor_inventario import GestorInventario


class GestorFacturacion:
    """Gestiona las operaciones de facturación"""
    
    def __init__(self, gestor_inventario: GestorInventario):
        self.facturas: List[Factura] = []
        self.gestor_inventario = gestor_inventario
        self.emisor_default = DatosEmisor(
            razon_social="EMPRESA DE TECNOLOGÍA S.A.",
            nif="B12345678",
            domicilio="Calle Principal 123",
            ciudad="Madrid",
            pais="España"
        )
    
    def crear_factura(self, vendedor: Usuario, receptor: DatosReceptor) -> Factura:
        """Crea una nueva factura"""
        factura = Factura(vendedor, self.emisor_default, receptor)
        self.facturas.append(factura)
        return factura
    
    def buscar_factura(self, numero_factura: str) -> Optional[Factura]:
        """Busca una factura por su número"""
        for factura in self.facturas:
            if factura.numero_factura == numero_factura:
                return factura
        return None
    
    def listar_facturas(self) -> List[Factura]:
        """Retorna todas las facturas"""
        return self.facturas
    
    def listar_facturas_finalizadas(self) -> List[Factura]:
        """Retorna solo las facturas finalizadas"""
        return [f for f in self.facturas if f.finalizada]
    
    def listar_facturas_borrador(self) -> List[Factura]:
        """Retorna solo las facturas en borrador"""
        return [f for f in self.facturas if not f.finalizada]
    
    def agregar_producto_a_factura(self, factura: Factura, id_producto: int, 
                                   cantidad: int, tasa_iva: float = 0.15) -> bool:
        """Agrega un producto a una factura"""
        if factura.finalizada:
            return False
        
        producto = self.gestor_inventario.buscar_producto_por_id(id_producto)
        if not producto:
            return False
        
        return factura.agregar_item(producto, cantidad, tasa_iva)
    
    def finalizar_factura(self, factura: Factura) -> bool:
        """Finaliza una factura y actualiza el stock"""
        return factura.finalizar()
