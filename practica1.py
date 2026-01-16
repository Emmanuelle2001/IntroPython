a = 3
b = 4

resultado = 0
x = 0
operacion = ""

while x < b:
    resultado += a
    operacion += str(a)
    if x < b - 1:
        operacion += "+"
    x += 1

print(operacion + "=" + str(resultado))