# Sistema de Facturación, Inventario y Gestión de Usuarios

Sistema completo de facturación con gestión de inventario, usuarios y generación de reportes en PDF.

## 🚀 Características

### 1. **Gestión de Usuarios** (Solo Administradores)
- Crear usuarios con roles (Administrador/Vendedor)
- Listar todos los usuarios
- Activar/Desactivar usuarios
- Sistema de autenticación con login

### 2. **Gestión de Inventario** (Solo Administradores)
- Registrar nuevos productos con nombre, descripción, precio y stock
- Listar todos los productos
- Buscar productos por nombre
- Actualizar datos de productos
- Ajustar stock (aumentar/reducir)
- Alertas de productos con stock bajo

### 3. **Facturación** (Administradores y Vendedores)
- Crear facturas con datos fiscales completos
- Agregar productos a la factura
- Cálculo automático de:
  - Base imponible
  - IVA (configurable)
  - Total
- Actualización automática de stock al finalizar
- Ver historial de facturas
- Consultar factura específica
- **Generar factura en PDF**

### 4. **Reportes**
- Ver estadísticas en pantalla
- **Descargar reporte general en PDF** con:
  - Lista de usuarios
  - Inventario completo
  - Facturas y ventas
  - Estadísticas financieras
- **Descargar factura específica en PDF**

## 📋 Requisitos

- Python 3.7 o superior
- Librerías:
  - `reportlab` (para generación de PDFs)

## 🔧 Instalación

1. Clonar o descargar el proyecto

2. Instalar dependencias:
```bash
pip install reportlab
```

## 🎯 Uso

1. Ejecutar el sistema:
```bash
python main.py
```

2. Credenciales por defecto:
   - **Usuario:** `admin`
   - **Contraseña:** `admin123`
   - **Rol:** Administrador (acceso completo)

## 📁 Estructura del Proyecto

```
sistema-facturacion/
│
├── models.py                 # Modelos de datos (Usuario, Producto, Factura, etc.)
├── gestor_usuarios.py        # Gestión de usuarios
├── gestor_inventario.py      # Gestión de inventario
├── gestor_facturacion.py     # Gestión de facturación
├── generador_pdf.py          # Generación de reportes en PDF
├── main.py                   # Aplicación principal
└── README.md                 # Este archivo
```

## 📊 Datos Fiscales de la Factura

Las facturas incluyen todos los datos obligatorios:

### Del Emisor:
- Razón social
- NIF/CIF
- Domicilio fiscal
- Ciudad, código postal y país

### Del Receptor:
- Nombre/Razón social
- NIF/CIF
- Domicilio
- Ciudad, código postal y país

### De la Factura:
- Número de factura único y correlativo
- Serie de factura
- Fecha de emisión

### Detalle de Productos:
- Descripción del bien/servicio
- Cantidad
- Precio unitario
- Base imponible
- IVA aplicable
- Importe total

## 🔐 Roles y Permisos

### Administrador
- ✅ Gestionar usuarios (crear, activar, desactivar)
- ✅ Gestionar inventario (CRUD completo)
- ✅ Crear y gestionar facturas
- ✅ Ver reportes y descargar PDFs

### Vendedor
- ❌ No puede gestionar usuarios
- ❌ No puede gestionar inventario
- ✅ Crear y gestionar facturas
- ✅ Ver reportes y descargar PDFs

## 📦 Productos Demo

El sistema incluye 5 productos de demostración:
- Laptop Dell XPS 15 - $1299.99 (Stock: 10)
- Mouse Logitech MX Master - $89.99 (Stock: 25)
- Teclado Mecánico Keychron - $129.99 (Stock: 15)
- Monitor LG 27" - $399.99 (Stock: 8)
- Webcam Logitech C920 - $79.99 (Stock: 20)

## 🎨 Funcionalidades de PDF

### Reporte General
Incluye:
- Lista completa de usuarios con roles y estado
- Inventario completo con precios y stock
- Últimas 10 facturas finalizadas
- Estadísticas financieras (ventas, IVA, promedios)
- Alertas de stock bajo

### Factura Individual
Incluye:
- Todos los datos fiscales del emisor y receptor
- Detalle completo de productos/servicios
- Cálculos de base imponible, IVA y total
- Información del vendedor
- Estado de la factura

## 🛠️ Flujo de Trabajo Típico

1. **Login** como administrador
2. **Crear usuarios** vendedores
3. **Registrar productos** en el inventario
4. **Crear facturas** con los productos
5. **Finalizar facturas** (actualiza stock automáticamente)
6. **Descargar reportes** en PDF

## ⚠️ Notas Importantes

- Los PDFs se generan en la misma carpeta donde se ejecuta el sistema
- El stock se actualiza automáticamente al finalizar una factura
- Las facturas en borrador no actualizan el stock
- El usuario admin no puede ser desactivado
- Los datos se almacenan en memoria (se pierden al cerrar el sistema)

## 🔮 Mejoras Futuras

- Persistencia de datos en base de datos (SQLite/PostgreSQL)
- Hash de contraseñas con bcrypt
- Exportar a Excel
- Dashboard web con Flask/Django
- API REST
- Backup automático de datos
- Múltiples series de facturación
- Soporte para descuentos y promociones

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo y comercial.

## 👨‍💻 Autor

Sistema desarrollado para gestión de facturación, inventario y usuarios con generación de reportes en PDF.

---

**Versión:** 1.0.0  
**Fecha:** Noviembre 2025
