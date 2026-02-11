#Calculadora Científica
import math
#Creacion de funciones Suma, Resta, Multiplicación, División, Funciones trigonométricas: Sen, Cos, Tan, Raíz enésima, Potencia enésima, Factorial, Numero n de la serie de Fibonacci, Mínimo común múltiplo de 2 números, Máximo común divisor de 2 números, Calcular el porcentaje de IVA (El valor del porcentaje debe ser ingresadopor el usuario)
def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b
def seno(x):
    return math.sin(math.radians(x))
def coseno(x):
    return math.cos(math.radians(x))
def tangente(x):
    return math.tan(math.radians(x))
def raiz_enesima(a, n):
    if n == 0:
        return "Error: No se puede calcular la raíz enésima con n=0"
    return a ** (1/n)
def potencia_enesima(a, n):
    return a ** n
def factorial(n):
    if n < 0:
        return "Error: No se puede calcular el factorial de un número negativo"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
def fibonacci(n):
    if n < 0:
        return "Error: No se puede calcular la serie de Fibonacci para un número negativo"
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
def mcm(a, b):
    return abs(a * b) // math.gcd(a, b)
def mcd(a, b):
    return math.gcd(a, b)
def calcular_iva(precio, porcentaje):
    return precio * (porcentaje / 100)