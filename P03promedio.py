# gael oswaldo hernandez rivera
cantidad = int(input("¿Cuántas calificaciones vas a ingresar? "))
suma = 0

for i in range(cantidad):
    calificacion = float(input(f"Ingresa la calificación {i+1}: "))
    suma += calificacion

promedio = suma / cantidad
print("El promedio es:", promedio)