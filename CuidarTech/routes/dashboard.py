from flask import Blueprint, render_template

from models.idoso import Idoso
from models.cuidador import Cuidador
from models.medicamento import Medicamento
from models.atividade import Atividade
from models.visita import Visita

dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/")
def home():
    total_idosos = Idoso.query.count()
    total_cuidadores = Cuidador.query.count()
    total_medicamentos = Medicamento.query.count()
    total_atividades = Atividade.query.count()
    total_visitas = Visita.query.count()

    return render_template(
        "dashboard.html",
        total_idosos=total_idosos,
        total_cuidadores=total_cuidadores,
        total_medicamentos=total_medicamentos,
        total_atividades=total_atividades,
        total_visitas=total_visitas,
    )
