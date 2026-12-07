import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from biblioteca import Biblioteca, RepositorioSQLite, Livro, Emprestimo


class TestIntegracao(unittest.TestCase):
    def setUp(self):
        pasta = TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.db = Path(pasta.name) / 'teste.db'
        self.b = Biblioteca(RepositorioSQLite(self.db))
        self.b.cadastrar(Livro('L1', 'Algoritmos', 1))

    def test_I01_cadastro_persistente(self):
        outro = Biblioteca(RepositorioSQLite(self.db))
        self.assertEqual(outro.listar_livros(), [dict(codigo='L1', titulo='Algoritmos', total=1, disponiveis=1)])

    def test_I02_emprestimo_e_devolucao(self):
        id_ = self.b.emprestar(Emprestimo('L1', 'FICT-01'))
        self.assertEqual(self.b.listar_livros()[0]['disponiveis'], 0)
        self.b.devolver(id_)
        self.assertEqual(self.b.listar_livros()[0]['disponiveis'], 1)
        self.assertIsNotNone(self.b.listar_emprestimos()[0]['devolucao'])

    def test_I03_bloqueio_sem_exemplares(self):
        self.b.emprestar(Emprestimo('L1', 'FICT-01'))
        with self.assertRaisesRegex(ValueError, 'Não há exemplares'):
            self.b.emprestar(Emprestimo('L1', 'FICT-02'))
        self.assertEqual(len(self.b.listar_emprestimos()), 1)
        self.assertEqual(self.b.listar_livros()[0]['disponiveis'], 0)

    def test_I04_devolucao_duplicada(self):
        id_ = self.b.emprestar(Emprestimo('L1', 'FICT-01'))
        self.b.devolver(id_)
        with self.assertRaisesRegex(ValueError, 'já devolvido'):
            self.b.devolver(id_)
        self.assertEqual(self.b.listar_livros()[0]['disponiveis'], 1)

    def test_I05_codigo_duplicado(self):
        with self.assertRaisesRegex(ValueError, 'já cadastrado'):
            self.b.cadastrar(Livro('L1', 'Outro título', 2))
        self.assertEqual(len(self.b.listar_livros()), 1)
        self.assertEqual(self.b.listar_livros()[0]['titulo'], 'Algoritmos')
