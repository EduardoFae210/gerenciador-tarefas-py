"""Pilha e fila feitas com listas do Python."""


# ---------- Pilha (último a entrar, primeiro a sair) ----------

def criar_pilha():
    return []


def empilhar(pilha, item):
    pilha.append(item)


def desempilhar(pilha):
    if pilha_vazia(pilha):
        return None
    return pilha.pop()


def pilha_vazia(pilha):
    return len(pilha) == 0


# ---------- Fila (primeiro a entrar, primeiro a sair) ----------

def criar_fila():
    return []


def enfileirar(fila, item):
    fila.append(item)


def desenfileirar(fila):
    if fila_vazia(fila):
        return None
    return fila.pop(0)


def fila_vazia(fila):
    return len(fila) == 0
