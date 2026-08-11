from utils import limparAguardar
from database import cursor, conexao, selecionarUm, pegarId
from logs import logTransacao

def deposito(nome, valor):
    if valor > 0:
        cursor.execute("""
            SELECT saldo 
            FROM usuarios 
            WHERE nome = %s
        """,(nome,))

        saldo = cursor.fetchone()[0]
        saldo += valor

        cursor.execute("""
            UPDATE usuarios
            SET saldo = %s
            WHERE nome = %s
        """, (saldo,nome))
        conexao.commit()

        idDeposito = pegarId(nome)

        logTransacao('depósito',idDeposito,nome,idDeposito,nome,valor)
        print(f'Depósito no valor de R${valor} realizado com sucesso.')
        limparAguardar(3)
    else:
        print('Você não pode sacar um valor menor que 0.')
        limparAguardar(3)

def saque(nome,valor):

    saldo = selecionarUm('saldo','usuarios','nome',nome)

    if valor > 0:
        if saldo >= valor:
            novoSaldo = saldo-valor
            cursor.execute("""
                UPDATE usuarios 
                SET saldo = %s
                WHERE nome = %s
            """, (novoSaldo,nome)) 
            conexao.commit()

            idSaque = pegarId(nome)

            logTransacao('saque',idSaque,nome,idSaque,nome,valor)
            print(f'Saque no valor de R${valor} realizado com sucesso.')
            limparAguardar(3)
        else:
            print('Saldo insuficiente')
            limparAguardar(3)
    else:
        print('Você não pode sacar um valor menor que 0.')
        limparAguardar(3)

def transferencia(nome,valor,destinatario):
    saldo = selecionarUm('saldo','usuarios','nome',nome)
    saldoDestinatario = selecionarUm('saldo','usuarios','nome',destinatario)

    if saldoDestinatario is not None:
        if valor > 0:
            if saldo >= valor:

                cursor.execute("UPDATE usuarios SET saldo = %s WHERE nome = %s",(saldoDestinatario+valor,destinatario))
                cursor.execute("UPDATE usuarios SET saldo = %s WHERE nome = %s",(saldo-valor,nome))
                conexao.commit()

                idRemetente = pegarId(nome)
                idDestinatario = pegarId(destinatario)

                logTransacao('transferência',idRemetente,nome,idDestinatario,destinatario,valor)

                print(f'\nTransferência realizada com sucesso.\nDestinatário: {destinatario}\nValor: R${valor}')
                limparAguardar(3)
            else:
                print('Saldo insuficiente.')
                limparAguardar(3)
        else:
            print('O valor da transferência deve ser maior que 0.')
            limparAguardar(3)
    else:
        print('Destinatário não encontrado.')
        limparAguardar(3)
