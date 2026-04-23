# gael oswaldo hernandez rivera
texto = input("Ingresa un texto: ")

print("Texto en mayúsculas:", texto.upper())
print("Cantidad de caracteres:", len(texto))
palabra = input("¿Qué palabra quieres reemplazar?: ")
nueva = input("¿Por cuál palabra la reemplazamos?: ")
print("Texto modificado:", texto.replace(palabra, nueva))