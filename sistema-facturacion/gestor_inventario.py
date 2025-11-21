"""
Gestor de inventario para el sistema de facturación
"""
from typing import List, Optional
from models import Producto


class GestorInventario:
    """Gestiona las operaciones relacionadas con productos e inventario"""
    
    def __init__(self):
        self.productos: List[Producto] = []
        self._cargar_productos_demo()
    
    def _cargar_productos_demo(self):
        """Carga algunos productos de demostración"""
        productos_demo = [
            ("Laptop Dell XPS 15", "Laptop de alto rendimiento", 1299.99, 10),
            ("Mouse Logitech MX Master", "Mouse ergonómico inalámbrico", 89.99, 25),
            ("Teclado Mecánico Keychron", "Teclado mecánico retroiluminado", 129.99, 15),
            ("Monitor LG 27 pulgadas", "Monitor 4K UHD", 399.99, 8),
            ("Webcam Logitech C920", "Cámara web Full HD", 79.99, 20)
        ]
        
        for nombre, desc, precio, stock in productos_demo:
            self.productos.append(Producto(nombre, desc, precio, stock))
    
    def agregar_producto(self, nombre: str, descripcion: str, precio: float, stock: int) -> Producto:
        """Agrega un nuevo producto al inventario"""
        producto = Producto(nombre, descripcion, precio, stock)
        self.productos.append(producto)
        return producto
    
    def buscar_producto_por_id(self, id_producto: int) -> Optional[Producto]:
        """Busca un producto por su ID"""
        for producto in self.productos:
            if producto.id == id_producto:
                return producto
        return None
    
    def buscar_productos_por_nombre(self, termino: str) -> List[Producto]:
        """Busca productos que contengan el término en su nombre"""
        termino_lower = termino.lower()
        return [p for p in self.productos if termino_lower in p.nombre.lower()]
    
    def listar_productos(self) -> List[Producto]:
        """Retorna la lista de todos los productos"""
        return self.productos
    
    def actualizar_producto(self, id_producto: int, nombre: str = None, 
                           descripcion: str = None, precio: float = None) -> bool:
        """Actualiza los datos de un producto"""
        producto = self.buscar_producto_por_id(id_producto)
        if not producto:
            return False
        
        if nombre is not None:
            producto.nombre = nombre
        if descripcion is not None:
            producto.descripcion = descripcion
        if precio is not None:
            producto.precio = precio
        
        return True
    
    def ajustar_stock(self, id_producto: int, cantidad: int) -> bool:
        """Ajusta el stock de un producto (puede ser positivo o negativo)"""
        producto = self.buscar_producto_por_id(id_producto)
        if not producto:
            return False
        
        if cantidad < 0 and not producto.hay_stock(abs(cantidad)):
            return False
        
        if cantidad > 0:
            producto.aumentar_stock(cantidad)
        else:
            producto.reducir_stock(abs(cantidad))
        
        return True
    
    def productos_con_stock_bajo(self, umbral: int = 5) -> List[Producto]:
        """Retorna productos con stock menor al umbral especificado"""
        return [p for p in self.productos if p.stock < umbral]
