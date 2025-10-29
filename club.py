class Club:
    def __init__(self, nombre, descripcion, ubicacion, presidente, fecha_fundacion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.ubicacion = ubicacion
        self.__presidente = presidente
        self.__fecha_fundacion = fecha_fundacion
        
    def mostras_info(self):
        print(f"{self.nombre} {self.ubicacion} {self.__presidente} {self.__fecha_fundacion}")
    
    def get_presidente(self):
        return self.__presidente
    
    def get_fecha_fundacion(self):
        return self.__fecha_fundacion

    def set_presidente(self, presidente):
       self.__presidente = presidente

    def set_fecha_fundacion(self, fecha_fundacion):
       self.__fecha_fundacion = fecha_fundacion


    
    
    
    
    

        