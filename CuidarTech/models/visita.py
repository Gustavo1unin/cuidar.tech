from models import db


class Visita(db.Model):
    __tablename__ = "visitas"

    id = db.Column(db.Integer, primary_key=True)
    nome_visitante = db.Column(db.String(120), nullable=False)
    idoso_id = db.Column(db.Integer, db.ForeignKey("idosos.id"), nullable=False)
    parentesco = db.Column(db.String(60), nullable=False)
    data = db.Column(db.String(20), nullable=False)
    horario_entrada = db.Column(db.String(20), nullable=False)
    horario_saida = db.Column(db.String(20), nullable=True)

    idoso = db.relationship("Idoso", back_populates="visitas")

    def __repr__(self):
        return f"Visita de {self.nome_visitante} para {self.idoso_id}"
