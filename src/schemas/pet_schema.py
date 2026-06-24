from src import ma
from src.models import pet_model
from marshmallow import fields

class PetSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = pet_model.PetModel
        fields = ('id', 'nome', 'especie', 'raca', 'idade', 'peso', 'usuario_id')

    nome =  fields.String(required=True)
    especie = fields.String(required=True)
    raca = fields.String(required=True)
    idade = fields.Integer(required=True)
    peso = fields.Float(required=True) 
    usuario_id = fields.Integer(required=True) 