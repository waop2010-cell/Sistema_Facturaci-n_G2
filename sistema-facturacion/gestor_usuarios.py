"""
Gestor de usuarios para el sistema de facturación
"""
from typing import List, Optional
from models import Usuario, Rol


class GestorUsuarios:
    """Gestiona las operaciones relacionadas con usuarios"""
    
    def __init__(self):
        self.usuarios: List[Usuario] = []
        self._crear_usuarios_default()
    
    def _crear_usuarios_default(self):
        """Crea usuarios por defecto: administrador y vendedor"""
        # Usuario administrador
        admin = Usuario(
            username="admin",
            password="admin123",
            nombre="Administrador del Sistema",
            rol=Rol.ADMINISTRADOR
        )
        self.usuarios.append(admin)
        
        # Usuario vendedor
        vendedor = Usuario(
            username="vendedor",
            password="vendedor123",
            nombre="Vendedor Principal",
            rol=Rol.VENDEDOR
        )
        self.usuarios.append(vendedor)
    
    def autenticar(self, username: str, password: str) -> Optional[Usuario]:
        """
        Autentica un usuario con sus credenciales
        Retorna el usuario si las credenciales son correctas, None en caso contrario
        """
        for usuario in self.usuarios:
            if usuario.username == username and usuario.password == password and usuario.activo:
                return usuario
        return None
    
    def crear_usuario(self, username: str, password: str, nombre: str, rol: Rol) -> bool:
        """
        Crea un nuevo usuario en el sistema
        Retorna True si se creó exitosamente, False si el username ya existe
        """
        # Verificar si el username ya existe
        if any(u.username == username for u in self.usuarios):
            return False
        
        nuevo_usuario = Usuario(username, password, nombre, rol)
        self.usuarios.append(nuevo_usuario)
        return True
    
    def listar_usuarios(self) -> List[Usuario]:
        """Retorna la lista de todos los usuarios"""
        return self.usuarios
    
    def buscar_usuario(self, username: str) -> Optional[Usuario]:
        """Busca un usuario por su username"""
        for usuario in self.usuarios:
            if usuario.username == username:
                return usuario
        return None
    
    def desactivar_usuario(self, username: str) -> bool:
        """Desactiva un usuario (no puede ser el admin principal)"""
        if username == "admin":
            return False
        
        usuario = self.buscar_usuario(username)
        if usuario:
            usuario.activo = False
            return True
        return False
    
    def activar_usuario(self, username: str) -> bool:
        """Activa un usuario"""
        usuario = self.buscar_usuario(username)
        if usuario:
            usuario.activo = True
            return True
        return False
