impuesto_nacional: float = 0.19

def calcular_descuento(precio: float) -> float:
    descuento_local: float = precio * 0.10
    precio_con_impuesto: float = precio + (precio * impuesto_nacional)
    return precio_con_impuesto - descuento_local

precio_usuario = float(input("Ingrese el precio base: "))
resultado: float = calcular_descuento(precio_usuario)

print(f"Precio final: {resultado}")