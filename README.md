# API de Chamados de Suporte

---

**Nome completo:** Felipe Pereira de Souza Silva

## Objetivo do projeto
Esta API foi desenvolvida em **Flask** com persistência em **SQLite** para gerenciar o fluxo de chamados de suporte técnico. Ela permite o cadastro, listagem, consulta por ID, atualização e exclusão de tickets de atendimento, garantindo respostas estruturadas em formato JSON, comandos SQL parametrizados e documentação interativa via **Flasgger (Swagger 2.0)**.

## Estrutura do projeto

```text
├── instance/           # Diretório local do banco SQLite (ignorado pelo Git)
├── .gitignore          # Regras de arquivos e pastas ignorados no versionamento
├── schema.sql          # Script SQL de criação da tabela de chamados
├── db.py               # Gerenciamento de conexão SQLite e comando init-db
├── app.py              # Aplicação principal Flask com as rotas e operações CRUD no SQLite
├── doc.py              # Especificações e configurações do Swagger 2.0 (Flasgger)
├── test_app.py         # Suíte de testes automatizados utilizando pytest
├── TESTES.md           # Registro dos resultados dos testes manuais de persistência
├── pyproject.toml      # Metadados e dependências do projeto
├── uv.lock             # Arquivo de lock determinístico das dependências
└── README.md           # Documentação geral, instruções de instalação e uso da API
```

## Requisitos e instalação das dependências
- **Python 3.10+**
- **`uv`** (gerenciador de pacotes e ambientes virtuais)

Para instalar todas as dependências do projeto de forma determinística a partir do arquivo `uv.lock`, execute na raiz do repositório:

```bash
uv sync --locked
```

## Como inicializar o banco de dados
O banco de dados SQLite é armazenado em `instance/chamados.db`. Para inicializar a estrutura da tabela a partir do `schema.sql` (sem apagar registros caso o banco já exista), execute:

```bash
uv run flask --app app init-db
```

## Como executar a aplicação
Com o ambiente configurado e o banco inicializado, inicie o servidor da API:

```bash
uv run python app.py
```

O servidor será iniciado localmente em `http://127.0.0.1:5000` (ou `http://localhost:5000`).

## Como executar os testes automatizados
Para rodar a suíte de testes com banco SQLite temporário isolado, execute:

```bash
uv run pytest
```

## Documentação Interativa (Swagger UI)
A API disponibiliza documentação interativa gerada com **Flasgger** no padrão **Swagger 2.0**:

- **Interface Swagger UI:** `http://127.0.0.1:5000/apidocs/`
- **Especificação Swagger JSON:** `http://127.0.0.1:5000/apispec_1.json`

## Endpoints

- `GET /` — Retorna a mensagem padrão indicando que a API está ativa (`200 OK`).
- `GET /chamados` — Consulta o banco SQLite e retorna todos os chamados cadastrados em um array JSON (`200 OK`), ou `[]` quando vazio.
- `POST /chamados` — Cadastra um novo chamado no SQLite, gera o ID automaticamente e define o status inicial como `"aberto"` (`201 Created`).
- `GET /chamados/{ticket_id}` — Retorna os dados de um chamado específico pelo seu ID (`200 OK`) ou mensagem JSON de erro quando não existir (`404 Not Found`).
- `PUT /chamados/{ticket_id}` — Atualiza `titulo`, `descricao`, `solicitante`, `prioridade` e `status` no SQLite, preservando o ID (`200 OK`), ou retorna `404 Not Found` se o ID não existir.
- `DELETE /chamados/{ticket_id}` — Exclui o chamado do banco SQLite pelo seu ID (`204 No Content`, sem corpo) ou retorna `404 Not Found` quando não existir.

## Exemplos de JSON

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
  "prioridade": "alta",
  "status": "em_andamento"
}
```