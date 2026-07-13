from models import db


class Atividade(db.Model):
    __tablename__ = "atividades"

    id = db.Column(db.Integer, primary_key=True)
    idoso_id = db.Column(db.Integer, db.ForeignKey("idosos.id"), nullable=False)
    descricao = db.Column(db.String(200), nullable=False)
    data = db.Column(db.String(20), nullable=False)
    responsavel = db.Column(db.String(120), nullable=False)
    observacoes = db.Column(db.Text)

    idoso = db.relationship("Idoso", back_populates="atividades")

    def __repr__(self):
        return f"{self.descricao} - {self.idoso_id}"
