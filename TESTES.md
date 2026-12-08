# Registro de Testes Manuais — Swagger UI

**Ambiente de execução:** `http://localhost:5000/apidocs/`  
**Servidor:** Flask + Flasgger (Swagger 2.0), armazenamento em memória recém-iniciado.

---

## Passo 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON vazio (`[]`).
- **Status e resultado observados:** HTTP `200` — Corpo retornado: `[]`
- **Indicação:** Sucesso

---

## Passo 2 — Cadastrar dois chamados diferentes

### Cadastro 1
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
- **Resultado esperado:** HTTP `201` com ID gerado automaticamente e `"status": "aberto"`.
- **Status e resultado observados:** HTTP `201` — Retornado objeto com `"id": 1` e `"status": "aberto"`:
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

### Cadastro 2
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
- **Resultado esperado:** HTTP `201` com ID distinto do primeiro e `"status": "aberto"`.
- **Status e resultado observados:** HTTP `201` — Retornado objeto com `"id": 2` e `"status": "aberto"`:
```json
{
  "descricao": "O projetor da sala 04 não responde ao controle nem ao botão físico.",
  "id": 2,
  "prioridade": "alta",
  "solicitante": "Carlos",
  "status": "aberto",
  "titulo": "Projetor não liga"
}
```
- **Indicação:** Sucesso

---

## Passo 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200` — Array JSON retornado com os registros de `id: 1` e `id: 2`:
```json
[
  {
    "descricao": "A impressora do laboratório não aparece na rede.",
    "id": 1,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  },
  {
    "descricao": "O projetor da sala 04 não responde ao controle nem ao botão físico.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Projetor não liga"
  }
]
```
- **Indicação:** Sucesso

---

## Passo 4 — Consultar cada chamado pelo ID

### Consulta do primeiro chamado
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `200` e os dados correspondentes ao chamado `1`.
- **Status e resultado observados:** HTTP `200` — Retornado o JSON completo do chamado de `id: 1`:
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

### Consulta do segundo chamado
- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes ao chamado `2`.
- **Status e resultado observados:** HTTP `200` — Retornado o JSON completo do chamado de `id: 2`:
```json
{
  "descricao": "O projetor da sala 04 não responde ao controle nem ao botão físico.",
  "id": 2,
  "prioridade": "alta",
  "solicitante": "Carlos",
  "status": "aberto",
  "titulo": "Projetor não liga"
}
```
- **Indicação:** Sucesso

---

## Passo 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão na rede",
  "descricao": "Cabo de rede substituído, aguardando teste de impressão.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `200`, preservando `"id": 1` e refletindo os campos atualizados.
- **Status e resultado observados:** HTTP `200` — Retornado o chamado com `"id": 1` preservado e os novos valores de `titulo`, `descricao`, `status` e `prioridade`:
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

---

## Passo 6 — Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2` (conferido também via `GET /chamados`)
- **Resultado esperado:** Primeiro chamado (`id: 1`) atualizado e segundo chamado (`id: 2`) preservado sem alterações.
- **Status e resultado observados:** HTTP `200` em ambas as consultas — Chamado `1` apresentou `"status": "em_andamento"` e `"prioridade": "alta"`, enquanto o chamado `2` permaneceu intacto com `"status": "aberto"` e `"titulo": "Projetor não liga"`.
- **Indicação:** Sucesso

---

## Passo 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status e resultado observados:** HTTP `204 No Content` — Resposta sem corpo.
- **Indicação:** Sucesso

---

## Passo 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` — Corpo retornado:
```json
{
  "mensagem": "Chamado não encontrado"
}
```
- **Indicação:** Sucesso

---

## Passo 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado (`id: 2`).
- **Status e resultado observados:** HTTP `200` — Array JSON contendo exclusivamente o chamado de `id: 2`:
```json
[
  {
    "descricao": "O projetor da sala 04 não responde ao controle nem ao botão físico.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Projetor não liga"
  }
]
```
- **Indicação:** Sucesso

---

## Passo 10 — Atualizar e excluir um ID inexistente

### Atualização de ID inexistente
- **Operação executada:** `PUT /chamados/999`
- **JSON enviado:**
```json
{
  "titulo": "Chamado inexistente",
  "descricao": "Tentativa de atualização em ID que não existe.",
  "solicitante": "Marcos",
  "status": "fechado",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** HTTP `404` e nenhuma alteração nos registros existentes.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`. Consulta posterior confirmou que o registro `id: 2` permaneceu intacto.
- **Indicação:** Sucesso

### Exclusão de ID inexistente
- **Operação executada:** `DELETE /chamados/999`
- **Resultado esperado:** HTTP `404` e nenhuma alteração nos registros existentes.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`. Consulta via `GET /chamados` confirmou que o registro `id: 2` permaneceu preservado.
- **Indicação:** Sucesso
