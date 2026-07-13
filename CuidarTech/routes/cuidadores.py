from flask import Blueprint, render_template, request, redirect, url_for
from models import db
from models.cuidador import Cuidador

cuidadores = Blueprint("cuidadores", __name__)


@cuidadores.route("/cuidadores")
def listar():
    lista = Cuidador.query.order_by(Cuidador.nome).all()
    return render_template("cuidadores.html", cuidadores=lista)


@cuidadores.route("/cuidadores/novo")
def novo():
    return render_template("cuidador_form.html", cuidador=None)


@cuidadores.route("/cuidadores/salvar", methods=["POST"])
def salvar():
    novo = Cuidador(
        nome=request.form["nome"],
        cpf=request.form["cpf"],
        telefone=request.form["telefone"],
        cargo=request.form["cargo"],
        turno=request.form["turno"],
        email=request.form["email"],
    )
    db.session.add(novo)
    db.session.commit()
    return redirect(url_for("cuidadores.listar"))


@cuidadores.route("/cuidadores/<int:id>/editar")
def editar(id):
    cuidador = Cuidador.query.get_or_404(id)
    return render_template("cuidador_form.html", cuidador=cuidador)


@cuidadores.route("/cuidadores/<int:id>/atualizar", methods=["POST"])
def atualizar(id):
    cuidador = Cuidador.query.get_or_404(id)
    cuidador.nome = request.form["nome"]
    cuidador.cpf = request.form["cpf"]
    cuidador.telefone = request.form["telefone"]
    cuidador.cargo = request.form["cargo"]
    cuidador.turno = request.form["turno"]
    cuidador.email = request.form["email"]
    db.session.commit()
    return redirect(url_for("cuidadores.listar"))


@cuidadores.route("/cuidadores/<int:id>/excluir", methods=["POST"])
def excluir(id):
    cuidador = Cuidador.query.get_or_404(id)
    db.session.delete(cuidador)
    db.session.commit()
    return redirect(url_for("cuidadores.listar"))
