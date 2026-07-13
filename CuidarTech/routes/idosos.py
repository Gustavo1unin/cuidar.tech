from flask import Blueprint, render_template, request, redirect, url_for

from models import db
from models.idoso import Idoso

idosos = Blueprint("idosos", __name__)


@idosos.route("/idosos")
def listar():
    busca = request.args.get("busca", "")
    query = Idoso.query
    if busca:
        query = query.filter(Idoso.nome.ilike(f"%{busca}%"))
    lista = query.order_by(Idoso.nome).all()
    return render_template("idosos.html", idosos=lista, busca=busca)


@idosos.route("/idosos/novo")
def novo():
    return render_template("idoso_form.html", idoso=None)


@idosos.route("/idosos/salvar", methods=["POST"])
def salvar():
    novo = Idoso(
        nome=request.form["nome"],
        data_nascimento=request.form["data_nascimento"],
        idade=int(request.form["idade"]),
        sexo=request.form["sexo"],
        cpf=request.form["cpf"],
        tipo_sanguineo=request.form["tipo_sanguineo"],
        alergias=request.form.get("alergias"),
        doencas=request.form.get("doencas"),
        observacoes=request.form.get("observacoes"),
        contato_familiar=request.form["contato_familiar"],
    )
    db.session.add(novo)
    db.session.commit()
    return redirect(url_for("idosos.listar"))


@idosos.route("/idosos/<int:id>/editar")
def editar(id):
    idoso = Idoso.query.get_or_404(id)
    return render_template("idoso_form.html", idoso=idoso)


@idosos.route("/idosos/<int:id>/atualizar", methods=["POST"])
def atualizar(id):
    idoso = Idoso.query.get_or_404(id)
    idoso.nome = request.form["nome"]
    idoso.data_nascimento = request.form["data_nascimento"]
    idoso.idade = int(request.form["idade"])
    idoso.sexo = request.form["sexo"]
    idoso.cpf = request.form["cpf"]
    idoso.tipo_sanguineo = request.form["tipo_sanguineo"]
    idoso.alergias = request.form.get("alergias")
    idoso.doencas = request.form.get("doencas")
    idoso.observacoes = request.form.get("observacoes")
    idoso.contato_familiar = request.form["contato_familiar"]
    db.session.commit()
    return redirect(url_for("idosos.listar"))


@idosos.route("/idosos/<int:id>/excluir", methods=["POST"])
def excluir(id):
    idoso = Idoso.query.get_or_404(id)
    db.session.delete(idoso)
    db.session.commit()
    return redirect(url_for("idosos.listar"))
