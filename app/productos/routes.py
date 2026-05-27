from flask import Blueprint, render_template

bp_productos = Blueprint(
    'productos',
    __name__
)

@bp_productos.route("/")
def index():

    return render_template(
        "productos/index.html"
    )