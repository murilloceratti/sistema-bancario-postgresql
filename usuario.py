from utils import limparAguardar
from colorama import init, Fore, Back, Style
from database import cursor
from transacoes import saque, deposito, transferencia
from argon2 import PasswordHasher
pH = PasswordHasher()

def painelLogin(nome):
    while True:
        cursor.execute("""
            SELECT saldo FROM usuarios WHERE nome = %s
        """,(nome,))
        saldo = cursor.fetchone()[0]
        try:
            op = input(Fore.LIGHTBLUE_EX + f'------| PAINEL LOGIN |------\n' + Style.RESET_ALL + f'Saldo atual: R${saldo}\n\n[1] Saque\n[2] Depósito\n[3] Transferência\n[4] Sair\n')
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
                break
        except ValueError:
            print('Erro\nO valor inserido está incorreto.')
            limparAguardar(2)
