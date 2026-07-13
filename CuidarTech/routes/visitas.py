from flask import Blueprint, render_template, request, redirect, url_for
from models import db
from models.visita import Visita
from models.idoso import Idoso

visitas = Blueprint("visitas", __name__)


@visitas.route("/visitas")
def listar():
    lista = Visita.query.order_by(Visita.data.desc()).all()
    idosos = Idoso.query.order_by(Idoso.nome).all()
    return render_template("visitas.html", visitas=lista, idosos=idosos)


@visitas.route("/visitas/salvar", methods=["POST"])
def salvar():
    nova = Visita(
        nome_visitante=request.form["nome_visitante"],
        idoso_id=request.form["idoso_id"],
        parentesco=request.form["parentesco"],
        data=request.form["data"],
        horario_entrada=request.form["horario_entrada"],
        horario_saida=request.form.get("horario_saida"),
    )
    db.session.add(nova)
    db.session.commit()
    return redirect(url_for("visitas.listar"))
