# Registro de Testes Manuais — Persistência SQLite

**Ambiente de execução:** `http://127.0.0.1:5000/apidocs/` (ou `http://localhost:5000/apidocs/`) (Swagger UI)  
**Banco de dados:** SQLite (`instance/chamados.db`), inicializado via `uv run flask --app app init-db`.

---

## Cenário 1 — Cadastrar chamados e verificar persistência após reiniciar a API

### 1.1 Cadastro do primeiro chamado
- **Operação executada:** `POST /chamados`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **Resultado esperado:** HTTP `201` com ID gerado pelo SQLite e `"status": "aberto"`.
- **Status e resultado observados:** HTTP `201` — Retornado chamado com `"id": 1` e `"status": "aberto"`:
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```
- **Indicação:** Sucesso

### 1.2 Cadastro de um segundo chamado (para validação de isolamento)
- **Operação executada:** `POST /chamados`
- **JSON enviado:**
```json
{
  "titulo": "Projetor não liga",
  "descricao": "O projetor da sala 04 não responde ao controle nem ao botão físico.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `201` com novo ID distinto e `"status": "aberto"`.
- **Status e resultado observados:** HTTP `201` — Retornado chamado com `"id": 2` e `"status": "aberto"`.
- **Indicação:** Sucesso

### 1.3 Reinício da API e consulta do registro
- **Procedimento:** O servidor Flask foi encerrado (`Ctrl + C`) e iniciado novamente com `uv run python app.py`.
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `200` retornando os dados persistidos do chamado `1`.
- **Status e resultado observados:** HTTP `200` — O chamado de `id: 1` permaneceu salvo no banco SQLite após o reinício do processo:
```json
{
  "descricao": "A impressora do laboratório não aparece na rede.",
  "id": 1,
  "prioridade": "media",
  "solicitante": "Ana",
  "status": "aberto",
  "titulo": "Impressora sem conexão"
}
```
- **Indicação:** Sucesso

---

## Cenário 2 — Atualizar chamado, reiniciar a API e conferir isolamento

### 2.1 Atualização do primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão na rede",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_andamento"
}
```
- **Resultado esperado:** HTTP `200`, preservando `"id": 1` e refletindo os novos valores.
- **Status e resultado observados:** HTTP `200` — Retornado o chamado atualizado com `"id": 1`:
```json
{
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "id": 1,
  "prioridade": "alta",
  "solicitante": "Ana",
  "status": "em_andamento",
  "titulo": "Impressora sem conexão na rede"
}
```
- **Indicação:** Sucesso

### 2.2 Reinício da API e conferência dos novos dados e do segundo registro
- **Procedimento:** Servidor Flask reiniciado com `uv run python app.py`.
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com o chamado `1` atualizado e o chamado `2` preservado sem alterações.
- **Status e resultado observados:** HTTP `200` — Ambos os registros persistiram corretamente; o chamado `1` manteve `"status": "em_andamento"` e `"prioridade": "alta"`, enquanto o chamado `2` permaneceu intacto com `"status": "aberto"`.
- **Indicação:** Sucesso

---

## Cenário 3 — Excluir chamado, reiniciar a API e confirmar HTTP 404

### 3.1 Exclusão do chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status e resultado observados:** HTTP `204 No Content` — Resposta sem corpo.
- **Indicação:** Sucesso

### 3.2 Reinício da API e consulta do chamado excluído e dos demais
- **Procedimento:** Servidor Flask reiniciado com `uv run python app.py`.
- **Operação executada:** `GET /chamados/1` e `GET /chamados`
- **Resultado esperado:** HTTP `404` com mensagem JSON na consulta do ID `1`, e HTTP `200` contendo apenas o chamado `2` na listagem.
- **Status e resultado observados:**
  - `GET /chamados/1` retornou HTTP `404` com `{"mensagem": "Chamado não encontrado"}`.
  - `GET /chamados` retornou HTTP `200` contendo apenas o registro de `id: 2`, confirmando que a exclusão não afetou os demais registros.
- **Indicação:** Sucesso

---

## Cenário 4 — Consulta, atualização e exclusão de IDs inexistentes

### 4.1 Consulta de ID inexistente
- **Operação executada:** `GET /chamados/9999`
- **Resultado esperado:** HTTP `404` com mensagem JSON.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`.
- **Indicação:** Sucesso

### 4.2 Atualização de ID inexistente
- **Operação executada:** `PUT /chamados/9999`
- **JSON enviado:**
```json
{
  "titulo": "Chamado inexistente",
  "descricao": "Tentativa de atualização em ID que não existe.",
  "solicitante": "Marcos",
  "prioridade": "baixa",
  "status": "fechado"
}
```
- **Resultado esperado:** HTTP `404` com mensagem JSON, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`.
- **Indicação:** Sucesso

### 4.3 Exclusão de ID inexistente
- **Operação executada:** `DELETE /chamados/9999`
- **Resultado esperado:** HTTP `404` com mensagem JSON, sem alterar os registros existentes.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`. Conferido via `GET /chamados` que o chamado `2` permaneceu intacto no banco SQLite.
- **Indicação:** Sucesso
