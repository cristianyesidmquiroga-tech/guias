carrito_compras = ["Leche", "Huevos", "Pan"]
print(f"Carrito inicial: {carrito_compras}")

carrito_compras.append("Café")
print(f"Agregué Café: {carrito_compras}")

carrito_compras.remove("Leche")
print(f"Quité la Leche: {carrito_compras}")

carrito_compras[0] = "Huevos Campesinos"
print(f"Cambié los huevos normales: {carrito_compras}")