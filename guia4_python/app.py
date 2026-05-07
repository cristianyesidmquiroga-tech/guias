import os
from flask import Flask
from dotenv import load_dotenv
from models import db
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from routes import api_bp   # Importamos el Blueprint

# 1. Cargamos el archivo .env
load_dotenv()

# 2. Instanciación del Orquestador Central
app = Flask(__name__)

# 3. Configuración
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI', 'sqlite:///default_db.sqlite')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'clave-insegura')

# 4. Acoplamiento de ORM y seguridad
db.init_app(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)

# 5. Registro del Blueprint (ANTES del if)
app.register_blueprint(api_bp, url_prefix='/api')

# 6. Arranque del servidor
if __name__ == '__main__':
    puerto = int(os.getenv('PORT', 5000))
    modo_debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host="0.0.0.0", port=puerto, debug=modo_debug)
