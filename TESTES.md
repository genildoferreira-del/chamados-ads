# Registro de Testes Manuais - Swagger UI

Roteiro executado manualmente pela interface Swagger UI (`http://127.0.0.1:5000/apidocs/`):

## Passo 1 - Listar sem registros
- **Operacao:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`
- **Status e resultado observados:** `200 OK` - `[]`
- **Situacao:** Sucesso

## Passo 2 - Cadastrar dois chamados diferentes
- **Operacao:** `POST /chamados`
- **JSON enviado (Chamado 1):**
```json
{"titulo": "Impressora sem rede", "descricao": "Impressora do financeiro offline", "solicitante": "Ana Mercia", "prioridade": "media"}
```
- **JSON enviado (Chamado 2):**
```json
{"titulo": "Erro no sistema ERP", "descricao": "Falha ao emitir nota fiscal", "solicitante": "Carlos Lima", "prioridade": "alta"}
```
- **Resultado esperado:** HTTP `201` em ambos, com IDs distintos (`1` e `2`) e status inicial `aberto`
- **Status e resultado observados:** `201 Created` para ambos, IDs `1` e `2`, `status: "aberto"`
- **Situacao:** Sucesso

## Passo 3 - Listar os chamados
- **Operacao:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com os dois registros cadastrados
- **Status e resultado observados:** `200 OK` retornando os chamados `1` e `2`
- **Situacao:** Sucesso

## Passo 4 - Consultar cada chamado pelo ID
- **Operacao:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes de cada chamado
- **Status e resultado observados:** `200 OK` com os dados exatos de cada registro
- **Situacao:** Sucesso

## Passo 5 - Atualizar o primeiro chamado
- **Operacao:** `PUT /chamados/1`
- **JSON enviado:**
```json
{"titulo": "Impressora sem rede", "descricao": "Cabo de rede substituido", "solicitante": "Ana Mercia", "prioridade": "alta", "status": "em andamento"}
```
- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados
- **Status e resultado observados:** `200 OK`, ID `1` preservado e campos atualizados
- **Situacao:** Sucesso

## Passo 6 - Consultar os dois chamados novamente
- **Operacao:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Primeiro atualizado e segundo preservado
- **Status e resultado observados:** `200 OK` - Chamado `1` atualizado e Chamado `2` inalterado
- **Situacao:** Sucesso

## Passo 7 - Excluir o primeiro chamado
- **Operacao:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo
- **Status e resultado observados:** `204 No Content`, resposta sem corpo
- **Situacao:** Sucesso

## Passo 8 - Consultar o chamado excluido
- **Operacao:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que nao foi encontrado
- **Status e resultado observados:** `404 Not Found` - `{"mensagem": "Chamado não encontrado"}`
- **Situacao:** Sucesso

## Passo 9 - Listar novamente
- **Operacao:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado
- **Status e resultado observados:** `200 OK` - array contendo somente o chamado ID `2`
- **Situacao:** Sucesso

## Passo 10 - Atualizar e excluir um ID inexistente
- **Operacao:** `PUT /chamados/999` e `DELETE /chamados/999`
- **JSON enviado no PUT:**
```json
{"titulo": "Teste", "descricao": "Teste", "solicitante": "Teste", "prioridade": "baixa", "status": "aberto"}
```
- **Resultado esperado:** HTTP `404` em ambas as operacoes, sem alterar os registros existentes
- **Status e resultado observados:** `404 Not Found` em ambas (`PUT` e `DELETE`), registro ID `2` preservado
- **Situacao:** Sucesso
