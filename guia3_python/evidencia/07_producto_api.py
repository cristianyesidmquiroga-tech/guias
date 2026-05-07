import os
from flask import Flask, jsonify, request, Response
from flask_cors import CORS
from dotenv import load_dotenv

# 1. Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
CORS(app)

# --- CAPA DE LÓGICA DE NEGOCIO ---
class Producto:
    def __init__(self, nombre: str, precio: float):
        self._id = None
        self._nombre = nombre
        self._precio = precio

    def asignar_id(self, id_: int):
        self._id = id_

    def to_dict(self) -> dict:
        return {
            "id": self._id,
            "nombre": self._nombre,
            "precio": self._precio
        }

class GestorProductos:
    def __init__(self):
        self._productos: list[Producto] = []

    def agregar_producto(self, nombre: str, precio: float) -> dict:
        producto = Producto(nombre, precio)
        producto.asignar_id(len(self._productos) + 1)
        self._productos.append(producto)
        return producto.to_dict()

    def obtener_todos(self) -> list[dict]:
        return [p.to_dict() for p in self._productos]

# Instancia única (Singleton)
gestor_productos = GestorProductos()

# --- CAPA DE TRANSPORTE (Flask) ---
@app.route('/api/productos', methods=['GET'])
def listar_productos() -> tuple[Response, int]:
    datos = gestor_productos.obtener_todos()
    return jsonify({"total": len(datos), "productos": datos}), 200

@app.route('/api/productos', methods=['POST'])
def crear_producto() -> tuple[Response, int]:
    try:
        payload = request.get_json()
        nuevo = gestor_productos.agregar_producto(
            payload["nombre"],
            float(payload["precio"])
        )
        return jsonify({"mensaje": "Producto creado", "data": nuevo}), 201
    except (KeyError, ValueError):
        return jsonify({"error": "Estructura JSON inválida."}), 400

if __name__ == '__main__':
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("FLASK_DEBUG", "False").lower() == "true"
       )
