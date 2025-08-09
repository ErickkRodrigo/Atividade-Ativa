import time

""" inicio do objetivo de criar um menu para um café salvando o arquivo em um .txt"""

# ===== FUNCIONÁRIOS =====
"""função para cadastrar funcionarios e criar um menu para eles"""
def cadastrar_funcionarios():
    nome = input("Digite o nome do funcionário: ").strip()
    cpf = input("Digite o CPF do funcionário: ").strip()

    linha = f"{nome}|{cpf}\n"
    with open("funcionarios.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)

    print(" Funcionário cadastrado com sucesso!\n")

""" função para listar os funcionarios"""
def listar_funcionarios():
    try:
        with open("funcionarios.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.readlines()
            if not conteudo:
                print(" Nenhum funcionário cadastrado ainda.\n")
            else:
                print("\n=== Funcionários cadastrados ===")
                for linha in conteudo:
                    nome, cpf = linha.strip().split("|")
                    print(f"Nome: {nome} | CPF: {cpf}")
                print()
    except FileNotFoundError:
        print(" Nenhum funcionário cadastrado ainda.\n")

"""menu de funcionarios"""
def menu_funcionarios():
    while True:
        print("\n==== Menu de Funcionários ====")
        print("1. Cadastrar funcionário")
        print("2. Listar funcionários")
        print("3. Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_funcionarios()
        elif opcao == "2":
            listar_funcionarios()
        elif opcao == "3":
            break
        else:
            print("Opção inválida!\n")


# ===== PRODUTOS =====
"""função para cadastro de produtos"""
def cadastrar_produtos():
    nome = input("Digite o nome do produto: ").strip()
    quantidade = int(input("Digite a quantidade de entrada desse produto: ").strip())
    setor = input("Digite o nome do setor de entrada: ").strip()

    linha = f"{nome}|{quantidade}|{setor}\n"
    with open("produtos.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)
    print(" Produto cadastrado com sucesso!\n")

"""função para listar os produtos"""
def listar_produtos():
    try:
        with open("produtos.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.readlines()
            if not conteudo:
                print(" Nenhum produto cadastrado ainda.\n")
            else:
                print("\n=== Produtos cadastrados ===")
                for idx, linha in enumerate(conteudo, 1):
                    nome, quantidade, setor = linha.strip().split("|")
                    print(f"{idx}. Nome: {nome} | Quantidade: {quantidade} | Setor: {setor}")
                print()
            return conteudo
    except FileNotFoundError:
        print(" Nenhum produto cadastrado ainda.\n")
        return []


def saida_produto():
    nome_saida = input("Digite o nome do produto para saída: ").strip()
    qtd_saida = int(input("Digite a quantidade a ser retirada: ").strip())

    try:
        with open("produtos.txt", "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

        encontrado = False
        novas_linhas = []

        for linha in linhas:
            nome, quantidade, setor = linha.strip().split("|")
            quantidade = int(quantidade)

            if nome.lower() == nome_saida.lower():
                encontrado = True
                if qtd_saida > quantidade:
                    print(f" Estoque insuficiente! Apenas {quantidade} unidades disponíveis.")
                    return
                else:
                    quantidade -= qtd_saida
                    print(f" Saída registrada. Estoque atual de {nome}: {quantidade} unidades.")
            novas_linhas.append(f"{nome}|{quantidade}|{setor}\n")

        if not encontrado:
            print(" Produto não encontrado!")
            return

        with open("produtos.txt", "w", encoding="utf-8") as arquivo:
            arquivo.writelines(novas_linhas)

    except FileNotFoundError:
        print(" Nenhum produto cadastrado ainda.\n")

"""função para excluir um produto"""
def excluir_produto():
    produtos = listar_produtos()
    if not produtos:
        return

    escolha = input("Digite o número do produto que deseja excluir: ").strip()
    if not escolha.isdigit():
        print(" Entrada inválida. Digite um número.")
        return

    indice = int(escolha) - 1
    if indice < 0 or indice >= len(produtos):
        print(" Número fora do intervalo.")
        return

    try:
        with open("produtos.txt", "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

        del linhas[indice]

        with open("produtos.txt", "w", encoding="utf-8") as arquivo:
            arquivo.writelines(linhas)

        print(" Produto excluído com sucesso!\n")
    except Exception as e:
        print(f" Ocorreu um erro ao excluir o produto: {e}")

""" submenu de produtos"""
def menu_produtos():
    while True:
        print("\n=== Menu de Produtos ===")
        print("1. Cadastrar produto")
        print("2. Listar produtos")
        print("3. Saída de produto")
        print("4. Excluir produto")
        print("5. Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produtos()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            saida_produto()
        elif opcao == "4":
            excluir_produto()
        elif opcao == "5":
            break
        else:
            print("Opção inválida!\n")


# ======== CLIENTES ========
"""função para cadastrar clientes"""
def cadastrar_cliente():
    nome = input("Digite o nome do cliente: ").strip()
    promocao_personalizada = input("Digite a promoção personalizada do cliente: ").strip()
    pontos = input("Digite a quantidade de pontos que o cliente possui: ").strip()

    linha = f"{nome}|{promocao_personalizada}|{pontos}\n"
    with open("clientes.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)
    print(" Cliente cadastrado com sucesso!\n")

"""função para listar clientes"""
def listar_clientes():
    try:
        with open("clientes.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.readlines()
            if not conteudo:
                print(" Nenhum cliente cadastrado ainda.\n")
            else:
                print("\n=== Clientes cadastrados ===")
                for linha in conteudo:
                    nome, promocao, pontos = linha.strip().split("|")
                    print(f"Nome: {nome} | Promoção: {promocao} | Pontos: {pontos}")
                print()
    except FileNotFoundError:
        print(" Nenhum cliente cadastrado ainda!\n")

"""submenu de clientes"""
def menu_clientes():
    while True:
        print("\n==== Menu de Clientes ====")
        print("1. Cadastrar cliente")
        print("2. Listar clientes")
        print("3. Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            break
        else:
            print("Opção inválida!\n")


# ======== CARDÁPIO ========
""" função para a criação do cardapio"""
def cadastrar_item_cardapio():
    nome = input("Digite o nome do item: ").strip()
    valor = input("Digite o valor do produto: ").strip()
    promocao = input("Digite a promoção do produto: ").strip()

    linha = f"{nome}|{valor}|{promocao}\n"
    with open("cardapio.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)
    print(" Item cadastrado com sucesso!\n")

"""função para listar o cardapio"""
def listar_cardapio():
    try:
        with open("cardapio.txt", "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.readlines()
            if not conteudo:
                print(" Nenhum item cadastrado ainda.\n")
            else:
                print("\n=== Itens do Cardápio ===")
                for linha in conteudo:
                    nome, valor, promocao = linha.strip().split("|")
                    print(f"Nome: {nome} | Valor: R$ {valor} | Promoção: {promocao}")
                print()
    except FileNotFoundError:
        print(" Nenhum item cadastrado ainda.\n")

""" submenu do cardapio"""
def menu_cardapio():
    while True:
        print("\n=== Menu do Cardápio ===")
        print("1. Cadastrar item")
        print("2. Listar itens")
        print("3. Voltar ao menu principal")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_item_cardapio()
        elif opcao == "2":
            listar_cardapio()
        elif opcao == "3":
            break
        else:
            print("Opção inválida!\n")


# ======== ALERTA 12 MINUTOS ========
""" função para o alerta de 12 minutos relativo ao atendimento máximo para cada cliente"""
def alerta():
    while True:
        print("\n Tempo máximo de atendimento a cliente vencendo!")
        time.sleep(12 * 60)


# ======== MENU PRINCIPAL ========
""" função para o menu principal"""
def menu_principal():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Funcionários")
        print("2. Produtos")
        print("3. Clientes")
        print("4. Cardápio")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            menu_funcionarios()
        elif opcao == "2":
            menu_produtos()
        elif opcao == "3":
            menu_clientes()
        elif opcao == "4":
            menu_cardapio()
        elif opcao == "5":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida!\n")


# ======== INÍCIO DO SISTEMA ========
""" função para iniciar o sistema"""
if __name__ == "__main__":
    menu_principal()