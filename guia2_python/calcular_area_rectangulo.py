def calcular_area_rectangulo(base: float, altura: float) -> float:
    return base * altura

base_usuario = float(input("Ingrese la base del rectángulo: "))
altura_usuario = float(input("Ingrese la altura del rectángulo: "))

resultado = calcular_area_rectangulo(base_usuario, altura_usuario)
print(f"El área del rectángulo es: {resultado}")