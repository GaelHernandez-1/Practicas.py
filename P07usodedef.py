# gael oswaldo hernandez rivera
def saludar(nombre):
    print("Hola,", nombre)

def sumar(a, b):
    return a + b

nombre = input("Ingresa tu nombre: ")
saludar(nombre)

x = int(input("Ingresa el primer número: "))
y = int(input("Ingresa el segundo número: "))
print("La suma es:", sumar(x, y))