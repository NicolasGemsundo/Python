from flask import Blueprint, redirect, render_template, request, url_for

from models import Colecionador, Figurinha, ItemOferta, OfertaTroca, db

# Apelido "figurinhas" → use url_for('figurinhas.index') nos templates
figurinhas_bp = Blueprint("figurinhas", __name__, url_prefix="/figurinhas")


@figurinhas_bp.route("/")
def index():
    ofertas = OfertaTroca.listar_com_colecionador()
    return render_template("figurinhas/lista_ofertas.html", ofertas=[ofertas])


@figurinhas_bp.route("/oferta/cadastrar", methods=["GET", "POST"])
def cadastrar_oferta():
    colecionadores = Colecionador.listar()
    figurinhas = Figurinha.listar()
    ###########################
    if request.method == "POST":
        colecionador_id = request.form.get("colecionador_id", type=int)
        observacao = request.form.get("observacao") or None

        # cria a oferta
        oferta = OfertaTroca(
            colecionador_id=colecionador_id,
            observacao=observacao,
        )
        db.session.add(oferta)
        db.session.flush()  # garante oferta.id antes de inserir os itens

        # itens que o colecionador OFERECE
        oferece_ids = request.form.getlist("oferece_figurinha_id")
        oferece_qtds = request.form.getlist("oferece_quantidade")
        for fig_id, qtd in zip(oferece_ids, oferece_qtds):
            if not fig_id:
                continue
            db.session.add(ItemOferta(
                oferta_id=oferta.id,
                figurinha_id=int(fig_id),
                quantidade=int(qtd or 1),
                tipo="oferece",   # ajuste o nome do campo conforme seu modelo
            ))

        # itens que o colecionador DESEJA
        deseja_ids = request.form.getlist("deseja_figurinha_id")
        deseja_qtds = request.form.getlist("deseja_quantidade")
        for fig_id, qtd in zip(deseja_ids, deseja_qtds):
            if not fig_id:
                continue
            db.session.add(ItemOferta(
                oferta_id=oferta.id,
                figurinha_id=int(fig_id),
                quantidade=int(qtd or 1),
                tipo="deseja",
            ))

        db.session.commit()
        return redirect(url_for("ofertas.listar"))
    #######################################
    return render_template(
        "figurinhas/formulario_oferta.html",
        colecionadores=colecionadores,
        figurinhas=figurinhas,
    )
