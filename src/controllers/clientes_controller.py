from flask import request, jsonify
from flask_controller import FlaskController
from src.models.clientes import Clientes
from src.app import app
from src.schemas.clientes_schema import clientes_schema, cliente_schema

class ClientesController(FlaskController):

    @app.route('/api/v1/clientes', methods=['GET'])
    def lista_clientes():
        try:
            clientes = Clientes.traer_clientes()
            return clientes_schema.dump(clientes)
        except:
            return jsonify({'error': 'Error de conexión a la base de datos.'}), 400    

    @app.route('/api/v1/clientes/<documento_identidad>', methods=['GET'])
    def consultar_cliente_documento_identidad(documento_identidad):
        try:
            cliente = Clientes.obtener_cliente_por_documento_identidad(documento_identidad)
            if cliente:
                return cliente_schema.dump(cliente)
            else:
                return jsonify({'error': 'Cliente no encontrado.'}), 404
        except:
            return jsonify({'error': 'Error de conexión a la base de datos.'}), 400

    @app.route('/api/v1/clientes', methods=['POST'])
    def crear_cliente():
        cliente_almacenar = Clientes(
            documento_identidad=request.json["documento_identidad"],
            nombre_completo=request.json["nombre_completo"],
            direccion=request.json["direccion"],
            telefono=request.json["telefono"],
            email=request.json.get("email", None)
        )

        # Verificar si el documento ya existe
        cliente_existente = Clientes.obtener_cliente_por_documento_identidad(cliente_almacenar.documento_identidad)
        if cliente_existente:
            return jsonify({'error': 'El documento de identidad ya existe.'}), 400

        try:
            Clientes.crear_cliente(cliente_almacenar)
            return jsonify({'success': 'Cliente creado correctamente.'}), 201
        except:
            return jsonify({'error': 'Error al almacenar el cliente.'}), 400
