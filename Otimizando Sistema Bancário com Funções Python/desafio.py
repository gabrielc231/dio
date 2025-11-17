menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[c] Criar conta
[u] Criar usuário
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = [{}]
contas = [{}]

def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques
    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato = f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        return saldo, extrato, numero_saques

    else:
        print("Operação falhou! O valor informado é inválido.")

def deposito(saldo, valor, extrato, /):
    if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            return  saldo, extrato

    else:
        print("Operação falhou! O valor informado é inválido.")

def efetuar_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(nome, data_nascimento, cpf, endereco):
    existente = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            existente = True
            break
    if not existente:
        usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})
        print(f"Usuário {nome} criado com sucesso!")

def criar_conta(agencia, cpf ): # cpf é referente ao usuário
    numero_da_conta = str(len(contas)+1).zfill(4)
    contas.append({"numero_da_conta": numero_da_conta, "agencia": agencia, "cpf": cpf})
    print(f"Conta {numero_da_conta} criada com sucesso!")



while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = deposito(saldo, valor, extrato)
        print(extrato)
        
    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = saque(saldo=saldo, valor=valor, extrato=extrato, limite=limite, numero_saques=numero_saques, limite_saques=LIMITE_SAQUES)
        print(extrato)

    elif opcao == "e":
        efetuar_extrato(saldo, extrato=extrato)

    elif opcao == "u":
        nome = input("Nome completo: ")
        data_nascimento = input("Data de nascimento (dd-mm-aaaa): ")
        cpf = input("CPF (somente números): ")
        endereco = input("Endereço (logradouro, número - bairro - cidade/sigla estado): ")
        criar_usuario(nome, data_nascimento, cpf, endereco)
    
    elif opcao == "c":
        agencia = input("Informe a agencia do banco: ")
        cpf = input("Informe o CPF do usuário: ")
        criar_conta(agencia, cpf)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")