"""Gerenciador de tarefas no terminal.

Usa:
- SQLite para guardar as tarefas;
- uma pilha para desfazer a última ação;
- uma fila para a ordem de atendimento das tarefas pendentes;
- insertion sort e busca binária feitos na mão.
"""

import banco
import estruturas
import ordenacao


def adicionar(conexao, historico, titulo, prioridade):
    id_novo = banco.inserir(conexao, titulo, prioridade)
    estruturas.empilhar(historico, ("adicionou", id_novo))
    return id_novo


def buscar(conexao, id_tarefa):
    tarefas = banco.listar(conexao)  # já vem ordenada por id
    posicao = ordenacao.busca_binaria(tarefas, id_tarefa)
    if posicao == -1:
        return None
    return tarefas[posicao]


def remover(conexao, historico, id_tarefa):
    tarefa = buscar(conexao, id_tarefa)
    if tarefa is None:
        return False
    banco.remover(conexao, id_tarefa)
    estruturas.empilhar(historico, ("removeu", tarefa))
    return True


def concluir(conexao, historico, id_tarefa):
    tarefa = buscar(conexao, id_tarefa)
    if tarefa is None:
        return False
    banco.marcar_concluida(conexao, id_tarefa, True)
    estruturas.empilhar(historico, ("concluiu", id_tarefa))
    return True


def desfazer(conexao, historico):
    """Desfaz a última ação usando a pilha. Devolve o nome da ação desfeita."""
    acao = estruturas.desempilhar(historico)
    if acao is None:
        return None
    tipo, dado = acao
    if tipo == "adicionou":
        banco.remover(conexao, dado)
    elif tipo == "removeu":
        banco.inserir_com_id(conexao, dado)
    elif tipo == "concluiu":
        banco.marcar_concluida(conexao, dado, False)
    return tipo


def fila_de_pendentes(conexao):
    """Monta a fila de pendentes: prioridade 1 primeiro, depois 2, e assim por diante."""
    pendentes = [t for t in banco.listar(conexao) if not t["concluida"]]
    ordenadas = ordenacao.insertion_sort(pendentes, "prioridade")
    fila = estruturas.criar_fila()
    for tarefa in ordenadas:
        estruturas.enfileirar(fila, tarefa)
    return fila


def mostrar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa.")
        return
    for t in tarefas:
        marca = "x" if t["concluida"] else " "
        print(f"[{marca}] #{t['id']} (prioridade {t['prioridade']}) {t['titulo']}")


def ler_inteiro(mensagem):
    while True:
        texto = input(mensagem)
        if texto.isdigit():
            return int(texto)
        print("Digite um número inteiro.")


def menu():
    conexao = banco.conectar()
    historico = estruturas.criar_pilha()

    while True:
        print("\n1 - Adicionar  2 - Listar  3 - Ordenar por prioridade  4 - Concluir")
        print("5 - Remover    6 - Desfazer  7 - Próxima pendente  0 - Sair")
        opcao = input("Opção: ")

        if opcao == "1":
            titulo = input("Título: ").strip()
            if titulo == "":
                print("O título não pode ficar vazio.")
                continue
            prioridade = ler_inteiro("Prioridade (1 = mais urgente): ")
            id_novo = adicionar(conexao, historico, titulo, prioridade)
            print(f"Tarefa #{id_novo} adicionada.")
        elif opcao == "2":
            mostrar(banco.listar(conexao))
        elif opcao == "3":
            mostrar(ordenacao.insertion_sort(banco.listar(conexao), "prioridade"))
        elif opcao == "4":
            id_tarefa = ler_inteiro("Id da tarefa: ")
            print("Concluída." if concluir(conexao, historico, id_tarefa) else "Tarefa não encontrada.")
        elif opcao == "5":
            id_tarefa = ler_inteiro("Id da tarefa: ")
            print("Removida." if remover(conexao, historico, id_tarefa) else "Tarefa não encontrada.")
        elif opcao == "6":
            acao = desfazer(conexao, historico)
            print(f"Desfeito: {acao}." if acao else "Nada para desfazer.")
        elif opcao == "7":
            fila = fila_de_pendentes(conexao)
            proxima = estruturas.desenfileirar(fila)
            if proxima is None:
                print("Nenhuma pendente.")
            else:
                print(f"Próxima: #{proxima['id']} {proxima['titulo']}")
        elif opcao == "0":
            conexao.close()
            print("Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
