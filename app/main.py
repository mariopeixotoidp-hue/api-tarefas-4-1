"""API REST de tarefas (TODO list) - Exercicio 4.1.

Armazenamento em memoria: o dicionario zera sempre que o processo reinicia.
Contrato: GET /health, POST /tarefas, GET /tarefas/{id}, GET /tarefas, PUT /tarefas/{id}.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas - Exercicio 4.1")

# Store em memoria. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    """Corpo do POST: apenas o titulo."""

    titulo: str


class TarefaUpdate(BaseModel):
    """Corpo do PUT: titulo e situacao."""

    titulo: str
    concluida: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas/{tarefa_id}")
def obter(tarefa_id: int):
    if tarefa_id not in _tarefas:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    return _tarefas[tarefa_id]


@app.get("/tarefas")
def listar():
    return list(_tarefas.values())


@app.put("/tarefas/{tarefa_id}")
def atualizar(tarefa_id: int, dados: TarefaUpdate):
    if tarefa_id not in _tarefas:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    tarefa = _tarefas[tarefa_id]
    tarefa["titulo"] = dados.titulo
    tarefa["concluida"] = dados.concluida
    return tarefa
