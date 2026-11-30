from flask import Flask, jsonify, request

app = Flask(__name__)

tickets = []
next_id = 1


@app.get('/')
def index():
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


def get_all_tickets():
    return jsonify(tickets)


def create_ticket():
    global next_id
    new_ticket = request.get_json()
    new_ticket['id'] = next_id
    new_ticket['status'] = 'aberto'
    tickets.append(new_ticket)
    next_id += 1
    return jsonify(new_ticket), 201


@app.errorhandler(405)
def handle_method_not_allowed(_):
    return jsonify({"erro": "Método não suportado"}), 405


@app.route('/chamados', methods=['GET', 'POST'])
def handle_tickets():
    if request.method == 'GET':
        return get_all_tickets()
    elif request.method == 'POST':
        return create_ticket()
    else:
        return handle_method_not_allowed()


@app.get('/chamados/<int:ticket_id>')
def get_ticket_by_id(ticket_id):
    if ticket_id < 1:
        return jsonify({"erro": "ID inválido"}), 404

    for ticket in tickets:
        if ticket['id'] == ticket_id:
            return jsonify(ticket), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == '__main__':
    app.run(debug=True)
