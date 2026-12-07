import unittest
from biblioteca import Livro, Emprestimo, verificar_disponibilidade


class TestUnitarios(unittest.TestCase):
    def test_U01_livro_valido(self):
        self.assertIsNone(Livro('L1', 'Algoritmos', 2).validar())

    def test_U02_titulo_vazio(self):
        with self.assertRaisesRegex(ValueError, 'obrigatórios'):
            Livro('L1', ' ', 2).validar()

    def test_U02b_codigo_vazio(self):
        with self.assertRaisesRegex(ValueError, 'obrigatórios'):
            Livro(' ', 'Algoritmos', 2).validar()

    def test_U03_quantidade_zero(self):
        with self.assertRaisesRegex(ValueError, 'inteiro positivo'):
            Livro('L1', 'Algoritmos', 0).validar()

    def test_U04_leitor_vazio(self):
        with self.assertRaisesRegex(ValueError, 'obrigatórios'):
            Emprestimo('L1', ' ').validar()

    def test_U04b_livro_vazio(self):
        with self.assertRaisesRegex(ValueError, 'obrigatórios'):
            Emprestimo(' ', 'FICT-01').validar()

    def test_U05_disponivel(self):
        self.assertIsNone(verificar_disponibilidade(1))

    def test_U06_indisponivel(self):
        with self.assertRaisesRegex(ValueError, 'Não há exemplares'):
            verificar_disponibilidade(0)

    def test_U07_disponibilidade_nao_inteira(self):
        with self.assertRaisesRegex(ValueError, 'inteiro'):
            verificar_disponibilidade(1.5)
