from models import db


class Idoso(db.Model):
    __tablename__ = "idosos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    data_nascimento = db.Column(db.String(20), nullable=False)
    idade = db.Column(db.Integer, nullable=False)
    sexo = db.Column(db.String(20), nullable=False)
    cpf = db.Column(db.String(14), unique=True, nullable=False)
    tipo_sanguineo = db.Column(db.String(10), nullable=False)
    alergias = db.Column(db.String(200), nullable=True)
    doencas = db.Column(db.String(200), nullable=True)
    observacoes = db.Column(db.Text)
    contato_familiar = db.Column(db.String(200), nullable=False)

    medicamentos = db.relationship("Medicamento", back_populates="idoso", cascade="all, delete-orphan")
    atividades = db.relationship("Atividade", back_populates="idoso", cascade="all, delete-orphan")
    visitas = db.relationship("Visita", back_populates="idoso", cascade="all, delete-orphan")

    def __repr__(self):
        return self.nome
