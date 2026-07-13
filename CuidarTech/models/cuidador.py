from models import db


class Cuidador(db.Model):
    __tablename__ = "cuidadores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    cpf = db.Column(db.String(14), unique=True, nullable=False)
    telefone = db.Column(db.String(30), nullable=False)
    cargo = db.Column(db.String(60), nullable=False)
    turno = db.Column(db.String(40), nullable=False)
    email = db.Column(db.String(120), nullable=False)

    def __repr__(self):
        return f"{self.nome} ({self.cargo})"
