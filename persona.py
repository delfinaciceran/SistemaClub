class Persona:
    def __init__(self, nombre_completo, edad, tipo_identificacion, identificacion, nacionalidad):
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.__tipo_identificacion = tipo_identificacion
        self.__identificacion = identificacion
        self.__nacionalidad = nacionalidad
        
    def mostrar_datos(self):
        print(f"{self.nombre_completo} {self.edad} {self.__tipo_identificacion} {self.__identificacion} {self.__nacionalidad}")
        
    def get_tipo_identificacion(self):
        return self.__tipo_identificacion 

    def get_identificacion(self):
        return self.__identificacion 
    
    def get_nacionalidad(self):
        return self.__nacionalidad  
    
    def set_tipo_identificacion(self, nombre_completo):
        self.nombre_completo = nombre_completo
        
