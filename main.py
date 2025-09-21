import random
from datetime import datetime, timedelta
from collections import deque




class Insumo:
    def __init__(self, nome, quantidade, validade):
        self.nome = nome
        self.quantidade = quantidade
        self.validade = validade

    def __repr__(self):
        return f"{self.nome} | {self.quantidade} un | Val: {self.validade.strftime('%d/%m/%Y')}"

def criar_consumos(n=10):
    nomes = ["Reagente A", "Reagente B", "Reagente C", "Luvas", "Seringas"]
    consumos = []
    for _ in range(n):
        nome = random.choice(nomes)
        quantidade = random.randint(1, 50)
        validade = datetime.now() + timedelta(days=random.randint(5, 365))
        consumos.append(Insumo(nome, quantidade, validade))
    return consumos

consumos_diarios = criar_consumos(10)



fila_consumos = deque()
for insumo in consumos_diarios:
    fila_consumos.append(insumo)

print("\n--- FILA (ordem cronológica) ---")
for item in fila_consumos:
    print(item)


pilha_consumos = []
for insumo in consumos_diarios:
    pilha_consumos.append(insumo)

print("\n--- PILHA (últimos primeiro) ---")
while pilha_consumos:
    print(pilha_consumos.pop())





def busca_sequencial(lista, chave):
    for i, item in enumerate(lista):
        if item.nome == chave:
            return i, item
    return -1, None


def busca_binaria(lista, chave):
    inicio, fim = 0, len(lista)-1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio].nome == chave:
            return meio, lista[meio]
        elif lista[meio].nome < chave:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, None

print("\n--- BUSCA ---")
lista_ordenada = sorted(consumos_diarios, key=lambda x: x.nome)
indice, achado = busca_sequencial(consumos_diarios, "Reagente A")
print("Sequencial:", achado)
indice, achado = busca_binaria(lista_ordenada, "Reagente A")
print("Binária:", achado)



def ordenar_merge(lista, chave=lambda x: x.quantidade):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = ordenar_merge(lista[:meio], chave)
    direita = ordenar_merge(lista[meio:], chave)
    return intercalar(esquerda, direita, chave)

def intercalar(esq, dir, chave):
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir):
        if chave(esq[i]) <= chave(dir[j]):
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado


def ordenar_quick(lista, chave=lambda x: x.quantidade):
    if len(lista) <= 1:
        return lista
    pivo = lista[0]
    menores = [x for x in lista[1:] if chave(x) <= chave(pivo)]
    maiores = [x for x in lista[1:] if chave(x) > chave(pivo)]
    return ordenar_quick(menores, chave) + [pivo] + ordenar_quick(maiores, chave)

print("\n--- ORDENAÇÃO POR QUANTIDADE (Merge Sort) ---")
for item in ordenar_merge(consumos_diarios, chave=lambda x: x.quantidade):
    print(item)

print("\n--- ORDENAÇÃO POR VALIDADE (Quick Sort) ---")
for item in ordenar_quick(consumos_diarios, chave=lambda x: x.validade):
    print(item)
