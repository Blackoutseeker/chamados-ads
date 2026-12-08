# API de Chamados de Suporte

---

**Nome completo:** Felipe Pereira de Souza Silva

## Objetivo do projeto
Esta API foi desenvolvida em **Flask** com o objetivo de gerenciar o fluxo de chamados de suporte técnico. Ela permite o cadastro, consulta, atualização e exclusão de tickets de atendimento em memória, garantindo respostas estruturadas em formato JSON e documentação interativa via **Flasgger (Swagger 2.0)**.

## Estrutura do projeto

```text
├── app.py          # Aplicação principal Flask com as rotas e regras do CRUD em memória
├── doc.py          # Especificações e configurações do Swagger 2.0 (Flasgger) para as rotas
├── test_app.py     # Suíte de testes automatizados utilizando pytest
├── TESTES.md       # Registro dos resultados dos testes manuais executados pela Swagger UI
├── pyproject.toml  # Metadados e dependências do projeto
├── uv.lock         # Arquivo de lock determinístico das dependências
└── README.md       # Documentação geral, instruções de instalação e uso da API
```

- **`app.py`**: Contém a instância do servidor Flask, o armazenamento em memória e a implementação dos endpoints da API.
- **`doc.py`**: Centraliza a configuração do Flasgger (`SWAGGER_CONFIG`, `SWAGGER_TEMPLATE`) e os dicionários de especificação Swagger 2.0 importados pelas rotas via `@swag_from`.
- **`test_app.py`**: Reúne os testes automatizados com `pytest` para validar o comportamento dos endpoints, status HTTP e rotas da documentação.
- **`TESTES.md`**: Documenta passo a passo a execução manual do roteiro de testes do CRUD realizada diretamente pela interface Swagger UI.

## Como instalar as dependências
O projeto utiliza o **`uv`** como package manager e gerenciador de ambientes virtuais. Para instalar todas as dependências (incluindo o `flasgger` e ferramentas de teste) de forma determinística utilizando o arquivo de lock, execute o comando abaixo na raiz do projeto:

```bash
uv sync --locked
```

*Nota: Esse comando criará automaticamente o ambiente virtual (`.venv`) e instalará exatamente as versões especificadas no arquivo `uv.lock`.*

## Como executar a aplicação
Com as dependências instaladas e o ambiente virtual configurado pelo `uv`, inicie o servidor de desenvolvimento da API:

```bash
uv run python app.py
```

O servidor será iniciado localmente em `http://127.0.0.1:5000` (ou `http://localhost:5000`).

## Como executar os testes automatizados
Para rodar a suíte de testes unitários e de integração com `pytest`, execute:

```bash
uv run pytest
```

## Documentação Interativa (Swagger UI)
A API conta com documentação interativa gerada automaticamente com **Flasgger** no padrão **Swagger 2.0**:

- **Interface Swagger UI:** `http://localhost/apidocs/`
- **Especificação OpenAPI / Swagger JSON:** `http://localhost:5000/apispec_1.json`

## Como acessar a rota inicial e resposta esperada
Para verificar se a API está funcionando corretamente, acesse a rota raiz (`/`) pelo navegador, Swagger UI ou cliente HTTP:

- **URL de acesso:** `http://localhost:5000/`
- **Método HTTP:** `GET`
- **Resposta esperada (Status Code `200 OK` e `Content-Type: application/json`):**

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

## Endpoints

- `GET /` — Retorna a mensagem padrão indicando que a API está ativa.
- `GET /chamados` — Lista todos os chamados cadastrados em memória (`200 OK`). Retorna `[]` quando não há registros.
- `POST /chamados` — Cadastra um novo chamado, atribuindo ID incremental automático e status inicial `"aberto"` (`201 Created`).
- `GET /chamados/{ticket_id}` — Retorna os dados de um chamado específico pelo seu ID (`200 OK`) ou erro caso não exista (`404 Not Found`).
- `PUT /chamados/{ticket_id}` — Atualiza os campos editáveis (`titulo`, `descricao`, `solicitante`, `status` e `prioridade`) de um chamado existente, preservando o seu ID (`200 OK`), ou retorna `404 Not Found` se o ID não existir.
- `DELETE /chamados/{ticket_id}` — Remove um chamado pelo seu ID (`204 No Content`, sem corpo) ou retorna `404 Not Found` se o ID não existir.

## Exemplos de uso

### Cadastro de um novo chamado (`POST /chamados`)

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização de um chamado existente (`PUT /chamados/1`)

```json
{
  "titulo": "Impressora sem conexão na rede",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```