dias_semana = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")

numero = int(input("Ingresa un número del 1 al 7: "))
print(f"El día correspondiente es: {dias_semana[numero - 1]}")

dias_semana.append("Nuevo día")

