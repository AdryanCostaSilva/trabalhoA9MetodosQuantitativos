import math
from tabulate import tabulate

dados = []

def coletar_dados(coluna):
  with open("dataset-adult.csv") as f:
    next(f)
    for linha in f:
      partes = linha.strip().split(",")
      valor = int(partes[coluna])
      dados.append(valor)

def criar_tabela():
  dados.sort()

  valor_min = dados[0]
  valor_max = dados[-1]

  amplitude_total = valor_max - valor_min

  quantidade_classes = math.ceil(1 + 3.3 * math.log10(len(dados)))

  amplitude_classe = math.ceil(amplitude_total / quantidade_classes)

  intervalos = []
  fi = []

  inicio = valor_min

  for i in range(quantidade_classes):
    fim = inicio + amplitude_classe
    intervalos.append((inicio, fim))
    fi.append(0)
    inicio = fim

  for valor in dados:
    for i in range(quantidade_classes):
      if intervalos[i][0] <= valor < intervalos[i][1]:
        fi[i] +=1
        break

  xi = []

  for a, b in intervalos:
    xi.append((a + b) / 2)

  Fi = []
  soma = 0

  for i in fi:
    soma += i
    Fi.append(soma)

  indice_classe = list(range(1, quantidade_classes+1))

  tabela = zip(indice_classe, intervalos, fi, xi, Fi)

  print(tabulate(tabela, 
                 headers=["i", "intervalo", "fi", "Xi", "Fi"],
                 tablefmt="rounded_grid"))
  

def main():
  colunas = [0, 2, 4, 10, 11, 12]
  coluna = None

  while coluna not in colunas:
    coluna = int(input("Escolha uma coluna:\
    [0] Age\
    [2] Fnlwgt\
    [4] Education-num\
    [10] Capital-gain\
    [11] Capital-loss\
    [12] Hours-per-week\
    >>> "))

  coletar_dados(coluna)
  criar_tabela()

main()
  