from flask import Blueprint, render_template, request, redirect, url_for
from models import db
from models.atividade import Atividade
from models.idoso import Idoso

atividades = Blueprint("atividades", __name__)


@atividades.route("/atividades")
def listar():
    lista = Atividade.query.order_by(Atividade.data.desc()).all()
    idosos = Idoso.query.order_by(Idoso.nome).all()
    return render_template("atividades.html", atividades=lista, idosos=idosos)


@atividades.route("/atividades/salvar", methods=["POST"])
def salvar():
    novo = Atividade(
        idoso_id=request.form["idoso_id"],
        descricao=request.form["descricao"],
        data=request.form["data"],
        responsavel=request.form["responsavel"],
        observacoes=request.form.get("observacoes"),
    )
    db.session.add(novo)
    db.session.commit()
    return redirect(url_for("atividades.listar"))
