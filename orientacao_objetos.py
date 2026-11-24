'''
Este arquivo contém exemplos de orientação a objetos em Python.
'''
class Triangulo:
    def __init__(self, lado1, lado2, lado3, base, altura):
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura / 2

    def perimetro(self):
        return self.lado1 + self.lado2 + self.lado3

t1 = Triangulo(3, 4, 5, 6, 7)
print(t1.area())

t2 = Triangulo(5, 12, 13, 8, 10)
print(t2.area())
print(t1.perimetro())
print(t2.perimetro())

