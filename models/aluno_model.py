alunos = [
    {"id": 1, "nome": "Carlos Silva", "cpf": "11111111111", "idade": 25},
    {"id": 2, "nome": "Ana Souza", "cpf": "22222222222", "idade": 30},
    {"id": 3, "nome": "Mariana Costa", "cpf": "33333333333", "idade": 28},
    {"id": 4, "nome": "João Pedro", "cpf": "44444444444", "idade": 35},
    {"id": 5, "nome": "Fernanda Lima", "cpf": "55555555555", "idade": 22},
]

def listar_alunos():
    return alunos

def buscar_aluno(id):
    return next((aluno for aluno in alunos if aluno["id"] == id), None)

def adicionar_aluno(novo_aluno):
    alunos.append(novo_aluno)
    return novo_aluno

def atualizar_aluno(id, dados):
    aluno = buscar_aluno(id)
    if aluno:
        aluno.update(dados)
    return aluno

def deletar_aluno(id):
    global alunos
    aluno = buscar_aluno(id)
    if aluno:
        alunos = [a for a in alunos if a["id"] != id]
    return aluno
