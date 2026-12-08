import pytest
from app import app, tickets
import app as app_modules


@pytest.fixture
def client():
    app.config["TESTING"] = True
    tickets.clear()
    app_modules.next_id = 1
    with app.test_client() as client:
        yield client


def test_status_and_json(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.content_type == "application/json"
    assert response.get_json() == {"mensagem": "API de chamados em funcionamento"}


def test_empty_tickets(client):
    response = client.get("/chamados")
    assert response.status_code == 200
    assert response.content_type == "application/json"
    assert response.get_json() == []


def test_ticket_creation(client):
    payload = {
        "titulo": "Impressora sem conexão",
        "descricao": "A impressora do laboratório não aparece na rede.",
        "solicitante": "Ana",
        "prioridade": "media"
    }
    response = client.post("/chamados", json=payload)
    assert response.status_code == 201
    assert response.content_type == "application/json"
    data = response.get_json()
    assert data["id"] == 1
    assert data["status"] == "aberto"
    assert data["titulo"] == "Impressora sem conexão"
    assert len(tickets) == 1


def test_get_tickets(client):
    client.post("/chamados", json={"titulo": "Chamado 1"})
    client.post("/chamados", json={"titulo": "Chamado 2"})
    response = client.get("/chamados")
    assert response.status_code == 200
    assert response.content_type == "application/json"
    data = response.get_json()
    assert len(data) == 2
    assert data[0]["id"] == 1
    assert data[1]["id"] == 2


def test_unsupported_method_on_tickets(client):
    response = client.put("/chamados")
    assert response.status_code == 405
    assert response.content_type == "application/json"


def test_get_ticket_by_id_success(client):
    client.post("/chamados", json={"titulo": "Notebook sem imagem"})
    response = client.get("/chamados/1")
    assert response.status_code == 200
    assert response.content_type == "application/json"
    data = response.get_json()
    assert data["id"] == 1
    assert data["titulo"] == "Notebook sem imagem"


def test_get_ticket_by_id_not_found(client):
    response = client.get("/chamados/9999")
    assert response.status_code == 404
    assert response.content_type == "application/json"


def test_get_ticket_by_id_below_1(client):
    response = client.get("/chamados/0")
    assert response.status_code == 404
    assert response.content_type == "application/json"
    assert response.get_json() == {"erro": "ID inválido"}


def test_update_ticket_success(client):
    client.post(
        "/chamados",
        json={
            "titulo": "Impressora sem conexão",
            "descricao": "Não aparece na rede.",
            "solicitante": "Ana",
            "prioridade": "media",
        },
    )
    updated_payload = {
        "titulo": "Impressora sem conexão - Atualizado",
        "descricao": "Cabo trocado.",
        "solicitante": "Ana",
        "status": "em_andamento",
        "prioridade": "alta",
    }
    response = client.put("/chamados/1", json=updated_payload)
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert data["titulo"] == "Impressora sem conexão - Atualizado"
    assert data["status"] == "em_andamento"
    assert data["prioridade"] == "alta"
    assert len(tickets) == 1


def test_update_ticket_not_found(client):
    response = client.put(
        "/chamados/999",
        json={
            "titulo": "Teste",
            "descricao": "Teste",
            "solicitante": "Carlos",
            "status": "aberto",
            "prioridade": "baixa",
        },
    )
    assert response.status_code == 404
    assert response.get_json() == {"mensagem": "Chamado não encontrado"}


def test_delete_ticket_success(client):
    client.post("/chamados", json={"titulo": "Chamado para excluir"})
    response = client.delete("/chamados/1")
    assert response.status_code == 204
    assert response.data == b""
    assert len(tickets) == 0


def test_delete_ticket_not_found(client):
    response = client.delete("/chamados/999")
    assert response.status_code == 404
    assert response.get_json() == {"mensagem": "Chamado não encontrado"}


def test_swagger_endpoints(client):
    spec_response = client.get("/apispec_1.json")
    assert spec_response.status_code == 200
    spec_data = spec_response.get_json()
    assert spec_data["swagger"] == "2.0"
    assert "/chamados" in spec_data["paths"]
    assert "/chamados/{ticket_id}" in spec_data["paths"]

    ui_response = client.get("/apidocs/")
    assert ui_response.status_code == 200
