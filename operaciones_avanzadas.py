import math
class OperacionesAvanzadas:
    def seno(self, x):
        return math.sin(math.radians(x))
    def coseno(self, x):
        return math.cos(math.radians(x))
    def tangente(self, x):
        return math.tan(math.radians(x))
    def potencia(self, base, exponente):
        return base ** exponente
    def raiz_enesima(self, numero, indice):
        if numero < 0 and indice % 2 == 0:
            raise ValueError("Resultado imaginario")
        return numero ** (1/indice)
    def factorial(self, n):
        if n < 0:
            raise ValueError("No existe factorial negativo")
        return math.factorial(int(n))
    def fibonacci(self, n):
        if n < 0:
            raise ValueError("No existe fibonacci negativo")
        a, b = 0, 1
        for _ in range(int(n)):
            a, b = b, a + b
        return a
    def mcd(self, a, b):
        return math.gcd(int(a), int(b))
    def mcm(self, a, b):
        return abs(int(a*b)) // math.gcd(int(a), int(b))
    def calcular_iva(self, valor, porcentaje):
        return valor + (valor * porcentaje / 100)
