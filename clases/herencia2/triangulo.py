from clases.herencia2.circulo import Circulo

class Triangulo(Circulo):

    def __init__(self, base, altura):
        super().__init__(0)
        self.base_val = base
        self.altura_val = altura

    def __str__(self):
        return super().__str__() + " " + str(self.base_val) + " " + str(self.altura_val)

    def base(self):
        print("Base de la figura:", self.base_val)

    def altura(self):
        print("Altura de la figura:", self.altura_val)
