# Registro de Testes Manuais - Swagger UI

Testes executados manualmente na interface Swagger UI (`http://127.0.0.1:5000/apidocs/`):

| Passo | Metodo e Rota | Descricao | Esperado | Obtido | Resultado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `GET /` | Status da API | `200 OK` | `200 OK` | Sucesso |
| 2 | `GET /chamados` | Listar lista vazia | `200 OK` | `200 OK` | Sucesso |
| 3 | `POST /chamados` | Cadastrar 1o chamado | `201 Created` | `201 Created` | Sucesso |
| 4 | `POST /chamados` | Cadastrar 2o chamado | `201 Created` | `201 Created` | Sucesso |
| 5 | `GET /chamados` | Listar apos cadastros | `200 OK` | `200 OK` | Sucesso |
| 6 | `GET /chamados/1` | Consultar ID existente | `200 OK` | `200 OK` | Sucesso |
| 7 | `GET /chamados/999` | Consultar ID inexistente | `404 Not Found` | `404 Not Found` | Sucesso |
| 8 | `PUT /chamados/1` | Atualizar chamado ID 1 | `200 OK` | `200 OK` | Sucesso |
| 9 | `DELETE /chamados/2` | Remover chamado ID 2 | `200 OK` | `200 OK` | Sucesso |
| 10 | `GET /chamados` | Listar apos exclusao | `200 OK` | `200 OK` | Sucesso |
