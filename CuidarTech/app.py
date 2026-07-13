from flask import Flask

from config import Config

from models import db
from models.idoso import Idoso
from models.cuidador import Cuidador
from models.medicamento import Medicamento
from models.atividade import Atividade
from models.visita import Visita

from routes.dashboard import dashboard
from routes.idosos import idosos
from routes.cuidadores import cuidadores
from routes.medicamentos import medicamentos
from routes.atividades import atividades
from routes.visitas import visitas

app = Flask(__name__)
app.config.from_object(Config)

# Inicializa banco
db.init_app(app)

# Registra as rotas
app.register_blueprint(dashboard)
app.register_blueprint(idosos)
app.register_blueprint(cuidadores)
app.register_blueprint(medicamentos)
app.register_blueprint(atividades)
app.register_blueprint(visitas)


def insert_sample_data():
    if Idoso.query.first() or Cuidador.query.first():
        return

    idoso1 = Idoso(
        nome="Maria Souza",
        data_nascimento="1948-03-12",
        idade=78,
        sexo="Feminino",
        cpf="123.456.789-00",
        tipo_sanguineo="O+",
        alergias="Dipirona",
        doencas="Hipertensão",
        observacoes="Participa das atividades de grupo.",
        contato_familiar="Paulo Souza - (11) 99876-5432",
    )

    idoso2 = Idoso(
        nome="João Pereira",
        data_nascimento="1955-10-25",
        idade=67,
        sexo="Masculino",
        cpf="987.654.321-00",
        tipo_sanguineo="A-",
        alergias="Nenhuma",
        doencas="Diabetes tipo 2",
        observacoes="Necessita de acompanhamento na medicação.",
        contato_familiar="Ana Pereira - (11) 99234-1100",
    )

    cuidador1 = Cuidador(
        nome="Laura Martins",
        cpf="111.222.333-44",
        telefone="(11) 97777-8888",
        cargo="Coordenadora",
        turno="Matutino",
        email="laura.martins@example.com",
    )

    cuidador2 = Cuidador(
        nome="Renato Lima",
        cpf="555.666.777-88",
        telefone="(11) 96666-5555",
        cargo="Cuidador",
        turno="Vespertino",
        email="renato.lima@example.com",
    )

    db.session.add_all([idoso1, idoso2, cuidador1, cuidador2])
    db.session.commit()

    medicamento1 = Medicamento(
        idoso_id=idoso1.id,
        nome="Losartana",
        dosagem="50 mg",
        horario="08:00",
        responsavel="Laura Martins",
    )

    medicamento2 = Medicamento(
        idoso_id=idoso2.id,
        nome="Metformina",
        dosagem="500 mg",
        horario="19:00",
        responsavel="Renato Lima",
    )

    atividade1 = Atividade(
        idoso_id=idoso1.id,
        descricao="Ginástica laboral",
        data="2026-07-10",
        responsavel="Laura Martins",
        observacoes="Exercícios leves no salão comum.",
    )

    atividade2 = Atividade(
        idoso_id=idoso2.id,
        descricao="Oficina de memória",
        data="2026-07-11",
        responsavel="Renato Lima",
        observacoes="Atividade em grupo no auditório.",
    )

    visita1 = Visita(
        nome_visitante="Paulo Souza",
        idoso_id=idoso1.id,
        parentesco="Filho",
        data="2026-07-12",
        horario_entrada="14:00",
        horario_saida="15:30",
    )

    visita2 = Visita(
        nome_visitante="Ana Pereira",
        idoso_id=idoso2.id,
        parentesco="Esposa",
        data="2026-07-12",
        horario_entrada="10:00",
        horario_saida="11:15",
    )

    db.session.add_all([medicamento1, medicamento2, atividade1, atividade2, visita1, visita2])
    db.session.commit()


with app.app_context():
    db.create_all()
    insert_sample_data()


if __name__ == "__main__":
    app.run(debug=True)
