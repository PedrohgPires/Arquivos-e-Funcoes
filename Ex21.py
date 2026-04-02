#Declaração de variaveis 
dir: str = ''
arq: str = ''
nome: str = ''
N1: float = 0
N2: float = 0
N3: float = 0
N4: float = 0
valorMedia: float = 0

#Inicio
import os
def main():
      global nome, N1,N2,N3,N4,valorMedia
      contador: int = 0
      pasta = '/tmp/exercicios'
      os.makedirs(pasta, exist_ok=True)
      os.chmod(pasta, 0o744)
      for contador in range(1,6,1):
        entrada()


def entrada():
    global nome, N1,N2,N3,N4,valorMedia
    nome = str(input("Digite o nome:"))
    N1 = float(input("Digite a primeira nota:"))
    N2 = float(input("Digite a segunda nota:"))
    N3 = float(input("Digite a terceira nota:"))
    N4 = float(input("Digite a quarta nota:"))
    valorMedia = med(N1, N2, N3, N4)
    cadastro(nome, N1,N2,N3,N4,valorMedia)

def med(n1, n2, n3, n4):
    Media: float = 0
    Media = (n1+n2+n3+n4)/4
    return Media

def cadastro(Nome,Nota1,Nota2,Nota3,Nota4,Mediana):
    global dir,arq
    linha: str = ''
    dir = ('/tmp/exercicios/')
    arq = ('ex21.txt')
    linha =  Nome + ";" + str(Nota1) + ";" + str(Nota2) + ";" + str(Nota3) + ";" + str(Nota4) + ";" + str(Mediana) + "\n"
    escreveArq(dir,arq,linha)

def escreveArq(caminho, arquivo, linha_arq):
    file: str = ''
    tipo: str = ''
    enc: str = ''
    file = caminho + arquivo
    if os.path.exists(caminho) and os.path.isdir(caminho):
        if os.path.exists(file):
            tipo = 'a'
        else:
            tipo = 'w'
    enc = 'utf-8'
    with open(file, tipo, encoding=enc) as f:
        f.write(linha_arq)


if __name__ == '__main__':
    main()

#Fim