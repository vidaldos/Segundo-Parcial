from flask import Blueprint, render_template

bp_clientes = Blueprint(
    'clientes',
    __name__
)

@bp_clientes.route("/")
def index():

    return render_template(
        "clientes/index.html"
    )