import json
import uuid
from typing import List, Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# Inicializa a aplicação FastAPI
# Acesse https://fastapi.tiangolo.com/ para mais informações sobre o framework
app = FastAPI(
    title="API de Tarefas",
    description="Uma API simples para gerenciar uma lista de tarefas em um arquivo JSON.",
    version="1.0.0"
)

# Define o caminho para o nosso "banco de dados" JSON
JSON_FILE = "tasks.json"


# --- Modelos de Dados (Pydantic) ---
# Usamos Pydantic para definir a estrutura dos dados que nossa API manipula.
# Acesse https://docs.pydantic.dev/latest/ para mais informações sobre Pydantic.
# OBS: não fazemos a instalação explícita do Pydantic, pois ele já vem como dependência do FastAPI.

class Task(BaseModel):
    """
    Modelo de dados para uma tarefa.
    Define a estrutura que uma tarefa deve ter.
    """
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), alias="_id")
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskUpdate(BaseModel):
    """
    Modelo para atualização de uma tarefa.
    Todos os campos são opcionais, permitindo atualizações parciais.
    """
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# --- Funções Auxiliares para Manipular o JSON ---

def read_tasks_from_db() -> List[Task]:
    """Lê todas as tarefas do arquivo JSON."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            # Carrega os dados do arquivo
            tasks_data = json.load(f)
            # Converte a lista de dicionários em uma lista de objetos Task
            return [Task(**task) for task in tasks_data]
    except (FileNotFoundError, json.JSONDecodeError):
        # Se o arquivo não existir ou estiver vazio/corrompido, retorna uma lista vazia
        return []


def write_tasks_to_db(tasks: List[Task]):
    """Escreve a lista de tarefas de volta para o arquivo JSON."""
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        # Converte a lista de objetos Task para uma lista de dicionários
        tasks_data = [task.model_dump(by_alias=True) for task in tasks]
        # Escreve os dados no arquivo com formatação legível
        json.dump(tasks_data, f, indent=4, ensure_ascii=False)


# --- Endpoints da API ---
# Note que a definição dos endpoints não leva em consideração o Host.
# Por exemplo, um ambiente produtivo podemos ter um domínio como api.exemplo.com
# e em ambiente de testes um domínio como teste.exemplo.com.
# precisamos apenas nos preocupar com o caminho após o domínio.
# Assim, o endpoint /tasks/ será o mesmo em ambos os ambientes.
# Exemplos:
# - Produção: https://api.exemplo.com/tasks/
# - Testes: https://teste.exemplo.com/tasks/

@app.post("/tasks/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: Task):
    """
    Cria uma nova tarefa.

    Recebe os dados de uma tarefa no corpo da requisição,
    adiciona à lista de tarefas e salva no arquivo JSON.
    """
    # Lê as tarefas existentes
    tasks = read_tasks_from_db()
    # Adiciona a nova tarefa à lista
    tasks.append(task)
    # Salva a lista atualizada no arquivo
    write_tasks_to_db(tasks)
    return task


@app.get("/tasks/", response_model=List[Task])
def get_all_tasks():
    """Retorna uma lista com todas as tarefas."""
    # Simplesmente lê e retorna todas as tarefas do arquivo
    return read_tasks_from_db()


@app.get("/tasks/{task_id}", response_model=Task)
def get_task_by_id(task_id: str):
    """
    Busca e retorna uma única tarefa pelo seu ID.

    Se a tarefa não for encontrada, retorna um erro 404.
    """
    # Lê as tarefas existentes
    tasks = read_tasks_from_db()
    # Procura a tarefa com o ID correspondente
    for task in tasks:
        if task.id == task_id:
            return task
    # Se o loop terminar e a tarefa não for encontrada, lança uma exceção HTTP
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, task_update: TaskUpdate):
    """
    Atualiza uma tarefa existente.

    Busca a tarefa pelo ID e atualiza os campos fornecidos no corpo da requisição.
    """
    tasks = read_tasks_from_db()
    # Encontra o índice da tarefa a ser atualizada
    task_index = -1
    for i, current_task in enumerate(tasks):
        if current_task.id == task_id:
            task_index = i
            break

    # Se a tarefa não foi encontrada, retorna erro 404
    if task_index == -1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")

    # Obtém a tarefa a ser atualizada
    task_to_update = tasks[task_index]
    # Converte os dados da requisição para um dicionário, excluindo valores não definidos
    update_data = task_update.model_dump(exclude_unset=True)
    # Cria uma cópia atualizada da tarefa
    updated_task = task_to_update.model_copy(update=update_data)
    # Substitui a tarefa antiga pela nova na lista
    tasks[task_index] = updated_task
    # Salva a lista atualizada no arquivo
    write_tasks_to_db(tasks)
    return updated_task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    """
    Deleta uma tarefa pelo seu ID.

    Se a tarefa for deletada com sucesso, retorna o status 204 No Content.
    """
    tasks = read_tasks_from_db()
    # Cria uma nova lista contendo todas as tarefas, exceto a que deve ser deletada
    tasks_after_deletion = [task for task in tasks if task.id != task_id]

    # Se o tamanho da lista não mudou, a tarefa não foi encontrada
    if len(tasks) == len(tasks_after_deletion):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")

    # Salva a nova lista (sem a tarefa deletada) no arquivo
    write_tasks_to_db(tasks_after_deletion)
    # Retorna uma resposta vazia com status 204
    return