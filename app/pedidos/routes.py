from flask import Blueprint, render_template

bp_pedidos = Blueprint(
    'pedidos',
    __name__
)

@bp_pedidos.route("/")
def index():

    return render_template(
        "pedidos/index.html"
    )