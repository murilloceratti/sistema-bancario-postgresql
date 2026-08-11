import os, time

def limparAguardar(segundos):
    time.sleep(segundos)
    os.system('cls' if os.name == 'nt' else 'clear')