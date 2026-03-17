class Figura(object):
    
    def __init__(self, nombre, color1, color2):
        self.nombre = nombre
        self.color1 = color1
        self.color2 = color2

    def dibujar(self):
        print("Dibujando figura...")

    def establecercolor(self):
        print("Estableciendo color...")

    def obtenercolor(self):
        print("El color es:", self.color2)

    def __str__(self):
        return f"{self.nombre} {self.color1} {self.color2}"