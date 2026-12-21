"""Testes automatizados. Rodar com: python -m unittest -v"""

import unittest

import banco
import estruturas
import ordenacao
import tarefas


class TestEstruturas(unittest.TestCase):
    def test_pilha_tira_o_ultimo(self):
        pilha = estruturas.criar_pilha()
        estruturas.empilhar(pilha, 1)
        estruturas.empilhar(pilha, 2)
        self.assertEqual(estruturas.desempilhar(pilha), 2)
        self.assertEqual(estruturas.desempilhar(pilha), 1)
        self.assertIsNone(estruturas.desempilhar(pilha))

    def test_fila_tira_o_primeiro(self):
        fila = estruturas.criar_fila()
        estruturas.enfileirar(fila, "a")
        estruturas.enfileirar(fila, "b")
        self.assertEqual(estruturas.desenfileirar(fila), "a")
        self.assertEqual(estruturas.desenfileirar(fila), "b")
        self.assertIsNone(estruturas.desenfileirar(fila))


class TestOrdenacao(unittest.TestCase):
    def test_insertion_sort_por_prioridade(self):
        lista = [{"id": 1, "prioridade": 3}, {"id": 2, "prioridade": 1}, {"id": 3, "prioridade": 2}]
        ordenada = ordenacao.insertion_sort(lista, "prioridade")
        self.assertEqual([t["prioridade"] for t in ordenada], [1, 2, 3])
        self.assertEqual(lista[0]["prioridade"], 3)  # a original não muda

    def test_busca_binaria(self):
        lista = [{"id": 2}, {"id": 5}, {"id": 9}]
        self.assertEqual(ordenacao.busca_binaria(lista, 9), 2)
        self.assertEqual(ordenacao.busca_binaria(lista, 4), -1)


class TestTarefas(unittest.TestCase):
    def setUp(self):
        self.conexao = banco.conectar(":memory:")  # banco temporário, só na memória
        self.historico = estruturas.criar_pilha()

    def tearDown(self):
        self.conexao.close()

    def test_desfazer_remocao(self):
        id_tarefa = tarefas.adicionar(self.conexao, self.historico, "Estudar SQL", 2)
        tarefas.remover(self.conexao, self.historico, id_tarefa)
        self.assertIsNone(tarefas.buscar(self.conexao, id_tarefa))
        tarefas.desfazer(self.conexao, self.historico)
        self.assertEqual(tarefas.buscar(self.conexao, id_tarefa)["titulo"], "Estudar SQL")

    def test_desfazer_conclusao(self):
        id_tarefa = tarefas.adicionar(self.conexao, self.historico, "Entregar trabalho", 1)
        tarefas.concluir(self.conexao, self.historico, id_tarefa)
        tarefas.desfazer(self.conexao, self.historico)
        self.assertFalse(tarefas.buscar(self.conexao, id_tarefa)["concluida"])

    def test_fila_respeita_prioridade(self):
        tarefas.adicionar(self.conexao, self.historico, "Baixa", 3)
        tarefas.adicionar(self.conexao, self.historico, "Urgente", 1)
        fila = tarefas.fila_de_pendentes(self.conexao)
        self.assertEqual(estruturas.desenfileirar(fila)["titulo"], "Urgente")


if __name__ == "__main__":
    unittest.main()
