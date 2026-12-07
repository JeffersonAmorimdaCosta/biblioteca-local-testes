"""Interface de terminal da Biblioteca Local."""

import argparse

from domain import Emprestimo, Livro
from repository import RepositorioSQLite
from service import Biblioteca


def criar_parser() -> argparse.ArgumentParser:
    """Cria o parser separado para permitir testes da interface."""
    parser = argparse.ArgumentParser(description="Biblioteca Local")
    parser.add_argument("--db", default="biblioteca.db")
    subcomandos = parser.add_subparsers(dest="acao", required=True)

    cadastro = subcomandos.add_parser("cadastrar", help="cadastra um livro")
    cadastro.add_argument("codigo")
    cadastro.add_argument("titulo")
    cadastro.add_argument("total", type=int)

    emprestimo = subcomandos.add_parser("emprestar", help="registra um empréstimo")
    emprestimo.add_argument("livro")
    emprestimo.add_argument("leitor")

    devolucao = subcomandos.add_parser("devolver", help="registra uma devolução")
    devolucao.add_argument("id", type=int)

    subcomandos.add_parser("livros", help="lista o catálogo")
    subcomandos.add_parser("emprestimos", help="lista o histórico")
    return parser


def main(argv=None) -> int:
    """Executa a CLI e retorna zero em caso de sucesso."""
    parser = criar_parser()
    args = parser.parse_args(argv)
    biblioteca = Biblioteca(RepositorioSQLite(args.db))
    try:
        if args.acao == "cadastrar":
            biblioteca.cadastrar(Livro(args.codigo, args.titulo, args.total))
            print("Livro cadastrado com sucesso.")
        elif args.acao == "emprestar":
            identificador = biblioteca.emprestar(Emprestimo(args.livro, args.leitor))
            print(f"Empréstimo registrado: {identificador}")
        elif args.acao == "devolver":
            biblioteca.devolver(args.id)
            print("Devolução registrada com sucesso.")
        else:
            dados = (
                biblioteca.listar_livros()
                if args.acao == "livros"
                else biblioteca.listar_emprestimos()
            )
            for registro in dados:
                print(" | ".join(f"{chave}: {valor}" for chave, valor in registro.items()))
            if not dados:
                print("Nenhum registro.")
    except ValueError as exc:
        parser.exit(1, f"Erro: {exc}\n")
    return 0


if __name__ == "__main__":
    main()
