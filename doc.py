SWAGGER_CONFIG = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

SWAGGER_TEMPLATE = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST em memória para gerenciamento de chamados de suporte técnico.",
        "version": "1.0.0",
    },
    "tags": [
        {
            "name": "Status",
            "description": "Verificação de funcionamento da API",
        },
        {
            "name": "Chamados",
            "description": "Operações de cadastro, consulta, atualização e exclusão de chamados",
        },
    ],
}

TICKET_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer", "example": 1},
        "titulo": {"type": "string", "example": "Impressora sem conexão"},
        "descricao": {
            "type": "string",
            "example": "A impressora do laboratório não aparece na rede.",
        },
        "solicitante": {"type": "string", "example": "Ana"},
        "prioridade": {"type": "string", "example": "media"},
        "status": {"type": "string", "example": "aberto"},
    },
}

NOT_FOUND_SCHEMA = {
    "type": "object",
    "properties": {
        "mensagem": {"type": "string", "example": "Chamado não encontrado"},
    },
}

INDEX_DOC = {
    "summary": "Verifica o status da API",
    "description": "Retorna uma mensagem padrão indicando que a API de chamados está em funcionamento.",
    "tags": ["Status"],
    "produces": ["application/json"],
    "responses": {
        200: {
            "description": "API em funcionamento",
            "schema": {
                "type": "object",
                "properties": {
                    "mensagem": {
                        "type": "string",
                        "example": "API de chamados em funcionamento",
                    }
                },
            },
        }
    },
}

GET_ALL_TICKETS_DOC = {
    "summary": "Lista todos os chamados",
    "description": "Retorna todos os chamados cadastrados em memória em um array JSON. Caso não haja registros, "
                   "retorna uma lista vazia.",
    "tags": ["Chamados"],
    "produces": ["application/json"],
    "responses": {
        200: {
            "description": "Lista de chamados retornada com sucesso",
            "schema": {
                "type": "array",
                "items": TICKET_SCHEMA,
            },
        }
    },
}

CREATE_TICKET_DOC = {
    "summary": "Cadastra um novo chamado",
    "description": "Cria um novo chamado de suporte, atribuindo um ID incremental automático e status inicial "
                   "'aberto'.",
    "tags": ["Chamados"],
    "consumes": ["application/json"],
    "produces": ["application/json"],
    "parameters": [
        {
            "in": "body",
            "name": "body",
            "required": True,
            "description": "Dados do novo chamado a ser cadastrado",
            "schema": {
                "type": "object",
                "required": ["titulo", "descricao", "solicitante", "prioridade"],
                "properties": {
                    "titulo": {"type": "string", "example": "Impressora sem conexão"},
                    "descricao": {
                        "type": "string",
                        "example": "A impressora do laboratório não aparece na rede.",
                    },
                    "solicitante": {"type": "string", "example": "Ana"},
                    "prioridade": {"type": "string", "example": "media"},
                },
            },
        }
    ],
    "responses": {
        201: {
            "description": "Chamado cadastrado com sucesso",
            "schema": TICKET_SCHEMA,
        }
    },
}

GET_TICKET_BY_ID_DOC = {
    "summary": "Consulta um chamado pelo ID",
    "description": "Busca e retorna os dados de um chamado específico a partir do seu identificador numérico.",
    "tags": ["Chamados"],
    "produces": ["application/json"],
    "parameters": [
        {
            "name": "ticket_id",
            "in": "path",
            "type": "integer",
            "required": True,
            "description": "Identificador único do chamado",
            "example": 1,
        }
    ],
    "responses": {
        200: {
            "description": "Chamado encontrado",
            "schema": TICKET_SCHEMA,
        },
        404: {
            "description": "Chamado não encontrado ou ID inválido",
            "schema": NOT_FOUND_SCHEMA,
        },
    },
}

UPDATE_TICKET_DOC = {
    "summary": "Atualiza um chamado existente",
    "description": "Atualiza os campos editáveis (titulo, descricao, solicitante, status e prioridade) de um chamado "
                   "existente, preservando o seu ID.",
    "tags": ["Chamados"],
    "consumes": ["application/json"],
    "produces": ["application/json"],
    "parameters": [
        {
            "name": "ticket_id",
            "in": "path",
            "type": "integer",
            "required": True,
            "description": "Identificador único do chamado a ser atualizado",
            "example": 1,
        },
        {
            "in": "body",
            "name": "body",
            "required": True,
            "description": "Novos dados do chamado",
            "schema": {
                "type": "object",
                "required": [
                    "titulo",
                    "descricao",
                    "solicitante",
                    "status",
                    "prioridade",
                ],
                "properties": {
                    "titulo": {
                        "type": "string",
                        "example": "Impressora sem conexão na rede",
                    },
                    "descricao": {
                        "type": "string",
                        "example": "Cabo de rede substituído, aguardando teste de impressão.",
                    },
                    "solicitante": {"type": "string", "example": "Ana"},
                    "status": {"type": "string", "example": "em_andamento"},
                    "prioridade": {"type": "string", "example": "alta"},
                },
            },
        },
    ],
    "responses": {
        200: {
            "description": "Chamado atualizado com sucesso",
            "schema": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "titulo": {
                        "type": "string",
                        "example": "Impressora sem conexão na rede",
                    },
                    "descricao": {
                        "type": "string",
                        "example": "Cabo de rede substituído, aguardando teste de impressão.",
                    },
                    "solicitante": {"type": "string", "example": "Ana"},
                    "prioridade": {"type": "string", "example": "alta"},
                    "status": {"type": "string", "example": "em_andamento"},
                },
            },
        },
        404: {
            "description": "Chamado não encontrado ou ID inválido",
            "schema": NOT_FOUND_SCHEMA,
        },
    },
}

DELETE_TICKET_DOC = {
    "summary": "Remove um chamado pelo ID",
    "description": "Exclui permanentemente um chamado cadastrado em memória a partir do seu identificador.",
    "tags": ["Chamados"],
    "produces": ["application/json"],
    "parameters": [
        {
            "name": "ticket_id",
            "in": "path",
            "type": "integer",
            "required": True,
            "description": "Identificador único do chamado a ser removido",
            "example": 1,
        }
    ],
    "responses": {
        204: {
            "description": "Chamado removido com sucesso (sem corpo na resposta)",
        },
        404: {
            "description": "Chamado não encontrado ou ID inválido",
            "schema": NOT_FOUND_SCHEMA,
        },
    },
}
