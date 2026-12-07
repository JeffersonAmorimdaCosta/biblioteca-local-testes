"""Serviços de negócio da Biblioteca Local."""

from datetime import date
from typing import Callable, List, Dict, Any
import sqlite3

from domain import Emprestimo, Livro, verificar_disponibilidade
from repository import RepositorioSQLite


class Biblioteca:
    """Coordena validações, regras de empréstimo e persistência."""

    def __init__(
        self,
        repositorio: RepositorioSQLite,
        hoje: Callable[[], date] = date.today,
    ):
        self.repositorio = repositorio
        self.hoje = hoje

    def cadastrar(self, livro: Livro) -> None:
        """Cadastra um livro, rejeitando códigos repetidos."""
        livro.validar()
        with self.repositorio.conectar() as conexao:
            try:
                conexao.execute(
                    "INSERT INTO livros(codigo, titulo, total) VALUES (?, ?, ?)",
                    (livro.codigo.strip(), livro.titulo.strip(), livro.total),
                )
            except sqlite3.IntegrityError as exc:
                raise ValueError("Código de livro já cadastrado.") from exc

    def emprestar(self, emprestimo: Emprestimo) -> int:
        """Registra um empréstimo e retorna seu identificador."""
        emprestimo.validar()
        with self.repositorio.conectar() as conexao:
            conexao.execute("BEGIN IMMEDIATE")
            livro = conexao.execute(
                "SELECT total FROM livros WHERE codigo = ?",
                (emprestimo.livro.strip(),),
            ).fetchone()
            if livro is None:
                raise ValueError("Livro não encontrado.")
            ativos = conexao.execute(
                """
                SELECT COUNT(*) FROM emprestimos
                WHERE livro = ? AND devolucao IS NULL
                """,
                (emprestimo.livro.strip(),),
            ).fetchone()[0]
            verificar_disponibilidade(livro["total"] - ativos)
            resultado = conexao.execute(
                """
                INSERT INTO emprestimos(livro, leitor, retirada)
                VALUES (?, ?, ?)
                """,
                (
                    emprestimo.livro.strip(),
                    emprestimo.leitor.strip(),
                    self.hoje().isoformat(),
                ),
            )
            return int(resultado.lastrowid)

    def devolver(self, identificador: int) -> None:
        """Registra a devolução uma única vez."""
        if type(identificador) is not int or identificador <= 0:
            raise ValueError("ID do empréstimo deve ser um inteiro positivo.")
        with self.repositorio.conectar() as conexao:
            resultado = conexao.execute(
                """
                UPDATE emprestimos
                SET devolucao = ?
                WHERE id = ? AND devolucao IS NULL
                """,
                (self.hoje().isoformat(), identificador),
            )
            if resultado.rowcount != 1:
                raise ValueError("Empréstimo inexistente ou já devolvido.")

    def listar_livros(self) -> List[Dict[str, Any]]:
        """Lista o catálogo com a disponibilidade calculada."""
        with self.repositorio.conectar() as conexao:
            return [
                dict(registro)
                for registro in conexao.execute(
                    """
                    SELECT l.codigo, l.titulo, l.total,
                        l.total - (
                            SELECT COUNT(*) FROM emprestimos e
                            WHERE e.livro = l.codigo AND e.devolucao IS NULL
                        ) AS disponiveis
                    FROM livros l ORDER BY l.codigo
                    """
                )
            ]

    def listar_emprestimos(self) -> List[Dict[str, Any]]:
        """Lista o histórico de empréstimos em ordem de criação."""
        with self.repositorio.conectar() as conexao:
            return [
                dict(registro)
                for registro in conexao.execute(
                    "SELECT * FROM emprestimos ORDER BY id"
                )
            ]
