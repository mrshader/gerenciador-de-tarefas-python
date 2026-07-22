from funcoes import adicionartarefa, vertarefasjson, removertarefa, marcarcomofeita, atualizartarefa
while True:
    print("""
    ================================
    Gerenciador de tarefas
    ================================
    1 | Adicionar uma nova tarefa
    2 | Ver as tarefas
    3 | Remover a tarefa
    4 | Marcar como concluida
    5 | Atualizar tarefa
    6 | Sair
    ================================
    """)
    opcao = input("Escolha: ")
    if opcao == "1":
        adicionartarefa()
    elif opcao == "2":
        vertarefasjson()
    elif opcao == "3": 
        removertarefa()
    elif opcao == "4":
        marcarcomofeita()
    elif opcao == "5":
        atualizartarefa()
    elif opcao == "6":
        print("Obrigado por utilizar o Gerenciador de Tarefas! Seus dados estao salvos.")
        break
    else:
        print("Escolha uma das opcoes.")