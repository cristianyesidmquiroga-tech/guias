from flask import Flask

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home() -> str:
    return "<h1>Sistema de Control Agroindustrial Activo</h1>"

@app.route('/api/temperatura/<grados_c>', methods=['GET'])
def temperatura(grados_c) -> str:
    c = float(grados_c)
    f = (c * 9/5) + 32
    return f"{c} °C equivalen a {f} °F"

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)

