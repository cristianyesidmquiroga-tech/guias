def calcular_salario_neto(salario_base: float, bonificacion: float = 0.0) -> float:
    descuento: float = salario_base * 0.08
    salario_neto: float = salario_base - descuento + bonificacion
    return salario_neto

salario_usuario = float(input("Ingrese el salario base: "))
bonificacion_usuario = float(input("Ingrese la bonificación (0 si no aplica): "))

resultado = calcular_salario_neto(salario_usuario, bonificacion_usuario)
print(f"El salario neto es: {resultado}")