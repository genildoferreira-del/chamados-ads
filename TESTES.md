# Registro de Testes Manuais - Persistência em SQLite (Swagger UI)

Roteiro executado manualmente pela interface Swagger UI (`http://127.0.0.1:5000/apidocs/`) validando o CRUD completo e a persistência dos dados no banco SQLite após reinicializações do servidor Flask:

## Passo 1 - Listagem inicial no banco
- **Operacao:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON com os registros existentes no banco (ou `[]` quando vazio)
- **Status e resultado observados:** `200 OK` - `[]`
- **Situacao:** Sucesso

## Passo 2 - Cadastrar dois chamados e reiniciar a API (Teste de Persistência 1)
- **Operacao:** `POST /chamados`
- **JSON enviado (Chamado A):**
```json
{
  "titulo": "Impressora sem rede",
  "descricao": "Impressora do financeiro offline",
  "solicitante": "Ana Mercia",
  "prioridade": "media"
}