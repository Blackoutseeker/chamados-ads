from flask import Flask, jsonify, request
from flasgger import Swagger, swag_from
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

app = Flask(__name__)
swagger = Swagger(app, config=SWAGGER_CONFIG, template=SWAGGER_TEMPLATE)

tickets = []
next_id = 1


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
    return jsonify(tickets), 200


@app.post("/chamados")
@swag_from(CREATE_TICKET_DOC)
def create_ticket():
    global next_id
    new_ticket = request.get_json()
    new_ticket['id'] = next_id
    new_ticket['status'] = 'aberto'
    tickets.append(new_ticket)
    next_id += 1
    return jsonify(new_ticket), 201


@app.get("/chamados/<int:ticket_id>")
@swag_from(GET_TICKET_BY_ID_DOC)
def get_ticket_by_id(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return jsonify(ticket), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:ticket_id>")
@swag_from(UPDATE_TICKET_DOC)
def update_ticket(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404
    data = request.get_json()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["titulo"] = data.get("titulo")
            ticket["descricao"] = data.get("descricao")
            ticket["solicitante"] = data.get("solicitante")
            ticket["status"] = data.get("status")
            ticket["prioridade"] = data.get("prioridade")
            return jsonify(ticket), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:ticket_id>")
@swag_from(DELETE_TICKET_DOC)
def delete_ticket(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404

    for index_item, ticket in enumerate(tickets):
        if ticket["id"] == ticket_id:
            tickets.pop(index_item)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
