import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app.py"


class TestCLI(unittest.TestCase):
    def executar(self, *args):
        return subprocess.run(
            [sys.executable, str(APP), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )

    def test_fluxo_principal(self):
        with TemporaryDirectory() as pasta:
            db = str(Path(pasta) / "cli.db")
            cadastro = self.executar("--db", db, "cadastrar", "L1", "Algoritmos", "1")
            self.assertEqual(cadastro.returncode, 0)
            self.assertIn("Livro cadastrado", cadastro.stdout)

            emprestimo = self.executar("--db", db, "emprestar", "L1", "FICT-01")
            self.assertEqual(emprestimo.returncode, 0)
            self.assertIn("Empréstimo registrado: 1", emprestimo.stdout)

            bloqueio = self.executar("--db", db, "emprestar", "L1", "FICT-02")
            self.assertNotEqual(bloqueio.returncode, 0)
            self.assertIn("Não há exemplares", bloqueio.stderr)

            devolucao = self.executar("--db", db, "devolver", "1")
            self.assertEqual(devolucao.returncode, 0)

            livros = self.executar("--db", db, "livros")
            self.assertIn("disponiveis: 1", livros.stdout)

    def test_listagem_vazia(self):
        with TemporaryDirectory() as pasta:
            db = str(Path(pasta) / "vazia.db")
            resultado = self.executar("--db", db, "livros")
            self.assertEqual(resultado.returncode, 0)
            self.assertIn("Nenhum registro", resultado.stdout)


if __name__ == "__main__":
    unittest.main()
