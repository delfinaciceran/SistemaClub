class Socio:
    def __init__(self, fecha_inscipcion, estado, usuario, contraseña):
        self.clubes = []
        self.cuotas = []
        self.fecha_inscripcion = fecha_inscipcion
        self.estado = estado
        self.__usuario = usuario
        self.__contraseña = contraseña
        
    def get_usuario(self):
        return self.__usuario
    
    def get_contraseña(self):
        return self.__contraseña
    
    def set_usuario(self, usuario):
        self.__usuario = usuario
    
    def set_contraseña(self, contraseña):
        self.__contraseña = contraseña