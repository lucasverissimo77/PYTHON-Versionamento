
# Sistema de Instituição de Ensino em Python
# Feito por Lucas Verissimo, Caio Azevedo e Yuri Quites
# Lucas Verissimo Fundador do KODEFORGE
# https://www.kodeforge.com.br
# Versão 3.0 - Código corrigido

import os
import time


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


lista_alunos = ["kelvens", "joao", "lucas", "Marcos", "Matheus", "Mateus"]


def selection_sort_crescente():
    print("=== Sistema de Ordenação Selection Sort ===")
    n = len(lista_alunos)

    for i in range(n):
        menor = i

        for j in range(i + 1, n):
            if lista_alunos[j].lower() < lista_alunos[menor].lower():
                menor = j

        lista_alunos[i], lista_alunos[menor] = lista_alunos[menor], lista_alunos[i]

    print("Lista Ordenada com Sucesso")
    print(lista_alunos)
    input("Aperte Enter para voltar ao Menu")
    limpar_tela()


def selection_sort_decrescente():
    print("=== Sistema de Ordenação Selection Sort ===")
    n = len(lista_alunos)

    for i in range(n):
        maior = i

        for j in range(i + 1, n):
            if lista_alunos[j].lower() > lista_alunos[maior].lower():
                maior = j

        lista_alunos[i], lista_alunos[maior] = lista_alunos[maior], lista_alunos[i]

    print("Lista Ordenada com Sucesso")
    print(lista_alunos)
    input("Aperte Enter para voltar ao Menu")
    limpar_tela()


def bubble_sort_crescente():
    print("=== Sistema de Ordenação Bubble Sort ===")
    n = len(lista_alunos)

    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_alunos[j].lower() > lista_alunos[j + 1].lower():
                lista_alunos[j], lista_alunos[j + 1] = lista_alunos[j + 1], lista_alunos[j]

    print("Lista Ordenada com Sucesso")
    print(lista_alunos)
    input("Aperte Enter para voltar ao Menu")
    limpar_tela()


def bubble_sort_decrescente():
    print("=== Sistema de Ordenação Bubble Sort ===")
    n = len(lista_alunos)

    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_alunos[j].lower() < lista_alunos[j + 1].lower():
                lista_alunos[j], lista_alunos[j + 1] = lista_alunos[j + 1], lista_alunos[j]

    print("Lista Ordenada com Sucesso")
    print(lista_alunos)
    input("Aperte Enter para voltar ao Menu")
    limpar_tela()


def ordernar_lista():
    print("=== Ordernação de Lista ===\n")
    print("Digite a opção desejada para a ordenação")
    print("Opção 1: Bubble sort")
    print("Opção 2: Selection sort")
    print("Opção 3: Sair")

    try:
        resposta = int(input("> ").strip())
    except ValueError:
        print("O valor digitado é inválido, tentando novamente...")
        time.sleep(2.5)
        limpar_tela()
        return

    if resposta == 1 or resposta == 2:
        print("Você deseja ordenar em que ordem?")
        print("Opção 1: Crescente \nOpção 2: Decrescente")

        try:
            resposta_opcao = int(input("> ").strip())
        except ValueError:
            print("Valor informado não é permitido.")
            time.sleep(2.5)
            limpar_tela()
            return

        if resposta == 1:
            if resposta_opcao == 1:
                bubble_sort_crescente()
            elif resposta_opcao == 2:
                bubble_sort_decrescente()
            else:
                print("Opção inválida.")

        elif resposta == 2:
            if resposta_opcao == 1:
                selection_sort_crescente()
            elif resposta_opcao == 2:
                selection_sort_decrescente()
            else:
                print("Opção inválida.")

    elif resposta == 3:
        limpar_tela()

    else:
        print("Opção inválida.")


def busca_sequencial(aluno_procurado):
    alunos_encontrados = 0

    print("=== Busca Sequencial ===\n")
    encontrado = False

    for i, aluno in enumerate(lista_alunos, start=1):
        alunos_encontrados += 1

        if aluno.lower() == aluno_procurado.lower():
            print(f"O aluno {aluno_procurado} foi achado com registro N: {i}")
            encontrado = True
            time.sleep(1)

    if not encontrado:
        print("O aluno não foi encontrado na lista")

    print(f"Alunos verificados na operação: {alunos_encontrados}")
    input("Digite Enter para voltar ao menu principal")
    limpar_tela()


def busca_binaria(aluno_procurado):
    print("=== Busca Binária ===\n")

    # Cria uma cópia ordenada para não alterar a lista original.
    alunos_ordenados = sorted(lista_alunos, key=str.lower)

    inicio = 0
    fim = len(alunos_ordenados) - 1
    encontrado = False
    alunos_encontrados = 0

    while inicio <= fim:
        meio = (inicio + fim) // 2
        alunos_encontrados += 1

        aluno_meio = alunos_ordenados[meio].lower()

        if aluno_meio == aluno_procurado.lower():
            print(
                f"O aluno {aluno_procurado} foi encontrado "
                f"com Número de Registro: {lista_alunos.index(alunos_ordenados[meio]) + 1}"
            )
            encontrado = True
            break

        elif aluno_meio < aluno_procurado.lower():
            inicio = meio + 1

        else:
            fim = meio - 1

    if not encontrado:
        print("O aluno não foi encontrado na lista")

    print(f"Comparações realizadas na operação: {alunos_encontrados}")
    input("Digite Enter para voltar ao Menu Principal")
    limpar_tela()


def busca_direta(aluno):
    print("=== Busca Direta ===\n")

    aluno_encontrado = next(
        (a for a in lista_alunos if a.lower() == aluno.lower()),
        None
    )

    if aluno_encontrado:
        print(f"Aluno {aluno_encontrado} encontrado")
        input("Digite Enter para voltar ao menu principal")
        limpar_tela()

    else:
        print("Aluno não encontrado")
        print("Deseja tentar novamente?")
        print("Opção 1: Sim \nOpção 2: Não")

        try:
            resposta = int(input("> ").strip())
        except ValueError:
            print("Valor inserido não é válido, tente novamente...")
            input("Aperte Enter para tentar novamente")
            limpar_tela()
            return

        if resposta == 1:
            print("Tentando novamente...")
            time.sleep(1.5)
            limpar_tela()
            procurar_aluno()

        elif resposta == 2:
            print("Indo ao Menu Principal")
            time.sleep(1.5)
            limpar_tela()


def procurar_aluno():
    print("=== Procuradoria de Alunos ===")
    print("Você deseja buscar o aluno com qual tipo de busca?")
    print("Opção 1: Busca Binária (Recomendado se tiver muitos alunos)")
    print("Opção 2: Busca Sequencial")
    print("Opção 3: Busca Direta")

    try:
        resposta = int(input("> ").strip())
    except ValueError:
        print("Valor inserido não é válido, tente novamente...")
        input("Aperte Enter para tentar novamente")
        limpar_tela()
        return

    if resposta not in [1, 2, 3]:
        print("Opção digitada é inválida")
        input("Digite Enter para tentar novamente")
        limpar_tela()
        return

    print("Digite o nome do aluno que você deseja achar")
    nome_aluno = input("> ").strip().lower()

    if resposta == 1:
        print("Carregando Opção 1...")
        time.sleep(1.5)
        limpar_tela()
        busca_binaria(nome_aluno)

    elif resposta == 2:
        print("Carregando Opção 2...")
        time.sleep(1.5)
        limpar_tela()
        busca_sequencial(nome_aluno)

    elif resposta == 3:
        print("Carregando Opção 3...")
        time.sleep(1.5)
        limpar_tela()
        busca_direta(nome_aluno)


def excluir_aluno():
    print("=== Exclusão de Registro ===")
    print("Digite o nome do aluno que você deseja excluir")

    resposta = input("> ").strip().lower()

    aluno_encontrado = next(
        (aluno for aluno in lista_alunos if aluno.lower() == resposta),
        None
    )

    if aluno_encontrado:
        lista_alunos.remove(aluno_encontrado)
        print("Aluno excluído com sucesso!")
        input("Digite Enter para voltar ao menu inicial")
        limpar_tela()

    else:
        print("Aluno não encontrado, tente novamente")
        input("Digite Enter para tentar novamente")
        limpar_tela()


def listar_alunos():
    print("=== Listagem de Alunos ===\n")

    for i, aluno in enumerate(lista_alunos, start=1):
        print(f"Nome: {aluno}\nNº DE REGISTRO: {i}")

    print(f"Alunos totais: {len(lista_alunos)}")
    input("Aperte Enter para voltar ao menu")
    limpar_tela()


def cadastrar_aluno():
    print("=== Cadastro de alunos ===\n")
    print("Quantos alunos o senhor deseja cadastrar?")

    try:
        quantidade_alunos = int(input("> ").strip())

        if quantidade_alunos <= 0:
            print("Digite uma quantidade maior que zero.")
            return

    except ValueError:
        print("Quantidade inválida.")
        return

    for i in range(1, quantidade_alunos + 1):
        print(f"Digite o nome do {i}º aluno(a)")
        aluno = input("> ").strip()

        if not aluno:
            print("O nome não pode ficar vazio.")
            continue

        if any(a.lower() == aluno.lower() for a in lista_alunos):
            print("O aluno já está cadastrado, coloque um sobrenome se for outra pessoa.")

        else:
            print("Aluno cadastrado com sucesso")
            lista_alunos.append(aluno)

    input("Aperte Enter para ir ao menu")
    limpar_tela()


def main():
    while True:
        print("\n=== Instituição KodeForge ===\n")
        print("==> Opções")
        print("Opção 1: Cadastrar aluno")
        print("Opção 2: Listar Alunos")
        print("Opção 3: Ordenar Lista de Alunos")
        print("Opção 4: Procurar Aluno")
        print("Opção 5: Excluir aluno")
        print("Opção 6: Sair\n")

        print("Digite a opção que o senhor deseja escolher")

        try:
            resposta_usuario = int(input("> ").strip())

        except ValueError:
            print("O valor que você inseriu é inválido, tente novamente...")
            input("Aperte Enter para voltar ao menu")
            limpar_tela()
            continue

        if resposta_usuario == 1:
            print("Carregando Opção 1...")
            time.sleep(1.5)
            limpar_tela()
            cadastrar_aluno()

        elif resposta_usuario == 2:
            print("Carregando Opção 2...")
            time.sleep(1.5)
            limpar_tela()
            listar_alunos()

        elif resposta_usuario == 3:
            print("Carregando Opção 3...")
            time.sleep(1.5)
            limpar_tela()
            ordernar_lista()

        elif resposta_usuario == 4:
            print("Carregando Opção 4...")
            time.sleep(1.5)
            limpar_tela()
            procurar_aluno()

        elif resposta_usuario == 5:
            print("Carregando Opção 5...")
            time.sleep(1.5)
            limpar_tela()
            excluir_aluno()

        elif resposta_usuario == 6:
            print("Encerrando sistema...")
            limpar_tela()
            break

        else:
            print("Opção inválida, aperte Enter para tentar novamente")
            input("> ")
            limpar_tela()


main()
