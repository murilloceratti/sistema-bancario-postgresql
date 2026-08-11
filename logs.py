from database import cursor, conexao

def logAdmin(idAdmin,nomeAdmin,idUsuario,nomeUsuario,acao):
    cursor.execute("INSERT INTO log_admin(idAdmin,nomeAdmin,idUsuario,nomeUsuario,acao) VALUES(%s,%s,%s,%s,%s)",(idAdmin,nomeAdmin,idUsuario,nomeUsuario,acao))
    conexao.commit()

def logTransacao(tipo, idRemetente, remetente, idDestinatario, destinatario, valor):
    cursor.execute("INSERT INTO log_transacoes(tipo, idRemetente, remetente, idDestinatario, destinatario, valor) VALUES(%s,%s,%s,%s,%s,%s)",(tipo,idRemetente,remetente,idDestinatario,destinatario,valor))
    conexao.commit()