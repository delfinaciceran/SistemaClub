from club import Club

class ClubDeBatallaNaval(Club):
    def __init__(self):
        self.socios = []
        self.actividades = []
        
    def get_socios(self):
        return self.socios
    
    def get_actividades(self):
        return self.actividades
    
