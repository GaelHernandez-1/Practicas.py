# gael oswaldo hernandez rivera
try:
    numero = int(input("Ingresa un número: "))
    print("Número ingresado:", numero)
except ValueError:
    print("Error: Debes ingresar un número válido.")
finally:
    print("Fin del programa.")