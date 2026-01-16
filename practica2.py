import os

a = float(input("Ingrese el primer número: "))
b = float(input("Ingrese el segundo número: "))

def funcion1(a, b):
    suma = a + b
    return suma

def funcion2(a, b):
    resta = a - b
    return resta

def funcion3(a, b):
    multiplicacion = a * b
    return multiplicacion

def funcion4(a, b):
    if b != 0:
        division = a / b
        return division
    else:
        return "Error: división entre cero"

def funcion5():
    os.system("cls")

resultado = funcion1(a, b)
print("Resultado suma:", resultado)

resultado = funcion2(a, b)
print("Resultado resta:", resultado)

resultado = funcion3(a, b)
print("Resultado multiplicación:", resultado)

resultado = funcion4(a, b)
print("Resultado división:", resultado)