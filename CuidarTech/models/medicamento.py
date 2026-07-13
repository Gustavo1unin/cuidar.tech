from models import db


class Medicamento(db.Model):
    __tablename__ = "medicamentos"

    id = db.Column(db.Integer, primary_key=True)
    idoso_id = db.Column(db.Integer, db.ForeignKey("idosos.id"), nullable=False)
    nome = db.Column(db.String(120), nullable=False)
    dosagem = db.Column(db.String(80), nullable=False)
    horario = db.Column(db.String(30), nullable=False)
    responsavel = db.Column(db.String(120), nullable=False)

    idoso = db.relationship("Idoso", back_populates="medicamentos")

    def __repr__(self):
        return f"{self.nome} -> {self.idoso_id}"
