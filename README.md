# API REST de Tarefas — Exercício 4.1

API mínima em **FastAPI** que serve de backend para uma aplicação de TODO list.
As tarefas ficam **em memória** (um `dict`) e o armazenamento zera sempre que a API reinicia.

## Contrato

Recurso `tarefa`:

```json
{ "id": 1, "titulo": "estudar APIs", "concluida": false }
```

| Método | Rota            | Corpo de entrada                            | Resposta |
|--------|-----------------|---------------------------------------------|----------|
| GET    | `/health`       | —                                           | `200` `{"status":"ok"}` |
| POST   | `/tarefas`      | `{"titulo": "<str>"}`                       | `201` tarefa criada (`concluida: false`) |
| GET    | `/tarefas/{id}` | —                                           | `200` tarefa; `404` se não existe |
| GET    | `/tarefas`      | —                                           | `200` lista de tarefas |
| PUT    | `/tarefas/{id}` | `{"titulo": "<str>", "concluida": <bool>}`  | `200` tarefa atualizada; `404` se não existe |

O `id` é gerado automaticamente, começando em `1`.

## Como rodar

```bash
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
```

Com a API no ar, a documentação interativa fica em `http://localhost:8000/docs`.

## Testes manuais (Git Bash)

```bash
curl -s http://localhost:8000/health
curl -s -X POST http://localhost:8000/tarefas -H "Content-Type: application/json" -d '{"titulo":"estudar APIs"}'
curl -s http://localhost:8000/tarefas/1
curl -s -X PUT http://localhost:8000/tarefas/1 -H "Content-Type: application/json" -d '{"titulo":"estudar APIs REST","concluida":true}'
curl -s http://localhost:8000/tarefas
```

## Validação

Reinicie a API (para o armazenamento ficar vazio) e, em outro terminal, rode:

```bash
autograde validar 4.1
```

## Estrutura

```
app/
  __init__.py
  main.py
requirements.txt
README.md
.autograde-exercise
```
