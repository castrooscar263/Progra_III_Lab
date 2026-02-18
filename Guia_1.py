# ================================
# CALCULADORA CIENTÍFICA ACUMULATIVA
# Ingeniería Mecatrónica - 3er semestre
# ================================

import math

# -------------------------------
# FUNCIONES MATEMÁTICAS
# -------------------------------

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b

def seno(x):
    return math.sin(math.radians(x))

def coseno(x):
    return math.cos(math.radians(x))

def tangente(x):
    return math.tan(math.radians(x))

def raiz_enesima(a, n):
    if n == 0:
        raise ValueError("El índice no puede ser cero.")
    return a ** (1/n)

def potencia_enesima(a, n):
    return a ** n

def factorial(n):
    if n < 0:
        raise ValueError("No existe factorial negativo.")
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

def fibonacci(n):
    if n < 0:
        raise ValueError("No existe Fibonacci negativo.")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def mcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)

def mcd(a, b):
    return math.gcd(a, b)

def calcular_iva(precio, porcentaje):
    iva = precio * (porcentaje / 100)
    total = precio + iva
    return iva, total


# -------------------------------
# FUNCIÓN PRINCIPAL
# -------------------------------

def calculadora():

    acumulador = 0
    historial = []

    while True:

        print("\n" + "="*45)
        print("      CALCULADORA CIENTÍFICA ACUMULATIVA")
        print("="*45)
        print("Resultado acumulado actual:", acumulador)
        print("="*45)
        print("1.  Suma")
        print("2.  Resta")
        print("3.  Multiplicación")
        print("4.  División")
        print("5.  Seno")
        print("6.  Coseno")
        print("7.  Tangente")
        print("8.  Raíz enésima")
        print("9.  Potencia enésima")
        print("10. Factorial")
        print("11. Fibonacci")
        print("12. MCM")
        print("13. MCD")
        print("14. Calcular IVA")
        print("15. Ver historial")
        print("0.  Salir")
        print("="*45)

        opcion = input("Seleccione una opción: ")

        try:

            # OPERACIONES BINARIAS USAN EL ACUMULADOR
            if opcion == "1":
                b = float(input("Ingrese el número a sumar: "))
                acumulador = suma(acumulador, b)
                historial.append(f"Suma con {b}")

            elif opcion == "2":
                b = float(input("Ingrese el número a restar: "))
                acumulador = resta(acumulador, b)
                historial.append(f"Resta con {b}")

            elif opcion == "3":
                b = float(input("Ingrese el número a multiplicar: "))
                acumulador = multiplicacion(acumulador, b)
                historial.append(f"Multiplicación con {b}")

            elif opcion == "4":
                b = float(input("Ingrese el número divisor: "))
                acumulador = division(acumulador, b)
                historial.append(f"División entre {b}")

            elif opcion == "5":
                acumulador = seno(acumulador)
                historial.append("Seno")

            elif opcion == "6":
                acumulador = coseno(acumulador)
                historial.append("Coseno")

            elif opcion == "7":
                acumulador = tangente(acumulador)
                historial.append("Tangente")

            elif opcion == "8":
                n = int(input("Ingrese el índice de la raíz: "))
                acumulador = raiz_enesima(acumulador, n)
                historial.append(f"Raíz {n}")

            elif opcion == "9":
                n = float(input("Ingrese el exponente: "))
                acumulador = potencia_enesima(acumulador, n)
                historial.append(f"Potencia {n}")

            elif opcion == "10":
                n = int(input("Ingrese el número: "))
                acumulador = factorial(n)
                historial.append(f"Factorial de {n}")

            elif opcion == "11":
                n = int(input("Ingrese la posición Fibonacci: "))
                acumulador = fibonacci(n)
                historial.append(f"Fibonacci {n}")

            elif opcion == "12":
                a = int(input("Ingrese el primer número: "))
                b = int(input("Ingrese el segundo número: "))
                acumulador = mcm(a, b)
                historial.append(f"MCM {a},{b}")

            elif opcion == "13":
                a = int(input("Ingrese el primer número: "))
                b = int(input("Ingrese el segundo número: "))
                acumulador = mcd(a, b)
                historial.append(f"MCD {a},{b}")

            elif opcion == "14":
                precio = float(input("Ingrese el precio: "))
                porcentaje = float(input("Ingrese el porcentaje de IVA: "))
                iva, total = calcular_iva(precio, porcentaje)
                acumulador = total
                historial.append("Cálculo IVA")

            elif opcion == "15":
                print("\nHistorial de operaciones:")
                for op in historial:
                    print("-", op)

            elif opcion == "0":
                print("Gracias por usar la calculadora.")
                break

            else:
                print("Opción inválida.")

        except Exception as e:
            print("Error:", e)


calculadora()
