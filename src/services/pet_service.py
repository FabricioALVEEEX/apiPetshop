from src import db
from src.models.pet_model import PetModel


def cadastrar_pet(pet):
    pet_db = PetModel(
        nome=pet['nome'],
        especie=pet['especie'],
        raca=pet['raca'],
        idade=pet['idade'],
        peso=pet['peso'],
        usuario_id=pet['usuario_id']
    )
    db.session.add(pet_db)
    db.session.commit()
    return pet_db


def listar_pet():
    return PetModel.query.all()


def listar_pet_id(id):
    return PetModel.query.get(id)


def editar_pet(id, dados):
    pet = PetModel.query.get(id)
    if pet:
        pet.nome = dados['nome']
        pet.especie = dados['especie']
        pet.raca = dados['raca']
        pet.idade = dados['idade']
        pet.peso = dados['peso']
        pet.usuario_id = dados['usuario_id']
        db.session.commit()
        return pet
    return None


def deletar_pet(id):
    pet = PetModel.query.get(id)
    if pet:
        db.session.delete(pet)
        db.session.commit()
        return True
    return False
