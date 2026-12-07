"""Sistema local de empréstimos de biblioteca."""
from dataclasses import dataclass
from datetime import date
import sqlite3
from contextlib import closing


@dataclass(frozen=True)
class Livro:
    codigo: str
    titulo: str
    total: int

    def validar(self):
        if not self.codigo.strip() or not self.titulo.strip():
            raise ValueError('Código e título são obrigatórios.')
        if type(self.total) is not int or self.total <= 0:
            raise ValueError('Quantidade deve ser um inteiro positivo.')


@dataclass(frozen=True)
class Emprestimo:
    livro: str
    leitor: str

    def validar(self):
        if not self.livro.strip() or not self.leitor.strip():
            raise ValueError('Livro e identificador do leitor são obrigatórios.')


def verificar_disponibilidade(disponiveis):
    if disponiveis <= 0:
        raise ValueError('Não há exemplares disponíveis.')


class RepositorioSQLite:
    def __init__(self, caminho):
        self.caminho = caminho
        with closing(self.conectar()) as c, c:
            c.executescript('''
                CREATE TABLE IF NOT EXISTS livros (
                    codigo TEXT PRIMARY KEY, titulo TEXT NOT NULL,
                    total INTEGER NOT NULL CHECK(total > 0));
                CREATE TABLE IF NOT EXISTS emprestimos (
                    id INTEGER PRIMARY KEY, livro TEXT NOT NULL REFERENCES livros(codigo),
                    leitor TEXT NOT NULL, retirada TEXT NOT NULL, devolucao TEXT);
            ''')

    def conectar(self):
        c = sqlite3.connect(self.caminho)
        c.row_factory = sqlite3.Row
        c.execute('PRAGMA foreign_keys = ON')
        return c


class Biblioteca:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def cadastrar(self, livro):
        livro.validar()
        with closing(self.repositorio.conectar()) as c, c:
            try:
                c.execute('INSERT INTO livros VALUES (?, ?, ?)',
                          (livro.codigo, livro.titulo, livro.total))
            except sqlite3.IntegrityError as exc:
                raise ValueError('Código de livro já cadastrado.') from exc

    def emprestar(self, emprestimo):
        emprestimo.validar()
        with closing(self.repositorio.conectar()) as c, c:
            c.execute('BEGIN IMMEDIATE')
            livro = c.execute('SELECT total FROM livros WHERE codigo = ?',
                              (emprestimo.livro,)).fetchone()
            if livro is None:
                raise ValueError('Livro não encontrado.')
            ativos = c.execute('SELECT COUNT(*) FROM emprestimos WHERE livro = ? AND devolucao IS NULL',
                               (emprestimo.livro,)).fetchone()[0]
            verificar_disponibilidade(livro["total"] - ativos)
            return c.execute('INSERT INTO emprestimos(livro, leitor, retirada) VALUES (?, ?, ?)',
                             (emprestimo.livro, emprestimo.leitor, date.today().isoformat())).lastrowid

    def devolver(self, identificador):
        with closing(self.repositorio.conectar()) as c, c:
            resultado = c.execute('UPDATE emprestimos SET devolucao = ? WHERE id = ? AND devolucao IS NULL',
                                  (date.today().isoformat(), identificador))
            if resultado.rowcount != 1:
                raise ValueError('Empréstimo inexistente ou já devolvido.')

    def listar_livros(self):
        with closing(self.repositorio.conectar()) as c:
            return [dict(r) for r in c.execute('''SELECT l.codigo, l.titulo, l.total,
                l.total - (SELECT COUNT(*) FROM emprestimos e WHERE e.livro = l.codigo
                AND e.devolucao IS NULL) AS disponiveis FROM livros l ORDER BY l.codigo''')]

    def listar_emprestimos(self):
        with closing(self.repositorio.conectar()) as c:
            return [dict(r) for r in c.execute('SELECT * FROM emprestimos ORDER BY id')]
