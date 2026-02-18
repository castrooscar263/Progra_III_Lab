import math
class Calculadora:

    def __init__(self, valor_inicial=0):
        self.resultado = valor_inicial

    def sumar(self, valor):
        self.resultado += valor

    def restar(self, valor):
        self.resultado -= valor

    def multiplicar(self, valor):
        self.resultado *= valor

    def dividir(self, valor):
        if valor == 0:
            raise ValueError("Error: No se puede dividir por cero.")
        self.resultado /= valor

    def seno(self):
        self.resultado = math.sin(math.radians(self.resultado))

    def coseno(self):
        self.resultado = math.cos(math.radians(self.resultado))

    def tangente(self):
        self.resultado = math.tan(math.radians(self.resultado))

    def potencia(self, exponente):
        self.resultado = self.resultado ** exponente

    def raiz(self, indice):
        if self.resultado < 0 and indice % 2 == 0:
            raise ValueError("Error: Resultado imaginario.")
        self.resultado = self.resultado ** (1/indice)

    def factorial(self):
        if self.resultado < 0 or not float(self.resultado).is_integer():
            raise ValueError("Error: Solo enteros positivos.")
        self.resultado = math.factorial(int(self.resultado))

    def fibonacci(self, n):
        if n < 0:
            raise ValueError("Error: No existe Fibonacci negativo.")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        self.resultado = a

    def mcd(self, a, b):
        self.resultado = math.gcd(a, b)

    def mcm(self, a, b):
        self.resultado = abs(a*b) // math.gcd(a, b)

    def calcular_iva(self, porcentaje):
        self.resultado = self.resultado * (1 + porcentaje/100)

    def mostrar(self):
        print(f"\nResultado actual: {self.resultado}")
        
def menu():
    print("\n     CALCULADORA ACUMULATIVA     ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Seno")
    print("6. Coseno")
    print("7. Tangente")
    print("8. Potencia")
    print("9. Raíz enésima")
    print("10. Factorial")
    print("11. Fibonacci")
    print("12. MCD")
    print("13. MCM")
    print("14. Calcular IVA")
    print("15. Reiniciar resultado")
    print("0. Salir")

def main():

    valor_inicial = float(input("Ingrese valor inicial: "))
    calc = Calculadora(valor_inicial)

    while True:
        try:
            menu()
            opcion = int(input("Seleccione opción: "))

            if opcion == 0:
                print("Calculadora cerrada.")
                break

            elif opcion == 1:
                calc.sumar(float(input("Valor: ")))

            elif opcion == 2:
                calc.restar(float(input("Valor: ")))

            elif opcion == 3:
                calc.multiplicar(float(input("Valor: ")))

            elif opcion == 4:
                calc.dividir(float(input("Valor: ")))

            elif opcion == 5:
                calc.seno()

            elif opcion == 6:
                calc.coseno()

            elif opcion == 7:
                calc.tangente()

            elif opcion == 8:
                calc.potencia(float(input("Exponente: ")))

            elif opcion == 9:
                calc.raiz(float(input("Índice: ")))

            elif opcion == 10:
                calc.factorial()

            elif opcion == 11:
                calc.fibonacci(int(input("Posición n: ")))

            elif opcion == 12:
                a = int(input("Número 1: "))
                b = int(input("Número 2: "))
                calc.mcd(a, b)

            elif opcion == 13:
                a = int(input("Número 1: "))
                b = int(input("Número 2: "))
                calc.mcm(a, b)

            elif opcion == 14:
                calc.calcular_iva(float(input("Porcentaje IVA: ")))

            elif opcion == 15:
                calc.resultado = 0
                print("Resultado reiniciado.")

            else:
                print("Opción inválida.")

            calc.mostrar()

        except ValueError as e:
            print(e)

if __name__ == "__main__":
    main()
