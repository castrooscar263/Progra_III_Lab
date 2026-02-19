from operaciones_basicas import OperacionesBasicas
from operaciones_avanzadas import OperacionesAvanzadas
from utilidades import pedir_numero
class Calculadora:
    def __init__(self):
        self.resultado = 0
        self.inicial = True
        self.basicas = OperacionesBasicas()
        self.avanzadas = OperacionesAvanzadas()
    def mostrar_menu(self):
        print("\n--- CALCULADORA ---")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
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
    def ejecutar(self):
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ")
            try:
                # BÁSICAS
                if opcion == "1":  # SUMA
                    if self.inicial:
                        a = pedir_numero("Ingrese el primer número: ")
                        b = pedir_numero("Ingrese el segundo número: ")
                        self.resultado = self.basicas.suma(a, b)
                        self.inicial = False
                    else:
                        num = pedir_numero("Ingrese el número a sumar: ")
                        self.resultado = self.basicas.suma(self.resultado, num)
                elif opcion == "2":  # RESTA
                    if self.inicial:
                        a = pedir_numero("Ingrese el primer número: ")
                        b = pedir_numero("Ingrese el segundo número: ")
                        self.resultado = self.basicas.resta(a, b)
                        self.inicial = False
                    else:
                        num = pedir_numero("Ingrese el número a restar: ")
                        self.resultado = self.basicas.resta(self.resultado, num)
                elif opcion == "3":  # MULTIPLICACIÓN
                    if self.inicial:
                        a = pedir_numero("Ingrese el primer número: ")
                        b = pedir_numero("Ingrese el segundo número: ")
                        self.resultado = self.basicas.multiplicacion(a, b)
                        self.inicial = False
                    else:
                        num = pedir_numero("Ingrese el número a multiplicar: ")
                        self.resultado = self.basicas.multiplicacion(self.resultado, num)
                elif opcion == "4":  # DIVISIÓN
                    if self.inicial:
                        a = pedir_numero("Ingrese el primer número: ")
                        b = pedir_numero("Ingrese el segundo número: ")
                        self.resultado = self.basicas.division(a, b)
                        self.inicial = False
                    else:
                        num = pedir_numero("Ingrese el número a dividir: ")
                        self.resultado = self.basicas.division(self.resultado, num)
                # AVANZADAS
                elif opcion == "5":
                    ang = pedir_numero("Ingrese el ángulo en grados: ")
                    self.resultado = self.avanzadas.seno(ang)
                    self.inicial = False
                elif opcion == "6":
                    ang = pedir_numero("Ingrese el ángulo en grados: ")
                    self.resultado = self.avanzadas.coseno(ang)
                    self.inicial = False
                elif opcion == "7":
                    ang = pedir_numero("Ingrese el ángulo en grados: ")
                    self.resultado = self.avanzadas.tangente(ang)
                    self.inicial = False
                elif opcion == "8":
                    base = pedir_numero("Ingrese la base: ")
                    exp = pedir_numero("Ingrese el exponente: ")
                    self.resultado = self.avanzadas.potencia(base, exp)
                    self.inicial = False
                elif opcion == "9":
                    num = pedir_numero("Ingrese el número: ")
                    indice = pedir_numero("Ingrese el índice de la raíz: ")
                    self.resultado = self.avanzadas.raiz_enesima(num, indice)
                    self.inicial = False
                elif opcion == "10":
                    n = pedir_numero("Ingrese el número: ")
                    self.resultado = self.avanzadas.factorial(n)
                    self.inicial = False
                elif opcion == "11":
                    n = pedir_numero("Ingrese la posición en Fibonacci: ")
                    self.resultado = self.avanzadas.fibonacci(n)
                    self.inicial = False
                elif opcion == "12":
                    a = pedir_numero("Ingrese el primer número: ")
                    b = pedir_numero("Ingrese el segundo número: ")
                    self.resultado = self.avanzadas.mcd(a, b)
                    self.inicial = False
                elif opcion == "13":
                    a = pedir_numero("Ingrese el primer número: ")
                    b = pedir_numero("Ingrese el segundo número: ")
                    self.resultado = self.avanzadas.mcm(a, b)
                    self.inicial = False
                elif opcion == "14":
                    valor = pedir_numero("Ingrese el valor: ")
                    porcentaje = pedir_numero("Ingrese el porcentaje de IVA: ")
                    self.resultado = self.avanzadas.calcular_iva(valor, porcentaje)
                    self.inicial = False
                elif opcion == "15":
                    self.resultado = 0
                    self.inicial = True
                    print("Resultado reiniciado.")
                elif opcion == "0":
                    print("Saliendo...")
                    break
                else:
                    print("Opción inválida.")
                print("Resultado actual:", self.resultado)
            except Exception as e:
                print("Error:", e)
if __name__ == "__main__":
    calc = Calculadora()
    calc.ejecutar()
