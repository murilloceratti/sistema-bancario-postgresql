from utils import limparAguardar
from colorama import init, Fore, Back, Style
from database import cursor, conexao, selecionarTudo, selecionarUm, pegarId
from logs import logAdmin
from transacoes import saque, deposito, transferencia
from argon2 import PasswordHasher
pH = PasswordHasher()

def criarAdmin(msg):
    usuarios = selecionarTudo("usuarios")

    if len(usuarios) > 0:
        for u in usuarios:
            if u[1] == 'admin': 
                print('Usuário administrador já criado.')
                limparAguardar(3)
                break
        else:
            senhaAdmin = input(msg)

            cursor.execute("""
                INSERT INTO usuarios(nome,senha)
                VALUES (%s,%s)
            """,('admin',pH.hash(senhaAdmin)))

            conexao.commit()

            limparAguardar(0)
    else:
        senhaAdmin = input(msg)

        cursor.execute("""
            INSERT INTO usuarios(nome,senha)
            VALUES (%s,%s)
        """,('admin',pH.hash(senhaAdmin)))

        cursor.execute("""
            UPDATE usuarios SET saldo = 999999999 WHERE nome = %s
        """,('admin',))

        conexao.commit()
        limparAguardar(0)

def listarUsuarios():
    usuarios = selecionarTudo('usuarios')

    for u in usuarios:
        print(f'ID: {u[0]} | NOME: {u[1]} | SALDO: R${u[3]} | BLOQUEADO: {u[4]}')


    idAdmin = pegarId('admin')
    logAdmin(idAdmin,'admin',idAdmin,'admin','listar usuários')
    input('Pressione ENTER para retornar.')
    limparAguardar(0)

def zerarTentativas(nome):
    tentativas = selecionarUm('tentativas_login','usuarios','nome',nome)
    status = selecionarUm('bloqueado','usuarios','nome',nome)

    if tentativas is not None:
        if status == True and tentativas > 3:
            msg = f'Nome: {nome} | Tentativas: {Fore.LIGHTRED_EX + str(tentativas) + Style.RESET_ALL} | Status: {Fore.LIGHTRED_EX + str(status) + Style.RESET_ALL}'
        elif status == True:
            msg = f'Nome: {nome} | Tentativas: {tentativas} | Status: {Fore.LIGHTRED_EX + str(status) + Style.RESET_ALL}'
        elif tentativas > 3:
            msg = f'Nome: {nome} | Tentativas: {Fore.LIGHTRED_EX + str(tentativas) + Style.RESET_ALL} | Status: {status}'
        else:
            msg = f'Nome: {nome} | Tentativas: {tentativas} | Status: {status}'

        print(msg)
        confirmar = input('Você deseja zerar a quantidade de tentativas desse usuário? (s/n): ').lower()


        if confirmar == 's':
            cursor.execute("UPDATE usuarios SET tentativas_login = %s WHERE nome = %s",(0,nome))
            conexao.commit()

            idAdmin = pegarId('admin')
            idUsuario = pegarId(nome)
            logAdmin(idAdmin,'admin',idUsuario,nome,'zerar tentativas de login')

            print('Tentativas zeradas com sucesso.')
            limparAguardar(3)
        else:
            print('Operação cancelada.')
            limparAguardar(3)
    else:
        print('Usuário inexistente.')
        limparAguardar(3)


def bloquearUsuario(nome):
    status = selecionarUm('bloqueado','usuarios','nome',nome)
    idAdmin = pegarId('admin')
    idUsuario = pegarId(nome)

    if status != None:
        if status == False:
            confirmar = input(f'Usuário: {nome}\nStatus: '+ Fore.LIGHTGREEN_EX + f'{status}' + Style.RESET_ALL + '\nDeseja bloquear esse usuário? (s/n): ')
            if confirmar == 's':
                cursor.execute("UPDATE usuarios SET bloqueado = %s WHERE nome = %s",(True,nome))
                conexao.commit()

                logAdmin(idAdmin,'admin',idUsuario,nome,'bloquear usuário')

                print('Usuário bloqueado com sucesso.')
                limparAguardar(3)
            else:
                print('Operação cancelada.')
                limparAguardar(3)
        elif status == True:
            confirmar = input(f'Usuário: {nome}\nStatus: '+ Fore.LIGHTRED_EX + f'{status}' + Style.RESET_ALL + '\nDeseja desbloquear esse usuário? (s/n): ')
            if confirmar == 's':
                cursor.execute("UPDATE usuarios SET bloqueado = %s WHERE nome = %s",(False,nome))
                conexao.commit()

                logAdmin(idAdmin,'admin',idUsuario,nome,'desbloquear usuário')
                print('Usuário desbloqueado com sucesso.')
                limparAguardar(3)
    else:
        print('Usuário inexistente.')
        limparAguardar(3)

def trocarSenha(nome):

    usuario = selecionarUm('nome','usuarios','nome',nome)

    if usuario is not None:
        idAdmin = pegarId('admin')
        idUsuario = pegarId(nome)

        senha = input('Insira a nova senha: ')
        senhaConfirm = input('Insira a senha novamente: ')

        while senha != senhaConfirm:
            limparAguardar(0)
            print('As senhas não correspondem, insira novamente.')
            senha = input('Insira a nova senha: ')
            senhaConfirm = input('Insira a senha novamente: ')

        senha = pH.hash(senha)
        cursor.execute("UPDATE usuarios SET senha = %s WHERE nome = %s",(senha,nome))    
        conexao.commit()

        logAdmin(idAdmin,'admin',idUsuario,nome,'trocar senha')
        print('Senha alterada com sucesso.')
        limparAguardar(3)
    else:
        print('Usuário não encontrado.')
        limparAguardar(3)


def painelAdmin(nome, senha):
    if nome == 'admin' and  pH.verify((selecionarUm('senha','usuarios','nome','admin')),senha):
        while True:
                cursor.execute("""
                    SELECT saldo FROM usuarios WHERE nome = %s
                """,('admin',))
                saldo = cursor.fetchone()[0]
                try:
                    op = input(Fore.LIGHTRED_EX + f'------| PAINEL ADMINISTRADOR |------\n' + Style.RESET_ALL + f'Saldo atual: R${saldo}\n\n[1] Saque\n[2] Depósito\n[3] Transferência\n[4] Funções Administrador\n[5] Sair\n')

                    if op == '1':
                        limparAguardar(0)
                        valor = float(input('Insira o valor do saque: '))
                        saque(nome,valor)
                    elif op == '2':
                        limparAguardar(0)
                        valor = float(input('Insira o valor do depósito: '))
                        deposito(nome,valor)
                    elif op == '3':
                        limparAguardar(0)
                        valor = float(input('Insira o valor da tranferência: '))
                        destinatario = input('Insira o nome do destinatário: ')
                        transferencia(nome,valor,destinatario)
                        limparAguardar(0)
                    elif op == '4':
                        limparAguardar(0)
                        while True:
                            opAdmin = input(Fore.LIGHTRED_EX + f'------| PAINEL ADMINISTRADOR / FUNÇÕES |------\n' + Style.RESET_ALL + '\n[1] Listar todos os usuários\n[2] Bloquear usuário\n[3] Zerar tentativas de login\n[4] Trocar senha\n[5] Sair\n')
                            if opAdmin == '1':
                                limparAguardar(0)
                                listarUsuarios()
                            elif opAdmin == '2':
                                limparAguardar(0)
                                print(Fore.LIGHTRED_EX + f'------| PAINEL ADMINISTRADOR / FUNÇÕES / BLOQUEAR USUÁRIO |------\n' + Style.RESET_ALL)
                                nome = input('Insira o nome do usuário que você deseja bloquear ou desbloquear: ')
                                bloquearUsuario(nome)
                            elif opAdmin == '3':
                                limparAguardar(0)
                                print(Fore.LIGHTRED_EX + f'------| PAINEL ADMINISTRADOR / FUNÇÕES / ZERAR TENTATIVAS DE LOGIN |------\n' + Style.RESET_ALL)
                                nome = input('Insira o nome do usuário que você deseja zerar as tentativas de login: ')
                                zerarTentativas(nome)
                            elif opAdmin == '4':
                                limparAguardar(0)
                                print(Fore.LIGHTRED_EX + f'------| PAINEL ADMINISTRADOR / FUNÇÕES / TROCAR SENHA |------\n' + Style.RESET_ALL)
                                nome = input('Insira o nome do usuário que você deseja trocar a senha: ')
                                trocarSenha(nome)
                            elif opAdmin == '5':
                                    limparAguardar(0)
                                    break
                            else:
                                print('Valor incorreto.')
                                limparAguardar(2)
                    elif op == '5':
                        limparAguardar(0)
                        continue
                    else:
                        print('Valor incorreto.')
                        limparAguardar(2)
                        continue
                except ValueError:
                    print('Erro\nO valor inserido está incorreto.')
                    limparAguardar(2)