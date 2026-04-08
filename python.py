pecas = []
caixas = []
caixa_atual = []

def validar_peca(peso, cor, comprimento):
    if 95 <= peso <= 105 and cor.lower() in ["azul", "verde"] and 10 <= comprimento <= 20:
        return True
    return False

def cadastrar_peca():
    try:
        peso = float(input("Peso (g): "))
        cor = input("Cor (Azul/Verde): ")
        comprimento = float(input("Comprimento (cm): "))

        aprovado = validar_peca(peso, cor, comprimento)

        peca = {
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento,
            "status": "Aprovada" if aprovado else "Reprovada"
        }

        pecas.append(peca)

        if aprovado:
            caixa_atual.append(peca)

            if len(caixa_atual) == 10:
                caixas.append(caixa_atual.copy())
                caixa_atual.clear()
                print("📦 Caixa fechada com 10 peças!")

        print(f"Peça {'APROVADA' if aprovado else 'REPROVADA'}")

    except:
        print("Erro ao cadastrar peça!")

def listar_pecas():
    for i, p in enumerate(pecas):
        print(f"{i} - {p}")

def remover_peca():
    listar_pecas()
    try:
        indice = int(input("Digite o índice da peça: "))
        pecas.pop(indice)
        print("Peça removida!")
    except:
        print("Erro ao remover!")

def listar_caixas():
    for i, caixa in enumerate(caixas):
        print(f"\n📦 Caixa {i+1} - {len(caixa)} peças")

def relatorio():
    aprovadas = sum(1 for p in pecas if p["status"] == "Aprovada")
    reprovadas = sum(1 for p in pecas if p["status"] == "Reprovada")

    print("\n📊 RELATÓRIO FINAL")
    print(f"Total de peças: {len(pecas)}")
    print(f"Aprovadas: {aprovadas}")
    print(f"Reprovadas: {reprovadas}")
    print(f"Caixas fechadas: {len(caixas)}")

def menu():
    while True:
        print("\n--- SISTEMA DE QUALIDADE ---")
        print("1 - Cadastrar peça")
        print("2 - Listar peças")
        print("3 - Remover peça")
        print("4 - Listar caixas")
        print("5 - Relatório")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas()
        elif opcao == "5":
            relatorio()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")

menu()
