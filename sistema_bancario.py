# Lista global para armazenar usuários
usuarios = []


#Depositar e Sacar


def registro():
    nome = input("Escolha um nome de usuário: ")
    if any(u == nome for u, _ in usuarios):
        print("Esse nome já está sendo utilizado.")
        return
    senha = input("Escolha uma senha para seu login: ")
    usuarios.append((nome, senha))
    print("Usuário registrado com sucesso!")


def login():
    while True:
        LUsuario = input("Por favor, digite seu nome de usuário: ")
        LSenha = input("Digite sua senha: ")

        for l, s in usuarios:
            if LUsuario == l and LSenha == s:
                Menu1(LUsuario)
                return
        print("Usuário ou senha incorretos. Tente novamente.")


def depositar(saldo):
    Fdepositar = int(input("Escolha um valor para depositar: "))
    if Fdepositar > 0:
        saldo += Fdepositar
        print(f"Depósito de R$ {Fdepositar} realizado. Saldo atual: R$ {saldo}")
    else:
        print("Valor indisponível para depósito")
    return saldo


def sacar(saldo):
    Fsacar = int(input("Escolha um valor para ser sacado: "))
    saldo_final_sacado = saldo - Fsacar

    if Fsacar < 0:
        print("Valor inválido para saque")
        return saldo

    if saldo_final_sacado < 0:
        print(f"Você não possui esse valor, valor disponível na conta: R$ {saldo}")
        return saldo

    if Fsacar > 500:
        print("O saldo excedeu o limite de R$ 500 após o saque")
        return saldo

    saldo = saldo_final_sacado
    print(f"Saque de R$ {Fsacar} realizado. Saldo atual: R$ {saldo}")
    return saldo


#Tela de Deposito

def Menu1(LUsuario):
    saldo = 0
    while True:
        menu = int(input(f"""
+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=
Usuário: {LUsuario}   Saldo: R$ {saldo}
Escolha uma função que deseja utilizar do nosso banco:
1) Sacar
2) Depositar
3) Sair
+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=
"""))
        if menu == 1:
            saldo = sacar(saldo)
        elif menu == 2:
            saldo = depositar(saldo)
        elif menu == 3:
            break
        else:
            print("Opção inválida, tente novamente.")
    return saldo


def Menu2():
    while True:
                Tela_Inicial = int(input(f"""
+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=
Tela Inicial
1) Login
2) Registro
3) Sair
                                         
Escolha uma Função: 
+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=
"""))
                if Tela_Inicial == 1:
                    login()
                if Tela_Inicial == 2:
                    registro()
                if Tela_Inicial == 3:
                    break


Menu2()