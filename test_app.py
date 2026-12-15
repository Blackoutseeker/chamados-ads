import pytest
from app import app
from db import init_db


@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test_chamados.db"
    app.config.update(
        {
            "TESTING": True,
            "DATABASE": str(db_file),
        }
    )

    with app.app_context():
        init_db()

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
        "prioridade": "media",
    }
    response = client.post("/chamados", json=payload)
    assert response.status_code == 201
    assert response.content_type == "application/json"
    data = response.get_json()
    assert isinstance(data["id"], int)
    assert data["status"] == "aberto"
    assert data["titulo"] == "Impressora sem conexão"


def test_ticket_creation_validation_error(client):
    response = client.post("/chamados", json={"titulo": "Incompleto"})
    assert response.status_code == 400
    assert "erro" in response.get_json()


def test_get_tickets(client):
    r1 = client.post(
        "/chamados",
        json={
            "titulo": "Chamado 1",
            "descricao": "Desc 1",
            "solicitante": "Ana",
            "prioridade": "baixa",
        },
    ).get_json()
    r2 = client.post(
        "/chamados",
        json={
            "titulo": "Chamado 2",
            "descricao": "Desc 2",
            "solicitante": "Carlos",
            "prioridade": "alta",
        },
    ).get_json()

    response = client.get("/chamados")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2
    assert data[0]["id"] == r1["id"]
    assert data[1]["id"] == r2["id"]


def test_unsupported_method_on_tickets(client):
    response = client.put("/chamados")
    assert response.status_code == 405
    assert response.content_type == "application/json"


def test_get_ticket_by_id_success(client):
    created = client.post(
        "/chamados",
        json={
            "titulo": "Notebook sem imagem",
            "descricao": "Tela preta ao ligar",
            "solicitante": "Livia",
            "prioridade": "alta",
        },
    ).get_json()

    response = client.get(f"/chamados/{created['id']}")
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == created["id"]
    assert data["titulo"] == "Notebook sem imagem"


def test_get_ticket_by_id_not_found(client):
    response = client.get("/chamados/9999")
    assert response.status_code == 404
    assert response.get_json() == {"mensagem": "Chamado não encontrado"}


def test_get_ticket_by_id_below_1(client):
    response = client.get("/chamados/0")
    assert response.status_code == 404
    assert response.get_json() == {"erro": "ID inválido"}


def test_update_ticket_success(client):
    created = client.post(
        "/chamados",
        json={
            "titulo": "Impressora sem conexão",
            "descricao": "Não aparece na rede.",
            "solicitante": "Ana",
            "prioridade": "media",
        },
    ).get_json()

    updated_payload = {
        "titulo": "Impressora sem conexão - Atualizado",
        "descricao": "Cabo trocado.",
        "solicitante": "Ana",
        "prioridade": "alta",
        "status": "em_andamento",
    }
    response = client.put(f"/chamados/{created['id']}", json=updated_payload)
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == created["id"]
    assert data["titulo"] == "Impressora sem conexão - Atualizado"
    assert data["status"] == "em_andamento"
    assert data["prioridade"] == "alta"


def test_update_ticket_not_found(client):
    response = client.put(
        "/chamados/9999",
        json={
            "titulo": "Teste",
            "descricao": "Teste",
            "solicitante": "Carlos",
            "prioridade": "baixa",
            "status": "aberto",
        },
    )
    assert response.status_code == 404
    assert response.get_json() == {"mensagem": "Chamado não encontrado"}


def test_delete_ticket_success(client):
    created = client.post(
        "/chamados",
        json={
            "titulo": "Chamado para excluir",
            "descricao": "Será removido",
            "solicitante": "Felipe",
            "prioridade": "baixa",
        },
    ).get_json()

    response = client.delete(f"/chamados/{created['id']}")
    assert response.status_code == 204
    assert response.data == b""

    check = client.get(f"/chamados/{created['id']}")
    assert check.status_code == 404


def test_delete_ticket_not_found(client):
    response = client.delete("/chamados/9999")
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
