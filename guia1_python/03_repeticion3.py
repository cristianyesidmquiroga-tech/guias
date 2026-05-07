print("--- Filtro de Seguridad ---")

edad = int(input("Por favor, ingresa tu edad: "))

if edad >= 18:
    print(f"Persona de {edad} años: Acceso PERMITIDO.")
else:
    print(f"Persona de {edad} años: Bloqueada.")