from clases.herencia2.triangulo import Triangulo

class Rectangulo(Triangulo):

    def __init__(self, punto1, punto2):
        super().__init__(0, 0)
        self.punto1_val = punto1
        self.punto2_val = punto2

    def __str__(self):
        return super().__str__() + " " + str(self.punto1_val) + " " + str(self.punto2_val)

    def punto1(self):
        print("Punto 1:", self.punto1_val)

    def punto2(self):
        print("Punto 2:", self.punto2_val)
   