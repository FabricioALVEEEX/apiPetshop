
from src import db

class AgendamentoModel(db.Model):
    __tablename__ = "agendamento"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    data_hora = db.Column(db.DateTime, nullable=False)
    pet_id = db.Column(db.Integer, db.ForeignKey('pet.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='agendado')
    usuario = db.relationship('UsuarioModel', backref=db.backref('agendamentos', lazy=True))
    pet = db.relationship('PetModel', backref=db.backref('agendamentos', lazy=True))