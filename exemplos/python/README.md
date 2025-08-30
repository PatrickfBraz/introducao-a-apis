# API de Tarefas com FastAPI

Esta é uma API simples construída com Python e FastAPI para gerenciar uma lista de tarefas. Os dados são armazenados em
um arquivo local chamado `tasks.json`.

A API suporta as seguintes operações:

- **Criar** uma nova tarefa.
- **Listar** todas as tarefas.
- **Obter** uma tarefa específica por seu ID.
- **Atualizar** uma tarefa existente.
- **Deletar** uma tarefa.

## Como Executar a API Localmente

Siga os passos abaixo para configurar e executar a API em seu ambiente local.

### Pré-requisitos

- **Python 3.7+** instalado. Você pode verificar sua versão com o comando `python --version` ou `python3 --version`.

### 1. Crie um Ambiente Virtual

É uma boa prática criar um ambiente virtual para isolar as dependências do projeto.

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell)**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Instale as Dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias (fastapi e uvicorn).

```bash
pip install fastapi "uvicorn[standard]"
```

3. Execute o Servidor da API
   Navegue até o diretório onde o arquivo main.py está localizado e execute o seguinte comando no terminal:

```bash
uvicorn main:app --reload
```

* main: refere-se ao arquivo main.py.
* app: refere-se ao objeto app = FastAPI() criado dentro do arquivo.
* --reload: faz com que o servidor reinicie automaticamente após qualquer alteração no código.

4. Acesse a API
   Após executar o comando acima, o servidor estará rodando. Você verá uma saída no terminal parecida com esta:

```bash
INFO:     Will watch for changes in these directories: ['../introducao-a-apis/exemplos/python']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [3459269] using WatchFiles
INFO:     Started server process [3459271]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

Agora você pode interagir com a API:

Documentação Interativa (Swagger UI): Abra seu navegador e acesse http://127.0.0.1:8000/docs. Aqui você pode visualizar
todos os endpoints e testá-los diretamente.

Documentação Alternativa (ReDoc): Acesse http://127.0.0.1:8000/redoc.

Ao interagir com a API (por exemplo, criando uma nova tarefa), um arquivo tasks.json será criado automaticamente no
mesmo diretório para armazenar os dados.
