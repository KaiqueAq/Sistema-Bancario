#1. Analise o código e identifique pontos que podem gerar erros, como:
#2. Leitura de arquivos (carregar_contas, salvar_contas)
#3. Entradas inválidas (int, float)
#4. Conta inexistente (KeyError)
#5. Divisão de saldo incorreta ou saldo insuficiente (ValueError)
#6. Adicione tratamentos com try, except, else e finally onde for necessário.
#7. Teste o programa simulando situações de erro.

from limpatela import limpatela

contas = {}

def salvar_contas():
    """Salva as contas no arquivo contas.txt"""
    try:
        with open("contas.txt", "w") as arquivo:
            for nome, saldo in contas.items():
                arquivo.write(f"{nome};{saldo}\n")

        print("Contas salvas com sucesso!")
    except Exception as e:
        print("Erro ao salvar as contas:", e)
    finally:
        print("Operação de salvamento finalizada.")
        input("Pressione Enter para continuar...")
        limpatela()


def carregar_contas():
    """Carrega as contas do arquivo contas.txt"""
    try:
        with open("contas.txt", "r") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue  # Skip empty lines
                try:
                    nome, saldo = linha.split(";")
                    contas[nome] = float(saldo)
                except ValueError:
                    print(f"Linha inválida ignorada: '{linha}'")
        print("Contas carregadas com sucesso!")
    except FileNotFoundError:
        print("Arquivo de contas não encontrado. Criando um novo arquivo...")
        salvar_contas()
    except Exception as e:
        print("Erro ao carregar as contas:", e)
     

def cadastrar_conta():
    try:
        nome = input("Digite o nome do cliente: ").strip()
        if nome in contas:
            print("Já existe uma conta com esse nome.")
        else:
            saldo = float(input("Digite o saldo inicial: "))
            contas[nome] = saldo
            print(f"Conta criada para {nome} com saldo R$ {saldo:.2f}")
    except ValueError:
        print("Saldo inválido.")
    finally:
        input("Pressione Enter para continuar...")
        limpatela()


def depositar():
    try:
        nome = input("Nome do cliente: ").strip()
        valor = float(input("Valor do depósito: "))
        contas[nome] += valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
    except KeyError:
        print("Conta não encontrada.")
    except ValueError:
        print("Valor inválido.")
    finally:
        input("Pressione Enter para continuar...")
        limpatela()


def sacar():
    try:
        nome = input("Nome do cliente: ").strip()
        valor = float(input("Valor do saque: "))
        if valor > contas[nome]:
            print("Saldo insuficiente!")
        else:
            contas[nome] -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
    except KeyError:
        print("Conta não encontrada.")
    except ValueError:
        print("Valor inválido.")
    finally:
        input("Pressione Enter para continuar...")
        limpatela()


def consultar_saldo():
    try:
        nome = input("Nome do cliente: ").strip()
        print(f"Saldo de {nome}: R$ {contas[nome]:.2f}")
    except KeyError:
        print("Conta não encontrada.")
    finally:
        input("Pressione Enter para continuar...")
        limpatela()
    



limpatela()
carregar_contas()
print("=== Sistema Bancário ===")

while True:
    print("\n--- MENU ---")
    print("1. Cadastrar conta")
    print("2. Depositar")
    print("3. Sacar")
    print("4. Consultar saldo")
    print("5. Salvar contas")
    print("6. Sair")
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida. Tente novamente.")
        input("Pressione Enter para continuar...")
        limpatela()
        continue

    if opcao == 1:
        limpatela()
        cadastrar_conta()
    elif opcao == 2:
        limpatela()
        depositar()
    elif opcao == 3:
        limpatela()
        sacar()
    elif opcao == 4:
        limpatela()
        consultar_saldo()
    elif opcao == 5:
        limpatela()
        salvar_contas()
    elif opcao == 6:
        limpatela()
        print("Encerrando o sistema...")
        salvar_contas()
        break
    else:
        limpatela()
        print("Opção inválida. Tente novamente.")
        input("Pressione Enter para continuar...")
        limpatela()


