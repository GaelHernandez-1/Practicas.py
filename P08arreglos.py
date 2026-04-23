# gael oswaldo hernandez rivera
cantidad = int(input("¿Cuántos números quieres ingresar? "))
numeros = []

for i in range(cantidad):
    numero = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(numero)

print("Lista completa:", numeros)
print("Primer elemento:", numeros[0])
print("Último elemento:", numeros[-1])