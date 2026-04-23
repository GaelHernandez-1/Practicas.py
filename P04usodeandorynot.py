# gael oswaldo hernandez rivera
edad = int(input("Ingresa tu edad: "))
permiso = input("¿Tienes permiso de tus padres? (si/no): ")

permiso_padres = permiso.lower() == "si"

if edad >= 18 and permiso_padres:
    print("Puedes entrar sin problema.")
elif edad >= 18 or permiso_padres:
    print("Puedes entrar con condiciones.")
else:
    print("No puedes entrar.")

print("Negación con NOT:", not permiso_padres)