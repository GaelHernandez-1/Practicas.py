# gael oswaldo hernandez rivera
cantidad = int(input("¿Cuántas frutas quieres ingresar? "))
frutas = []

for i in range(cantidad):
    fruta = input(f"Ingrese la fruta {i+1}: ")
    frutas.append(fruta)

print("Lista de frutas:", frutas)