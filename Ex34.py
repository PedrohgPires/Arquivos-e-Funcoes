#Declaração de variaveis 
dir: str = ''
arq: str = ''
valor: int = 0

#Inicio
import os
def main():
      contador: int = 0
      result: int = 0
      global valor
      pasta = '/tmp/exercicios'
      os.makedirs(pasta, exist_ok=True)
      os.chmod(pasta, 0o744)
      valor = int(input("Digite um valor de 1 a 10:"))
      for contador in range(1,11,1):
        result = mult(valor, contador)
        grava(contador, result)


def mult(vlr, tab):
    res = vlr * tab
    return res

def grava(c, rslt):
    global dir
    global arq

    dir = ('/tmp/exercicios/')
    arq = ('ex34.txt')

    file: str = ''
    tipo: str = ''
    enc: str = ''
    linha: str = ''
    linha = str(rslt) + "\n"

    file = dir + arq
    if os.path.exists(dir) and os.path.isdir(dir):
        tipo = 'w'
        if os.path.exists(file) and c > 1:
            tipo = 'a'
        enc = 'utf-8'
        with open(file, tipo, encoding=enc) as f:
            f.write(linha)
if __name__ == '__main__':
    main()

#Fim