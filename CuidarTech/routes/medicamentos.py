from flask import Blueprint, render_template, request, redirect, url_for
from models import db
from models.medicamento import Medicamento
from models.idoso import Idoso

medicamentos = Blueprint("medicamentos", __name__)


@medicamentos.route("/medicamentos")
def listar():
    lista = Medicamento.query.order_by(Medicamento.id).all()
    idosos = Idoso.query.order_by(Idoso.nome).all()
    return render_template("medicamentos.html", medicamentos=lista, idosos=idosos)


@medicamentos.route("/medicamentos/salvar", methods=["POST"])
def salvar():
    novo = Medicamento(
        idoso_id=request.form["idoso_id"],
        nome=request.form["nome"],
        dosagem=request.form["dosagem"],
        horario=request.form["horario"],
        responsavel=request.form["responsavel"],
    )
    db.session.add(novo)
    db.session.commit()
    return redirect(url_for("medicamentos.listar"))


@medicamentos.route("/medicamentos/<int:id>/excluir", methods=["POST"])
def excluir(id):
    medicamento = Medicamento.query.get_or_404(id)
    db.session.delete(medicamento)
    db.session.commit()
    return redirect(url_for("medicamentos.listar"))
