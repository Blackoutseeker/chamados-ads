import os
from flask import Flask, jsonify, request
from flasgger import Swagger, swag_from
from db import get_db, init_app, init_db
from doc import (
    SWAGGER_CONFIG,
    SWAGGER_TEMPLATE,
    INDEX_DOC,
    GET_ALL_TICKETS_DOC,
    CREATE_TICKET_DOC,
    GET_TICKET_BY_ID_DOC,
    UPDATE_TICKET_DOC,
    DELETE_TICKET_DOC,
)

app = Flask(__name__, instance_relative_config=True)
app.config.from_mapping(DATABASE=os.path.join(app.instance_path, 'chamados.db'))
init_app(app)
swagger = Swagger(app, config=SWAGGER_CONFIG, template=SWAGGER_TEMPLATE)

with app.app_context():
    init_db()


def row_to_dict(row):
    return {
        'id': row['id'],
        'titulo': row['titulo'],
        'descricao': row['descricao'],
        'solicitante': row['solicitante'],
        'prioridade': row['prioridade'],
        'status': row['status']
    }


def validate_ticket_payload(data, require_status=False):
    if not isinstance(data, dict):
        return 'Body da request deve ser um JSON válido.'
    required_fields = ['titulo', 'descricao', 'solicitante', 'prioridade']
    if require_status:
        required_fields.append('status')

    for field in required_fields:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return f'O campo {field} é obrigatório e não pode ser vazio.'
    return None


@app.errorhandler(405)
def handle_method_not_allowed(_):
    return jsonify({"erro": "Método não suportado"}), 405


@app.get("/")
@swag_from(INDEX_DOC)
def index():
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.get("/chamados")
@swag_from(GET_ALL_TICKETS_DOC)
def get_all_tickets():
    db = get_db()
    rows = db.execute('SELECT id, titulo, descricao, solicitante, prioridade, status '
                      'FROM chamados ORDER BY id ASC').fetchall()
    return jsonify([row_to_dict(row) for row in rows]), 200


@app.post("/chamados")
@swag_from(CREATE_TICKET_DOC)
def create_ticket():
    data = request.get_json(silent=True)
    error = validate_ticket_payload(data, require_status=False)
    if error:
        return jsonify({"erro": error}), 400

    db = get_db()
    cursor = db.execute(
        '''
        INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
        VALUES (?, ?, ?, ?, ?)
        ''',
        (
            data["titulo"].strip(),
            data["descricao"].strip(),
            data["solicitante"].strip(),
            data["prioridade"].strip(),
            "aberto",
        ),
    )
    db.commit()

    created_row = db.execute(
        'SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?', (cursor.lastrowid,),
    ).fetchone()
    return jsonify(row_to_dict(created_row)), 201


@app.get("/chamados/<int:ticket_id>")
@swag_from(GET_TICKET_BY_ID_DOC)
def get_ticket_by_id(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404

    db = get_db()
    row = db.execute(
        'SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?', (ticket_id,),
    ).fetchone()

    if row is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(row_to_dict(row)), 200


@app.put("/chamados/<int:ticket_id>")
@swag_from(UPDATE_TICKET_DOC)
def update_ticket(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404
    data = request.get_json(silent=True)
    error = validate_ticket_payload(data, require_status=True)
    if error:
        return jsonify({"erro": error}), 400

    db = get_db()
    cursor = db.execute(
        '''
        UPDATE chamados
        SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
        WHERE id = ?
        ''',
        (
            data["titulo"].strip(),
            data["descricao"].strip(),
            data["solicitante"].strip(),
            data["prioridade"].strip(),
            data["status"].strip(),
            ticket_id,
        ),
    )
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    updated_row = db.execute(
        'SELECT id, titulo, descricao, solicitante, prioridade, status FROM chamados WHERE id = ?', (ticket_id,),
    ).fetchone()
    return jsonify(row_to_dict(updated_row)), 200


@app.delete("/chamados/<int:ticket_id>")
@swag_from(DELETE_TICKET_DOC)
def delete_ticket(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404

    db = get_db()
    cursor = db.execute('DELETE FROM chamados WHERE id = ?', (ticket_id,))
    db.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
