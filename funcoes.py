from tabulate import tabulate
import random


def criar_turma(turmas):
    nome = input("Nome da turma: ")
    nova_turma = {
        "id": random.randint(1000, 9999),
        "nome": nome
    }
    turmas.append(nova_turma)
    print("Turma criada com sucesso!")

def listar_turmas(turmas):
    if not turmas:
        print("Nenhuma turma cadastrada.")
        return
    print(tabulate(turmas, headers="keys", tablefmt="grid"))

def buscar_turma_por_id(turmas, id_buscado):
    for turma in turmas:
        if turma["id"] == id_buscado:
            return turma
    print("Turma não encontrada.")
    return None


def cadastrar_aluno(alunos):
    nome = input("Nome do aluno: ")
    novo_aluno = {
        "id": random.randint(1000, 9999),
        "nome": nome
    }
    alunos.append(novo_aluno)
    print("Aluno cadastrado com sucesso!")

def listar_alunos(alunos):
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    print(tabulate(alunos, headers="keys", tablefmt="grid"))

def buscar_aluno_por_id(alunos, id_buscado):
    for aluno in alunos:
        if aluno["id"] == id_buscado:
            return aluno
    print("Aluno não encontrado.")
    return None


def adicionar_aluno_na_turma(turmas, alunos, relacoes):
    try:
        id_aluno = int(input("ID do aluno: "))
        id_turma = int(input("ID da turma: "))
    except ValueError:
        print("IDs devem ser números.")
        return

    aluno = buscar_aluno_por_id(alunos, id_aluno)
    turma = buscar_turma_por_id(turmas, id_turma)

    if aluno and turma:
        relacoes.append({"id_aluno": id_aluno, "id_turma": id_turma})
        print("Aluno adicionado à turma com sucesso!")

def listar_alunos_da_turma(relacoes, alunos, turmas):
    try:
        id_turma = int(input("ID da turma: "))
    except ValueError:
        print("ID inválido.")
        return

    turma = buscar_turma_por_id(turmas, id_turma)
    if not turma:
        return

    alunos_na_turma = []
    for rel in relacoes:
        if rel["id_turma"] == id_turma:
            aluno = buscar_aluno_por_id(alunos, rel["id_aluno"])
            if aluno:
                alunos_na_turma.append(aluno)

    if alunos_na_turma:
        print(f"Alunos da turma {turma['nome']}:")
        print(tabulate(alunos_na_turma, headers="keys", tablefmt="grid"))
    else:
        print("Nenhum aluno nesta turma.")

def remover_aluno_da_turma(relacoes):
    try:
        id_aluno = int(input("ID do aluno: "))
        id_turma = int(input("ID da turma: "))
    except ValueError:
        print("IDs inválidos.")
        return

    for rel in relacoes:
        if rel["id_aluno"] == id_aluno and rel["id_turma"] == id_turma:
            relacoes.remove(rel)
            print("Aluno removido da turma.")
            return
    print("Relação não encontrada.")


