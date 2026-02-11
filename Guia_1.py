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