"""
Pedir al usuario que ingrese 20 números repetidos y sin repetir, los almacene en una lista
y luego muestre la lista ordenada de menor a mayor, tambien nos diga cuantos son repetidos y cuantas veces
se repitieron, separarlos entre pares e impares.

[5.3,2,8,5,3,2,1,4,7,9,6,5,3,2,1,0,4,6,8,9]

5-2
2-3
3-3

pares: [2,8,4,6]
impares: [5,3,1,7,9]
"""

numeros = []

for i in range(20):
    num = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

num_ordenados = sorted(numeros)

repetidos = {}
for num in numeros:
    if numeros.count(num) > 1:
        repetidos[num] = numeros.count(num)

pares = []
impares = []

for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("\nLista original:")
print(numeros)

print("\nLista ordenada de menor a mayor:")
print(num_ordenados)

print("\nNúmeros repetidos y cuántas veces se repiten:")
if repetidos:
    for num, veces in repetidos.items():
        print(f"El número {num} se repite {veces} veces")
else:
    print("No hay números repetidos")

print("\nCantidad de números repetidos:")
print(len(repetidos))

print("\nNúmeros pares:")
print(pares)

print("\nNúmeros impares:")
print(impares)