from flask_restful import Resource
from marshmallow import ValidationError
from flask import request, jsonify, make_response
from flask_jwt_extended import jwt_required
from src.schemas import pet_schema
from src.services import pet_service
from src import api

class PetList(Resource):

    @jwt_required()
    def get(self):
        """
        Lista todos os pets
        ---
        tags:
          - Pet
        security:
          - Bearer: []
        responses:
          200:
            description: Lista de pets retornada com sucesso
        """
        pets = pet_service.listar_pet()
        schema = pet_schema.PetSchema(many=True)
        return make_response(jsonify(schema.dump(pets)), 200)

    @jwt_required()
    def post(self):
        """
        Cria um novo pet
        ---
        tags:
          - Pet
        security:
          - Bearer: []
        parameters:
          - in: body
            name: body
            required: true
            schema:
              type: object
              properties:
                nome: {type: string, example: "Totó"}
                especie: {type: string, example: "Cachorro"}
                raca: {type: string, example: "Labrador"}
                idade: {type: integer, example: 3}
                peso: {type: number, example: 20.5}
                usuario_id: {type: integer, example: 1}
        responses:
          201:
            description: pet criado com sucesso
          400:
            description: Erro de validação
        """
        schema = pet_schema.PetSchema()
        try:
            dados = schema.load(request.json)
            resultado = pet_service.cadastrar_pet(dados)
            return make_response(jsonify(schema.dump(resultado)), 201)
        except ValidationError as err:
            return make_response(jsonify(err.messages), 400)

class PetResource(Resource):

    @jwt_required()
    def get(self, id_pet):
        """
        Busca um pet por ID
        ---
        tags:
          - Pet
        security:
          - Bearer: []
        parameters:
          - name: id_pet
            in: path
            type: integer
            required: true
        responses:
          200:
            description: pet encontrado com sucesso
          404:
            description: pet não encontrado
        """
        pet = pet_service.listar_pet_id(id_pet)
        if not pet:
            return make_response(jsonify({'message': 'Não encontrado'}), 404)

        schema = pet_schema.PetSchema()
        return make_response(jsonify(schema.dump(pet)), 200)

    @jwt_required()
    def put(self, id_pet):
        """
        Atualiza um pet existente
        ---
        tags:
          - Pet
        security:
          - Bearer: []
        parameters:
          - name: id_pet
            in: path
            type: integer
            required: true
          - in: body
            name: body
            required: true
            schema:
              type: object
              properties:
                nome: {type: string, example: "Totó"}
                especie: {type: string, example: "Cachorro"}
                raca: {type: string, example: "Labrador"}
                idade: {type: integer, example: 3}
                peso: {type: number, example: 20.5}
                usuario_id: {type: integer, example: 1}
        responses:
          200:
            description: pet atualizado com sucesso
          400:
            description: Erro de validação
          404:
            description: pet não encontrado
        """
        schema = pet_schema.PetSchema()
        try:
            dados = schema.load(request.json)
            pet = pet_service.editar_pet(id_pet, dados)
            if not pet:
                return make_response(jsonify({'message': 'pet não encontrado'}), 404)
            return make_response(jsonify(schema.dump(pet)), 200)
        except ValidationError as err:
            return make_response(jsonify(err.messages), 400)

    @jwt_required()
    def delete(self, id_pet):
        """
        Deleta um pet existente
        ---
        tags:
          - Pet
        security:
          - Bearer: []
        parameters:
          - name: id_pet
            in: path
            type: integer
            required: true
        responses:
          200:
            description: pet deletado com sucesso
          404:
            description: pet não encontrado
        """
        if pet_service.deletar_pet(id_pet):
            return make_response(jsonify({'message': 'pet deletado com sucesso'}), 200)
        return make_response(jsonify({'message': 'pet não encontrado'}), 404)

api.add_resource(PetList, '/pets')
api.add_resource(PetResource, '/pets/<int:id_pet>')