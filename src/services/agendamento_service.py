from src import db
from src.models.agendamento_model import AgendamentoModel
from src.models.pet_model import PetModel
from src.models.usuario_model import UsuarioModel
from datetime import datetime
from sqlalchemy.exc import IntegrityError

def cadastrar_agendamento(agendamento):
    data = agendamento['data_hora']
    if isinstance(data, str):
        data = datetime.fromisoformat(data)

    if not UsuarioModel.query.get(agendamento['usuario_id']):
        raise ValueError('Usuário não encontrado.')

    if not PetModel.query.get(agendamento['pet_id']):
        raise ValueError('Pet não encontrado.')

    agendamento_db = AgendamentoModel(
        data_hora=data,
        pet_id=agendamento['pet_id'],
        usuario_id=agendamento['usuario_id'],
        status=agendamento.get('status', 'agendado')
    )
    db.session.add(agendamento_db)
    try:
        db.session.commit()
    except IntegrityError as err:
        db.session.rollback()
        raise ValueError('Erro de integridade ao criar agendamento: ' + str(err.orig))
    return agendamento_db

def listar_agendamento():
    return AgendamentoModel.query.all() 

def listar_agendamento_id(id):
    return AgendamentoModel.query.get(id)

def deletar_agendamento(id):
    agendamento = AgendamentoModel.query.get(id)
    if agendamento:
        db.session.delete(agendamento)
        db.session.commit()
        return True
    return False

def editar_agendamento(id, novo_agendamento):
    agendamento = AgendamentoModel.query.get(id)
    if agendamento:
        data = novo_agendamento['data_hora']
        if isinstance(data, str):
            data = datetime.fromisoformat(data)
            
        agendamento.data_hora = data
        agendamento.pet_id = novo_agendamento['pet_id']
        agendamento.usuario_id = novo_agendamento['usuario_id']
        agendamento.status = novo_agendamento['status']

        db.session.commit()
        return agendamento
    return None 

def listar_agendamento_usuario(usuario_id):
    return AgendamentoModel.query.filter_by(usuario_id=usuario_id).all()