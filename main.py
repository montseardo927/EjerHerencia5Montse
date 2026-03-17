from clases.herencia1.figura import Figura
from clases.herencia2.circulo import Circulo
from clases.herencia2.triangulo import Triangulo
from clases.herencia2.rectangulo import Rectangulo

def main():

    fig = Figura("triangulo", "verde", "rojo")
    print(fig)

    fig.dibujar()
    fig.establecercolor()
    fig.obtenercolor()

    cir = Circulo(17.17)
    print(cir)
    cir.mostrar_radio()
    
    tri=Triangulo(6,12)
    print (tri)
    tri.altura()
    tri.base()
    
    rec=Rectangulo(15,64)
    print(rec)
    rec.punto1()
    rec.punto2()
    
if __name__ == '__main__':
    main()
    