import psycopg, time, os
from psycopg import sql
from colorama import init, Fore, Back, Style

from dotenv import load_dotenv

load_dotenv()

conexao = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id SERIAL PRIMARY KEY,
        nome VARCHAR(30) NOT NULL,
        senha VARCHAR(255) NOT NULL,
        saldo NUMERIC(10,2) DEFAULT 100.00,
        bloqueado BOOLEAN DEFAULT false,
        tentativas_login INTEGER DEFAULT 0
    )

""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS log_transacoes(
        idTransacao SERIAL PRIMARY KEY,
        tipo VARCHAR(30) NOT NULL,
        idRemetente INTEGER REFERENCES usuarios(id),
        remetente VARCHAR(30) NOT NULL,
        idDestinatario INTEGER REFERENCES usuarios(id),
        destinatario VARCHAR(30) NOT NULL,
        valor REAL NOT NULL,
        data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS log_admin(
        idAcao SERIAL PRIMARY KEY,
        idAdmin INTEGER REFERENCES usuarios(id),
        nomeAdmin VARCHAR(30) NOT NULL,
        idUsuario INTEGER REFERENCES usuarios(id),
        nomeUsuario VARCHAR(30) NOT NULL,
        acao VARCHAR(30) NOT NULL,
        data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

def pegarId(nome):
    cursor.execute("SELECT id FROM usuarios WHERE nome = %s",(nome,))

    resultado = cursor.fetchone()

    if resultado is not None:
        return resultado[0]

    return None

def selecionarTudo(a):
    cursor.execute(sql.SQL("SELECT * FROM {}").format(sql.Identifier(a)))
    return cursor.fetchall()


def selecionarUm(a,b,c,d):
    cursor.execute(sql.SQL("SELECT {} FROM {} WHERE {} = %s").format(
        sql.Identifier(a),
        sql.Identifier(b),
        sql.Identifier(c),
        ), (d,)
    )

    resultado = cursor.fetchone()

    if resultado != None:
        return resultado[0]
    else:
        print('Erro.\nInformação não encontrada.')
        time.sleep(3)
        os.system('cls')

conexao.commit()


if not conexao.closed:
    print(Fore.LIGHTGREEN_EX + '● PostgreSQL: CONECTADO' + Style.RESET_ALL)
else:
    print(Fore.LIGHTRED_EX + '● PostgreSQL: DESCONECTADO' + Style.RESET_ALL)