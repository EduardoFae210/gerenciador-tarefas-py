# Gerenciador de tarefas (Python + SQLite)

Gerenciador de tarefas no terminal, feito para praticar o conteúdo de Lógica de Programação, Estrutura de Dados I e Banco de Dados I da graduação em Ciência da Computação (UPF).

## O que ele faz

- Adiciona, lista, conclui e remove tarefas, salvas num banco **SQLite**.
- **Desfazer** a última ação com uma **pilha**.
- Mostra a próxima tarefa pendente com uma **fila** montada por prioridade.
- Ordena por prioridade com **insertion sort** e busca tarefas por id com **busca binária**, as duas implementadas sem usar funções prontas.
- **Testes automatizados** com `unittest`.

## Como rodar

Precisa só do Python 3 (o `sqlite3` já vem com ele).

```bash
python tarefas.py          # abre o menu
python -m unittest -v      # roda os testes
```

## Estrutura

| Arquivo | O que tem |
| --- | --- |
| `tarefas.py` | menu e regras (adicionar, remover, concluir, desfazer, fila) |
| `estruturas.py` | pilha e fila com listas |
| `ordenacao.py` | insertion sort e busca binária |
| `banco.py` | criação da tabela e consultas SQL |
| `test_tarefas.py` | testes |

## Sobre o desenvolvimento

Projeto desenvolvido com assistência de IA (Claude), a partir do conteúdo que estudei na graduação.
