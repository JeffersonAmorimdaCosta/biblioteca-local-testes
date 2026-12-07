"""Persistência SQLite da Biblioteca Local."""

from contextlib import closing
import sqlite3
from pathlib import Path
from typing import Union


DatabasePath = Union[str, Path]


class RepositorioSQLite:
    """Cria conexões SQLite com as restrições do modelo ativadas."""

    def __init__(self, caminho: DatabasePath):
        self.caminho = caminho
        with closing(self.conectar()) as conexao, conexao:
            conexao.executescript(
                """
                CREATE TABLE IF NOT EXISTS livros (
                    codigo TEXT PRIMARY KEY,
                    titulo TEXT NOT NULL,
                    total INTEGER NOT NULL CHECK(total > 0)
                );
                CREATE TABLE IF NOT EXISTS emprestimos (
                    id INTEGER PRIMARY KEY,
                    livro TEXT NOT NULL REFERENCES livros(codigo),
                    leitor TEXT NOT NULL,
                    retirada TEXT NOT NULL,
                    devolucao TEXT
                );
                CREATE INDEX IF NOT EXISTS idx_emprestimos_livro_ativos
                    ON emprestimos(livro, devolucao);
                """
            )

    def conectar(self) -> sqlite3.Connection:
        """Abre uma conexão independente com chaves estrangeiras ativas."""
        conexao = sqlite3.connect(self.caminho)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        return conexao
