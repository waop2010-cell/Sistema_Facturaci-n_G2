
"""
Sistema de Facturación, Inventario y Gestión de Usuarios
Aplicación principal con menús interactivos
"""
import os
from models import Rol, DatosReceptor
from gestor_usuarios import GestorUsuarios
from gestor_inventario import GestorInventario
from gestor_facturacion import GestorFacturacion
from generador_pdf import GeneradorReportesPDF


class SistemaFacturacion:
    """Clase principal del sistema"""
    
    def __init__(self):
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_inventario = GestorInventario()
        self.gestor_facturacion = GestorFacturacion(self.gestor_inventario)
        self.generador_pdf = GeneradorReportesPDF()
        self.usuario_actual = None
    
    def limpiar_pantalla(self):
        """Limpia la pantalla de la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def pausar(self):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\nPresione Enter para continuar...")
    
    def mostrar_encabezado(self, titulo: str):
        """Muestra un encabezado formateado"""
        print("\n" + "="*70)
        print(f"  {titulo}")
        print("="*70)
    
    def login(self):
        """Proceso de autenticación de usuario"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("LOGIN - SISTEMA DE FACTURACIÓN")
        
        print("\nCredenciales por defecto:")
        print("  Usuario: admin")
        print("  Contraseña: admin123\n")
        
        username = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()
        
        usuario = self.gestor_usuarios.autenticar(username, password)
        
        if usuario:
            self.usuario_actual = usuario
            print(f"\n✓ Bienvenido, {usuario.nombre}!")
            print(f"  Rol: {usuario.rol.value.upper()}")
            self.pausar()
            return True
        else:
            print("\n✗ Credenciales incorrectas")
            self.pausar()
            return False
    
    def menu_principal(self):
        """Menú principal del sistema"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado(f"MENÚ PRINCIPAL - {self.usuario_actual.nombre}")
            
            print("\n1. Gestión de Usuarios")
            print("2. Gestión de Inventario")
            print("3. Facturación")
            print("4. Reportes")
            print("0. Cerrar Sesión")
            
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "1":
                if self.usuario_actual.puede_gestionar_usuarios():
                    self.menu_usuarios()
                else:
                    print("\n✗ No tiene permisos para acceder a este módulo")
                    self.pausar()
            elif opcion == "2":
                if self.usuario_actual.puede_gestionar_inventario():
                    self.menu_inventario()
                else:
                    print("\n✗ No tiene permisos para acceder a este módulo")
                    self.pausar()
            elif opcion == "3":
                if self.usuario_actual.puede_facturar():
                    self.menu_facturacion()
                else:
                    print("\n✗ No tiene permisos para acceder a este módulo")
                    self.pausar()
            elif opcion == "4":
                self.menu_reportes()
            elif opcion == "0":
                print("\n✓ Cerrando sesión...")
                self.usuario_actual = None
                break
            else:
                print("\n✗ Opción no válida")
                self.pausar()
    
    def menu_usuarios(self):
        """Menú de gestión de usuarios"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado("GESTIÓN DE USUARIOS")
            
            print("\n1. Crear nuevo usuario")
            print("2. Listar usuarios")
            print("3. Activar/Desactivar usuario")
            print("0. Volver")
            
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "1":
                self.crear_usuario()
            elif opcion == "2":
                self.listar_usuarios()
            elif opcion == "3":
                self.activar_desactivar_usuario()
            elif opcion == "0":
                break
            else:
                print("\n✗ Opción no válida")
                self.pausar()
    
    def crear_usuario(self):
        """Crea un nuevo usuario"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("CREAR NUEVO USUARIO")
        
        print("\nIngrese los datos del nuevo usuario:")
        username = input("Username: ").strip()
        password = input("Contraseña: ").strip()
        nombre = input("Nombre completo: ").strip()
        
        print("\nRoles disponibles:")
        print("1. Administrador")
        print("2. Vendedor")
        rol_opcion = input("Seleccione rol: ").strip()
        
        if rol_opcion == "1":
            rol = Rol.ADMINISTRADOR
        elif rol_opcion == "2":
            rol = Rol.VENDEDOR
        else:
            print("\n✗ Rol no válido")
            self.pausar()
            return
        
        if self.gestor_usuarios.crear_usuario(username, password, nombre, rol):
            print(f"\n✓ Usuario '{username}' creado exitosamente")
        else:
            print(f"\n✗ El username '{username}' ya existe")
        
        self.pausar()
    
    def listar_usuarios(self):
        """Lista todos los usuarios"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("LISTA DE USUARIOS")
        
        usuarios = self.gestor_usuarios.listar_usuarios()
        print(f"\nTotal de usuarios: {len(usuarios)}\n")
        
        for usuario in usuarios:
            estado = "ACTIVO" if usuario.activo else "INACTIVO"
            print(f"  • {usuario.username:15} | {usuario.nombre:30} | {usuario.rol.value:15} | {estado}")
        
        self.pausar()
    
    def activar_desactivar_usuario(self):
        """Activa o desactiva un usuario"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("ACTIVAR/DESACTIVAR USUARIO")
        
        username = input("\nIngrese el username: ").strip()
        print("\n1. Activar")
        print("2. Desactivar")
        opcion = input("Seleccione acción: ").strip()
        
        if opcion == "1":
            if self.gestor_usuarios.activar_usuario(username):
                print(f"\n✓ Usuario '{username}' activado")
            else:
                print(f"\n✗ No se pudo activar el usuario")
        elif opcion == "2":
            if self.gestor_usuarios.desactivar_usuario(username):
                print(f"\n✓ Usuario '{username}' desactivado")
            else:
                print(f"\n✗ No se pudo desactivar el usuario")
        else:
            print("\n✗ Opción no válida")
        
        self.pausar()
    
    def menu_inventario(self):
        """Menú de gestión de inventario"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado("GESTIÓN DE INVENTARIO")
            
            print("\n1. Registrar nuevo producto")
            print("2. Listar productos")
            print("3. Buscar producto")
            print("4. Actualizar producto")
            print("5. Ajustar stock")
            print("6. Productos con stock bajo")
            print("0. Volver")
            
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "1":
                self.registrar_producto()
            elif opcion == "2":
                self.listar_productos()
            elif opcion == "3":
                self.buscar_producto()
            elif opcion == "4":
                self.actualizar_producto()
            elif opcion == "5":
                self.ajustar_stock()
            elif opcion == "6":
                self.productos_stock_bajo()
            elif opcion == "0":
                break
            else:
                print("\n✗ Opción no válida")
                self.pausar()
    
    def registrar_producto(self):
        """Registra un nuevo producto"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("REGISTRAR NUEVO PRODUCTO")
        
        print("\nIngrese los datos del producto:")
        nombre = input("Nombre: ").strip()
        descripcion = input("Descripción: ").strip()
        
        try:
            precio = float(input("Precio: $").strip())
            stock = int(input("Stock inicial: ").strip())
            
            producto = self.gestor_inventario.agregar_producto(nombre, descripcion, precio, stock)
            print(f"\n✓ Producto registrado exitosamente")
            print(f"  ID: {producto.id}")
            print(f"  Nombre: {producto.nombre}")
            print(f"  Precio: ${producto.precio:.2f}")
            print(f"  Stock: {producto.stock}")
        except ValueError:
            print("\n✗ Error: Precio y stock deben ser números válidos")
        
        self.pausar()
    
    def listar_productos(self):
        """Lista todos los productos"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("LISTA DE PRODUCTOS")
        
        productos = self.gestor_inventario.listar_productos()
        print(f"\nTotal de productos: {len(productos)}\n")
        
        for producto in productos:
            print(f"  ID: {producto.id:3d} | {producto.nombre:30} | ${producto.precio:8.2f} | Stock: {producto.stock:4d}")
        
        self.pausar()
    
    def buscar_producto(self):
        """Busca productos por nombre"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("BUSCAR PRODUCTO")
        
        termino = input("\nIngrese término de búsqueda: ").strip()
        productos = self.gestor_inventario.buscar_productos_por_nombre(termino)
        
        if productos:
            print(f"\n✓ Encontrados {len(productos)} producto(s):\n")
            for producto in productos:
                print(f"  {producto}")
        else:
            print("\n✗ No se encontraron productos")
        
        self.pausar()
    
    def actualizar_producto(self):
        """Actualiza los datos de un producto"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("ACTUALIZAR PRODUCTO")
        
        try:
            id_producto = int(input("\nIngrese ID del producto: ").strip())
            producto = self.gestor_inventario.buscar_producto_por_id(id_producto)
            
            if not producto:
                print("\n✗ Producto no encontrado")
                self.pausar()
                return
            
            print(f"\nProducto actual: {producto}")
            print("\n(Deje en blanco para no modificar)")
            
            nombre = input("Nuevo nombre: ").strip()
            descripcion = input("Nueva descripción: ").strip()
            precio_str = input("Nuevo precio: $").strip()
            
            precio = float(precio_str) if precio_str else None
            
            self.gestor_inventario.actualizar_producto(
                id_producto,
                nombre if nombre else None,
                descripcion if descripcion else None,
                precio
            )
            
            print("\n✓ Producto actualizado exitosamente")
        except ValueError:
            print("\n✗ Error en los datos ingresados")
        
        self.pausar()
    
    def ajustar_stock(self):
        """Ajusta el stock de un producto"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("AJUSTAR STOCK")
        
        try:
            id_producto = int(input("\nIngrese ID del producto: ").strip())
            producto = self.gestor_inventario.buscar_producto_por_id(id_producto)
            
            if not producto:
                print("\n✗ Producto no encontrado")
                self.pausar()
                return
            
            print(f"\nProducto: {producto.nombre}")
            print(f"Stock actual: {producto.stock}")
            
            cantidad = int(input("\nCantidad a ajustar (+ para aumentar, - para reducir): ").strip())
            
            if self.gestor_inventario.ajustar_stock(id_producto, cantidad):
                print(f"\n✓ Stock ajustado. Nuevo stock: {producto.stock}")
            else:
                print("\n✗ No se pudo ajustar el stock (stock insuficiente)")
        except ValueError:
            print("\n✗ Error: Ingrese un número válido")
        
        self.pausar()
    
    def productos_stock_bajo(self):
        """Muestra productos con stock bajo"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("PRODUCTOS CON STOCK BAJO")
        
        try:
            umbral = input("\nIngrese umbral de stock (Enter para 5): ").strip()
            umbral = int(umbral) if umbral else 5
            
            productos = self.gestor_inventario.productos_con_stock_bajo(umbral)
            
            if productos:
                print(f"\n⚠ Productos con stock menor a {umbral}:\n")
                for producto in productos:
                    print(f"  {producto}")
            else:
                print(f"\n✓ No hay productos con stock menor a {umbral}")
        except ValueError:
            print("\n✗ Error: Ingrese un número válido")
        
        self.pausar()
    
    def menu_facturacion(self):
        """Menú de facturación"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado("FACTURACIÓN")
            
            print("\n1. Crear nueva factura")
            print("2. Ver facturas")
            print("3. Ver factura específica")
            print("0. Volver")
            
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "1":
                self.crear_factura()
            elif opcion == "2":
                self.listar_facturas()
            elif opcion == "3":
                self.ver_factura()
            elif opcion == "0":
                break
            else:
                print("\n✗ Opción no válida")
                self.pausar()
    
    def crear_factura(self):
        """Crea una nueva factura"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("CREAR NUEVA FACTURA")
        
        print("\n--- DATOS DEL RECEPTOR ---")
        nombre = input("Nombre/Razón Social: ").strip()
        nif = input("Número Identificación: ").strip()
        domicilio = input("Domicilio: ").strip()
        ciudad = input("Ciudad: ").strip()
        pais = input("País: ").strip()
        
        receptor = DatosReceptor(nombre, nif, domicilio, ciudad, pais)
        factura = self.gestor_facturacion.crear_factura(self.usuario_actual, receptor)
        
        print(f"\n✓ Factura {factura.numero_factura} creada")
        
        # Agregar productos
        while True:
            print("\n--- AGREGAR PRODUCTOS ---")
            self.listar_productos()
            
            continuar = input("\n¿Agregar producto? (s/n): ").strip().lower()
            if continuar != 's':
                break
            
            try:
                id_producto = int(input("ID del producto: ").strip())
                cantidad = int(input("Cantidad: ").strip())
                iva_str = input("Tasa IVA (Enter para 15%): ").strip()
                tasa_iva = float(iva_str) / 100 if iva_str else 0.15
                
                if self.gestor_facturacion.agregar_producto_a_factura(factura, id_producto, cantidad, tasa_iva):
                    print(f"\n✓ Producto agregado. Total actual: ${factura.total:.2f}")
                else:
                    print("\n✗ No se pudo agregar el producto (stock insuficiente o no existe)")
            except ValueError:
                print("\n✗ Error en los datos ingresados")
        
        # Finalizar factura
        if len(factura.items) > 0:
            print(f"\n{factura}")
            confirmar = input("\n¿Finalizar factura? (s/n): ").strip().lower()
            
            if confirmar == 's':
                if self.gestor_facturacion.finalizar_factura(factura):
                    print(f"\n✓ Factura {factura.numero_factura} finalizada exitosamente")
                    print("  El stock ha sido actualizado")
                else:
                    print("\n✗ No se pudo finalizar la factura")
        else:
            print("\n⚠ Factura sin productos, quedó como borrador")
        
        self.pausar()
    
    def listar_facturas(self):
        """Lista todas las facturas"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("LISTA DE FACTURAS")
        
        facturas = self.gestor_facturacion.listar_facturas()
        print(f"\nTotal de facturas: {len(facturas)}\n")
        
        for factura in facturas:
            estado = "✓ FINALIZADA" if factura.finalizada else "○ BORRADOR"
            print(f"  {factura.numero_factura} | {factura.fecha.strftime('%d/%m/%Y %H:%M')} | "
                  f"{factura.receptor.nombre:30} | ${factura.total:10.2f} | {estado}")
        
        self.pausar()
    
    def ver_factura(self):
        """Muestra una factura específica"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("VER FACTURA")
        
        numero = input("\nIngrese número de factura: ").strip().upper()
        factura = self.gestor_facturacion.buscar_factura(numero)
        
        if factura:
            print(factura)
        else:
            print("\n✗ Factura no encontrada")
        
        self.pausar()
    
    def menu_reportes(self):
        """Menú de reportes"""
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado("REPORTES")
            
            print("\n1. Ver estadísticas en pantalla")
            print("2. Descargar reporte general en PDF")
            print("3. Descargar factura específica en PDF")
            print("0. Volver")
            
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "1":
                self.mostrar_estadisticas()
            elif opcion == "2":
                self.descargar_reporte_general_pdf()
            elif opcion == "3":
                self.descargar_factura_pdf()
            elif opcion == "0":
                break
            else:
                print("\n✗ Opción no válida")
                self.pausar()
    
    def mostrar_estadisticas(self):
        """Muestra las estadísticas del sistema en pantalla"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("ESTADÍSTICAS DEL SISTEMA")
        
        facturas = self.gestor_facturacion.listar_facturas_finalizadas()
        productos = self.gestor_inventario.listar_productos()
        usuarios = self.gestor_usuarios.listar_usuarios()
        
        print(f"\n📊 ESTADÍSTICAS DEL SISTEMA:")
        print(f"  • Total de usuarios: {len(usuarios)}")
        print(f"  • Total de productos: {len(productos)}")
        print(f"  • Total de facturas: {len(self.gestor_facturacion.listar_facturas())}")
        print(f"  • Facturas finalizadas: {len(facturas)}")
        print(f"  • Facturas en borrador: {len(self.gestor_facturacion.listar_facturas_borrador())}")
        
        if facturas:
            total_vendido = sum(f.total for f in facturas)
            base_imponible = sum(f.base_imponible_total for f in facturas)
            iva_total = sum(f.iva_total for f in facturas)
            print(f"\n💰 VENTAS:")
            print(f"  • Total vendido: ${total_vendido:.2f}")
            print(f"  • Base imponible: ${base_imponible:.2f}")
            print(f"  • IVA recaudado: ${iva_total:.2f}")
            print(f"  • Promedio por factura: ${total_vendido/len(facturas):.2f}")
        
        stock_bajo = self.gestor_inventario.productos_con_stock_bajo()
        if stock_bajo:
            print(f"\n⚠ ALERTAS:")
            print(f"  • Productos con stock bajo: {len(stock_bajo)}")
        
        self.pausar()
    
    def descargar_reporte_general_pdf(self):
        """Genera y descarga un reporte general en PDF"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("DESCARGAR REPORTE GENERAL EN PDF")
        
        try:
            print("\n⏳ Generando reporte PDF...")
            
            usuarios = self.gestor_usuarios.listar_usuarios()
            productos = self.gestor_inventario.listar_productos()
            facturas = self.gestor_facturacion.listar_facturas()
            facturas_finalizadas = self.gestor_facturacion.listar_facturas_finalizadas()
            
            nombre_archivo = self.generador_pdf.generar_reporte_general(
                usuarios, productos, facturas, facturas_finalizadas
            )
            
            print(f"\n✓ Reporte generado exitosamente")
            print(f"  Archivo: {nombre_archivo}")
            print(f"  Ubicación: {os.path.abspath(nombre_archivo)}")
            
        except ImportError:
            print("\n✗ Error: La librería 'reportlab' no está instalada")
            print("  Para instalar, ejecute: pip install reportlab")
        except Exception as e:
            print(f"\n✗ Error al generar el reporte: {str(e)}")
        
        self.pausar()
    
    def descargar_factura_pdf(self):
        """Genera y descarga una factura específica en PDF"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("DESCARGAR FACTURA EN PDF")
        
        numero = input("\nIngrese número de factura: ").strip().upper()
        factura = self.gestor_facturacion.buscar_factura(numero)
        
        if not factura:
            print("\n✗ Factura no encontrada")
            self.pausar()
            return
        
        try:
            print("\n⏳ Generando factura en PDF...")
            
            nombre_archivo = self.generador_pdf.generar_reporte_factura(factura)
            
            print(f"\n✓ Factura generada exitosamente")
            print(f"  Archivo: {nombre_archivo}")
            print(f"  Ubicación: {os.path.abspath(nombre_archivo)}")
            
        except ImportError:
            print("\n✗ Error: La librería 'reportlab' no está instalada")
            print("  Para instalar, ejecute: pip install reportlab")
        except Exception as e:
            print(f"\n✗ Error al generar la factura: {str(e)}")
        
        self.pausar()
    
    def ejecutar(self):
        """Ejecuta el sistema"""
        while True:
            if not self.usuario_actual:
                if not self.login():
                    continuar = input("\n¿Desea intentar nuevamente? (s/n): ").strip().lower()
                    if continuar != 's':
                        print("\n¡Hasta luego!")
                        break
            else:
                self.menu_principal()


def main():
    """Función principal"""
    sistema = SistemaFacturacion()
    sistema.ejecutar()


if __name__ == "__main__":
    main()
