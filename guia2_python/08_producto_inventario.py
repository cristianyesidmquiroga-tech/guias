class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre: str = nombre
        self.precio: float = precio
        self.stock: int = stock

    def vender(self, cantidad: int) -> None:
        try:
            if cantidad > self.stock:
                raise ValueError("Stock insuficiente")
            self.stock -= cantidad
            print(f"Venta exitosa: {cantidad} unidades de {self.nombre}. Stock restante: {self.stock}")
        except ValueError as e:
            print(f"Advertencia: {e}")


class ProductoPerecedero(Producto):
    def __init__(self, nombre: str, precio: float, stock: int, dias_vencimiento: int):
        super().__init__(nombre, precio, stock)
        self.dias_vencimiento: int = dias_vencimiento


pan = ProductoPerecedero("Pan", 2000.0, 10, 2)
arroz = Producto("Arroz", 5000.0, 5)

pan.vender(3)
arroz.vender(2)

pan.vender(20)
arroz.vender(10)