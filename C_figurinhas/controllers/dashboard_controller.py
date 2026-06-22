from flask import Blueprint, render_template

from models import Cliente, Pedido

# Blueprint da home — sem url_prefix, então "/" é a raiz do site
dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
def index():
    return render_template(
        "index.html",
        total_figurinhas=Cliente.query.count(),
        total_colecionadores=Pedido.query.count(),
        total_ofertas=Pedido.listar_com_cliente()[:5],
    )