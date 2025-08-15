from flask import Flask
from controllers.cliente_controller import cliente_bp
from controllers.vehiculo_controller import vehiculo_bp
from controllers.servicio_controller import servicio_bp
from controllers.orden_controller import orden_bp

app = Flask(__name__)

app.register_blueprint(cliente_bp)
app.register_blueprint(vehiculo_bp)
app.register_blueprint(servicio_bp)
app.register_blueprint(orden_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5001)

