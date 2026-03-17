from clases.herencia1.figura import Figura

class Circulo(Figura):

    def __init__(self, radio):
        super().__init__("circulo", "negro", "morado")
        self.radio = radio

    def __str__(self):
        return super().__str__() + " " + str(self.radio)

    def mostrar_radio(self):
        print("Radio de la figura:", self.radio)