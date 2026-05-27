from flask import Flask

from app.extensions import db, migrate

from app.models.cliente import Cliente
from app.models.producto import Producto
from app.models.pedido import Pedido

from app.clientes.routes import bp_clientes
from app.productos.routes import bp_productos
from app.pedidos.routes import bp_pedidos

def create_app():

    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techbol.db'

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    migrate.init_app(app, db)

    # Blueprints
    app.register_blueprint(
        bp_clientes,
        url_prefix="/clientes"
    )

    app.register_blueprint(
        bp_productos,
        url_prefix="/productos"
    )

    app.register_blueprint(
        bp_pedidos,
        url_prefix="/pedidos"
    )

    @app.route("/")
    def home():
        return "<h1>TechBol Sitema  de Inventario</h1>"


    return app