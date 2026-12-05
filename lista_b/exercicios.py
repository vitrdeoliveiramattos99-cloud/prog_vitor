"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    """Uma unica passagem completa da esquerda para a direita, trocando
    vizinhos fora de ordem. Devolve uma copia; nao altera a entrada."""
    copia = lista.copy()
    for i in range(len(copia) - 1):
        if copia[i] > copia[i + 1]:
            copia[i], copia[i + 1] = copia[i + 1], copia[i]
    return copia


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
    copia = lista.copy()
    n = len(copia)
    comparacoes = 0
    trocas = 0

    for fim in range(n - 1, 0, -1):
        trocou = False
        for i in range(fim):
            comparacoes += 1
            if copia[i] > copia[i + 1]:
                copia[i], copia[i + 1] = copia[i + 1], copia[i]
                trocas += 1
                trocou = True
        if not trocou:
            break

    return (copia, comparacoes, trocas)


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
    copia = lista.copy()
    n = len(copia)
    comparacoes = 0
    trocas = 0

    for i in range(n - 1):
        indice_menor = i
        for j in range(i + 1, n):
            comparacoes += 1
            if copia[j] < copia[indice_menor]:
                indice_menor = j

        if indice_menor != i:
            copia[i], copia[indice_menor] = copia[indice_menor], copia[i]
            trocas += 1

    return (copia, comparacoes, trocas)


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    copia = lista.copy()
    n = len(copia)

    for i in range(1, n):
        atual = copia[i]
        j = i - 1
        while j >= 0 and copia[j] > atual:
            copia[j + 1] = copia[j]
            j = j - 1
        copia[j + 1] = atual

    return copia


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    copia = lista.copy()

    if len(lista) <= 1:
        return copia.copy()

    pivo = copia[len(lista) // 2]
    menores = []
    iguais = []
    maiores = []
    for i in copia:
        if i < pivo:
            menores.append(i)
        elif i > pivo:
            maiores.append(i)
        else:
            iguais.append(i)

    return quicksort(menores) + iguais + quicksort(maiores)

# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    """True se a sequencia for igual de tras para frente. Maiusculas e
    espacos contam."""
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False
        esquerda = esquerda + 1
        direita = direita - 1

    return True


def par_que_soma(lista, alvo):
    """Lista JA ORDENADA. Dois indices distintos cuja soma e alvo, ou
    (-1, -1). Use dois indices, sem laco dentro de laco."""
    esquerda = 0
    direita = len(lista) -1

    while esquerda < direita:
        soma = lista[esquerda] + lista[direita]
        if soma == alvo:
            return esquerda, direita
        elif soma < alvo:
            esquerda = esquerda + 1
        else:
            direita = direita - 1

    return -1, -1


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    copia = lista.copy()

    if len(copia) == 0:
        return copia
    
    resultado = [lista[0]]

    for i in range(1, len(copia)):
        if copia[i] != resultado[-1]:
            resultado.append(lista [i])
    return resultado



def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    n = len(lista)
    soma = sum(lista[:k])
    maior = soma

    for fim in range(k, n):
        soma = soma + lista[fim] - lista[fim - k]

        if soma > maior:
            maior = soma

    return maior




def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    n = len(lista)
    soma = sum(lista[:k])
    quant = 0

    if soma > limite:
        quant = quant + 1

    for fim in range(k, n):
        soma = soma + lista[fim] - lista[fim - k]

        if soma > limite:
            quant = quant + 1

    return quant


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    frequencias = {}

    for valor in lista:
        if valor in frequencias:
            frequencias[valor] = frequencias[valor] + 1
        else:
            frequencias[valor] = 1

    return frequencias


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    frequencias = conta_frequencias(lista)

    melhor = lista[0]
    for valor in lista:
        if frequencias[valor] > frequencias[melhor]:
            melhor = valor

    return melhor


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    frequencias = {}
    for valor in lista:
        if valor in frequencias:
            frequencias[valor] += 1
        else:
            frequencias[valor] = 1
            
    for valor in lista:
        if frequencias[valor] == 1:
            return valor
            
    return None
