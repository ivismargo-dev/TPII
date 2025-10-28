from operaciones.suma import sumar
from operaciones.resta import restar
from operaciones.multiplicacion import multiplicar
from operaciones.division import dividir
from operaciones.modulo import calcular_modulo
from operaciones.exponente import potenciar

def menu():
    print("=== Calculadora Modular ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Módulo")
    print("6. Exponente")
    print("0. Salir")

while True:
    menu()
    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("¡Hasta pronto!")
        break

    i = float(input("Ingresa el primer número: "))
    g = float(input("Ingresa el segundo número: "))

    if opcion == "1":
        print("Resultado:", sumar(i, g))
    elif opcion == "2":
        print("Resultado:", restar(i, g))
    elif opcion == "3":
        print("Resultado:", multiplicar(i, g))
    elif opcion == "4":
        print("Resultado:", dividir(i, g))
    elif opcion == "5":
        print("Resultado:", calcular_modulo(i, g))
    elif opcion == "6":
        print("Resultado:", potenciar(i, g))
    else:
        print("Opción no válida, intenta nuevamente.")
