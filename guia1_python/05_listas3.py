
mis_amigos = []

for i in range(3):
    nombre = input(f"Ingrese el nombre del amigo {i+1}: ")
    mis_amigos.append(nombre)

for amigo in mis_amigos:
    print(f"Hola {amigo}, ¡qué gusto verte!")

colores = ["rojo", "azul", "verde"]
print(f"Lista inicial de colores: {colores}")

color_no_gusta = input("Escribe un color que no te guste: ")
if color_no_gusta in colores:
    colores.remove(color_no_gusta)
    print(f"Lista final de colores: {colores}")
else:
    print("Ese color no está en la lista.")