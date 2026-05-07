# aquí guardo los carros que voy a meter
concesionario = []

# voy a pedir 3 carros porque el profe dijo 3
for i in range(3):
    # dime la marca del carro
    marca = input("Ingrese la marca del carro: ")
    # dime el modelo del carro
    modelo = input("Ingrese el modelo del carro: ")
    # dime cuánto vale el carro
    precio = input("Ingrese el precio del carro: ")

    # aquí junto todo en una cajita llamada diccionario
    carro = {
        "marca": marca,
        "modelo": modelo,
        "precio": precio
    }

    # meto la cajita en la lista de carros
    concesionario.append(carro)

# ahora muestro todos los carros que guardé
for carro in concesionario:
    print(f"Vehículo registrado: Marca {carro['marca']}, Modelo {carro['modelo']}, Precio: ${carro['precio']}")