"""Ordenação e busca implementadas na mão (sem usar sort())."""


def insertion_sort(tarefas, chave):
    """Ordena uma lista de tarefas (dicionários) pela chave informada.

    Devolve uma lista nova; a original não muda.
    """
    lista = list(tarefas)
    for i in range(1, len(lista)):
        atual = lista[i]
        j = i - 1
        while j >= 0 and lista[j][chave] > atual[chave]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = atual
    return lista


def busca_binaria(tarefas, id_procurado):
    """Procura uma tarefa pelo id numa lista ordenada por id.

    Devolve a posição na lista ou -1 se não achar.
    """
    inicio = 0
    fim = len(tarefas) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if tarefas[meio]["id"] == id_procurado:
            return meio
        if tarefas[meio]["id"] < id_procurado:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1
