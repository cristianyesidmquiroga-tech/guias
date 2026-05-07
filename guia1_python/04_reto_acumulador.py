total_compra = 0

for i in range(1, 6):
    precio = float(input(f"Ingrese el precio del producto {i}: "))
    total_compra = total_compra + precio

print(f"El costo total de la compra es: ${total_compra}")