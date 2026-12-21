"""Acesso ao banco SQLite: as tarefas ficam salvas no arquivo tarefas.db."""

import sqlite3


def conectar(caminho="tarefas.db"):
    conexao = sqlite3.connect(caminho)
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS tarefas (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo     TEXT    NOT NULL,
            prioridade INTEGER NOT NULL,
            concluida  INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conexao.commit()
    return conexao


def linha_para_tarefa(linha):
    return {
        "id": linha[0],
        "titulo": linha[1],
        "prioridade": linha[2],
        "concluida": bool(linha[3]),
    }


def inserir(conexao, titulo, prioridade):
    cursor = conexao.execute(
        "INSERT INTO tarefas (titulo, prioridade) VALUES (?, ?)",
        (titulo, prioridade),
    )
    conexao.commit()
    return cursor.lastrowid


def inserir_com_id(conexao, tarefa):
    """Usado pelo desfazer: devolve ao banco uma tarefa que foi removida."""
    conexao.execute(
        "INSERT INTO tarefas (id, titulo, prioridade, concluida) VALUES (?, ?, ?, ?)",
        (tarefa["id"], tarefa["titulo"], tarefa["prioridade"], int(tarefa["concluida"])),
    )
    conexao.commit()


def listar(conexao):
    linhas = conexao.execute(
        "SELECT id, titulo, prioridade, concluida FROM tarefas ORDER BY id"
    ).fetchall()
    return [linha_para_tarefa(linha) for linha in linhas]


def remover(conexao, id_tarefa):
    conexao.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    conexao.commit()


def marcar_concluida(conexao, id_tarefa, concluida=True):
    conexao.execute(
        "UPDATE tarefas SET concluida = ? WHERE id = ?",
        (int(concluida), id_tarefa),
    )
    conexao.commit()
