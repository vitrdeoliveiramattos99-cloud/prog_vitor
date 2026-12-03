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
<<<<<<< HEAD
    copia = lista.copy()
    for i in range(len(copia) - 1):
        if copia[i] > copia[i + 1]:
            copia[i], copia[i + 1] = copia[i + 1], copia[i]
    return copia
=======
    for i in range(n - 1):
        if lista[i] > lista[i + 1]:
            lista[i], lista[i + 1] = lista[i + 1], lista[i]

    return lista
>>>>>>> 648de7f221f8abb79c1081a4eb4bdae9ccd5cbd2


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
<<<<<<< HEAD
    copia = lista.copy()
    n = len(copia)
    comparacoes = 0
    trocas = 0

    for passada in range(n - 1):
        trocou = False
        for i in range(n - 1 - passada):
            comparacoes += 1
            if copia[i] > copia[i + 1]:
                copia[i], copia[i + 1] = copia[i + 1], copia[i]
=======
    comparacoes = 0
    trocas = 0
    for fim in range(N - 1, 0, -1):
        trocou = False
        for i in range(fim - 1):
            comparacoes += 1
            if lista[i] > lista[i + 1]:
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
>>>>>>> 648de7f221f8abb79c1081a4eb4bdae9ccd5cbd2
                trocas += 1
                trocou = True
        if not trocou:
            break
<<<<<<< HEAD

    return (copia, comparacoes, trocas)
=======
    return lista, comparacoes, trocas
>>>>>>> 648de7f221f8abb79c1081a4eb4bdae9ccd5cbd2


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
<<<<<<< HEAD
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
=======
    comparacoes = 0
    trocas = 0
    for i in range(n - 1):
        menor = inicio
        for i in range(inicio + 1, N):
            comparacoes += 1
            if lista[i] < lista[menor]:
                menor = i
        if menor != inicio:
            lista[inicio], lista[menor] = lista[menor], lista[inicio]
            trocas += 1
    return lista, comparacoes, trocas
>>>>>>> 648de7f221f8abb79c1081a4eb4bdae9ccd5cbd2


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    copia = lista.copy()
    n = len(copia)

    for i in range(n - 1):
        atual = lista[i]
        j = i - 1
        while j >= 0 and copia[j] > atual:
            copia[j + 1] = copia 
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
    direita = direita -1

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
        else
            direita = direita - 1

    return -1, -1


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    pass


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    pass


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    pass


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    pass


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    pass


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    pass
