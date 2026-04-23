# gael oaswaldo hernandez rivera
precio = float(input("Ingresa el precio del producto: "))
descuento = float(input("Ingresa el porcentaje de descuento: "))

precio_final = precio - (precio * descuento / 100)
print("Precio final con descuento:", precio_final)