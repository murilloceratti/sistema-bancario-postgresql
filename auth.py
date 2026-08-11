from utils import limparAguardar
from database import cursor, conexao, selecionarUm
from colorama import init, Fore, Back, Style
from usuario import painelLogin
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
pH = PasswordHasher()

def login(nome, senha):
    contagem = selecionarUm('tentativas_login','usuarios','nome',nome)
    usuarioSenha = selecionarUm('senha','usuarios','nome',nome)

    if contagem <= 3:
        if usuarioSenha is not None:
            try:
                if pH.verify(usuarioSenha, senha):
                    limparAguardar(0)
                    painelLogin(nome)
            except VerifyMismatchError:
                print('Senha incorreta')
                contagem += 1
                cursor.execute('UPDATE usuarios SET tentativas_login = %s WHERE nome = %s',(contagem,nome))
                conexao.commit()
                limparAguardar(3)
        else:
            print('Usuário não encontrado.')
            limparAguardar(3)
    else:
        cursor.execute("UPDATE usuarios SET bloqueado = %s WHERE nome = %s",(True,nome))
        conexao.commit()
        telaBloqueado()


def registro(nome, senha):
    cursor.execute("SELECT nome FROM usuarios WHERE nome = %s",(nome,))
    resultado = cursor.fetchone()

    if resultado is None:
        cursor.execute("INSERT INTO usuarios(nome,senha) VALUES(%s,%s)",(nome,pH.hash(senha)))
        conexao.commit()
        print('Registro realizado com sucesso.')
        limparAguardar(3)
    else:
        print('Usuário já cadastrado.')
        limparAguardar(3)

def telaBloqueado():
    print(Fore.RED + 'SUA CONTA ESTÁ BLOQUEADA, SOLICITE O DESBLOQUEIO.' + Style.RESET_ALL)
    conexao.close()
    exit()