from flask_sqlalchemy import SQLAlchemy

# Instanciamos la herramienta vacía. Se acoplará a 'app' más adelante.
db = SQLAlchemy()

# [HERENCIA]: La clase 'Usuario' hereda todo el poder de 'db.Model'
class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)

    # [ENCAPSULAMIENTO]: Nunca guardamos el password real, solo su representación
    password_hash = db.Column(db.String(255), nullable=False)

    rol = db.Column(db.String(20), default='Operario')

    # [POLIMORFISMO]: Método propio para transformar el objeto a JSON
    def serializar(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "rol": self.rol
        }


# [HERENCIA]: La clase 'Producto' también hereda de 'db.Model'
class Producto(db.Model):
    __tablename__ = 'productos'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)

    # [POLIMORFISMO]: Método propio para transformar el objeto a JSON
    def serializar(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio
        }

