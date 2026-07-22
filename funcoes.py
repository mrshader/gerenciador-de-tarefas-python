from datetime import date
import json
import os

ARQUIVO = "tarefas.json"

if not os.path.exists(ARQUIVO):
    dicionariodefinido = {
        1: {
            "nome": "teste",
            "descricao": "descricao para teste.",
            "estado": "finalizada",
            "data": "12/3/2003"
        }
    }

    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(
            dicionariodefinido,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
    dadosbrutos = json.load(arquivo)
    dicionario = {
        int(id_txt): info
        for id_txt, info in dadosbrutos.items()
    }

data = date.today()
datacorreta = data.strftime("%d/%m/%Y")

def salvarnojson():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            json.dump(dicionario, arquivo, indent=4, ensure_ascii=False)

def adicionartarefa():
    nomedatarefa = input("Crie um nome para sua tarefa: ")
    descricao = input("Descricao da sua tarefa:\n ")
    numerodatarefa = max(dicionario.keys()) + 1 if dicionario else 1
    dicionario[numerodatarefa] = {
        "nome":nomedatarefa,
        "descricao":descricao,
        "estado":"em andamento",
        "data":datacorreta
    }
    salvarnojson()
    print("Tarefa adicionada com sucesso!")
def vertarefasjson():
    print("\n" + "=" * 40)
    print("      LISTA DE TAREFAS")
    print("=" * 40)
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
                    tarefas = json.load(arquivo)
        if not tarefas:
                    print("Nenhuma tarefa cadastrada.")
        else:
            for tarefaid, dados in tarefas.items():
                print(f"ID: {tarefaid}")
                print(f"Nome: {dados['nome']}")
                print(f"Descrição: {dados['descricao']}")
                print(f"Data: {dados['data']}")
                print(f"Estado: {dados['estado']}")
                print("-" * 40)
    except FileNotFoundError:
        print("Arquivo de tarefas não encontrado.")
def removertarefa():
    try:
        vertarefasjson()
        iddatarefa = int(input("Qual o id da sua tarefa: "))
        confirmar = input("Voce quer realmente remover? (s/n): ") 
        if "s" in confirmar.lower():
            del dicionario[iddatarefa]
            print("Tarefa deletada com sucesso!")
            salvarnojson()
    except (KeyError, ValueError):
        print("Digite um ID existente.")
def marcarcomofeita():
    try:
        iddatarefa = int(input("Digite o id da tarefa: "))
        if iddatarefa in dicionario:
            dicionario[iddatarefa]["estado"] = "concluida"
            salvarnojson()
            print("Marcada com sucesso!")
        else:
            print("ID nao encontrado.")
    except ValueError:
            print("Por favor, digite um numero de ID valido")
def atualizartarefa():
    print("DIGITE (n) PARA AS ATUALIZACOES QUE VOCE NAO QUER FAZER!")
    vertarefasjson()
    try:
        idparaatualizartarefa = int(input("Qual o ID da tarefa que voce quer atualizar: "))

        atualizarnome = input("Atualize o nome da tarefa: ")
        atualizardescricao = input("Atualize sua descricao:\n")

        if atualizarnome.lower() != "n":
            dicionario[idparaatualizartarefa]["nome"] = atualizarnome

        if atualizardescricao.lower() != "n":
            dicionario[idparaatualizartarefa]["descricao"] = atualizardescricao

        salvarnojson()
        print("Tarefa atualizada com sucesso!")

    except (KeyError, ValueError):
        print("Digite um ID existente.")