from database import cursor, conexao, selecionarTudo, selecionarUm
from utils import limparAguardar
from transacoes import saque, deposito, transferencia
from admin import criarAdmin, painelAdmin
from auth import login, registro, telaBloqueado
from colorama import init, Fore, Back, Style
from argon2 import PasswordHasher
pH = PasswordHasher()

logo = (r"""                                                             
 ▄▄▄▄▄▄                        ▄▄        ▄▄▄▄▄▄   ▄▄▄    ▄▄▄                      ▄▄▄▄▄   
 ██▀▀▀▀██                      ██        ██▀▀▀▀█▄  ██▄  ▄██                      █▀▀▀▀██▄ 
 ██    ██   ▄█████▄  ██▄████▄  ██ ▄██▀   ██    ██   ██▄▄██             ██▄  ▄██        ██ 
 ███████    ▀ ▄▄▄██  ██▀   ██  ██▄██     ██████▀     ▀██▀               ██  ██       ▄█▀  
 ██    ██  ▄██▀▀▀██  ██    ██  ██▀██▄    ██           ██                ▀█▄▄█▀     ▄█▀    
 ██▄▄▄▄██  ██▄▄▄███  ██    ██  ██  ▀█▄   ██           ██                 ████    ▄██▄▄▄▄▄ 
 ▀▀▀▀▀▀▀    ▀▀▀▀ ▀▀  ▀▀    ▀▀  ▀▀   ▀▀▀  ▀▀           ▀▀                  ▀▀     ▀▀▀▀▀▀▀▀""")

def main():
    criarAdmin('Antes do programa iniciar, insira a senha do usuário administrador (essa senha não poderá ser alterada): ')

    while True:
        print(Fore.LIGHTGREEN_EX + logo + Style.RESET_ALL)

        op = input('\nEscolha uma opção para prosseguir:\n[1] Login\n[2] Registrar-se\n[3] Sair\n')
    
        if op == '1':
            limparAguardar(0)
            nome = input('Login\nInsira o seu nome: ')
            senha = input('Insira a sua senha: ')
            limparAguardar(0)
            status = selecionarUm('bloqueado','usuarios','nome',nome)
            if nome == 'admin':
                painelAdmin(nome,senha)
            elif status == False:
                login(nome,senha)
            elif status == True:
                telaBloqueado()
        elif op == '2':
            limparAguardar(0)
            nome = input('Registro\nInsira o seu nome: ')
            senha = input('Insira a sua senha: ')
            registro(nome,senha)
        elif op == '3':
            conexao.close()
            break
        else:
            print('Valor incorreto.')
            limparAguardar(3)

if __name__ == "__main__":
    main()
    