"""Interface de terminal, sem dependências externas."""
import argparse
from biblioteca import Biblioteca, Livro, Emprestimo, RepositorioSQLite


def main():
    p = argparse.ArgumentParser(description='Biblioteca Local')
    p.add_argument('--db', default='biblioteca.db')
    sub = p.add_subparsers(dest='acao', required=True)
    cad = sub.add_parser('cadastrar'); cad.add_argument('codigo'); cad.add_argument('titulo'); cad.add_argument('total', type=int)
    emp = sub.add_parser('emprestar'); emp.add_argument('livro'); emp.add_argument('leitor')
    dev = sub.add_parser('devolver'); dev.add_argument('id', type=int)
    sub.add_parser('livros'); sub.add_parser('emprestimos')
    a = p.parse_args()
    b = Biblioteca(RepositorioSQLite(a.db))
    try:
        if a.acao == 'cadastrar':
            b.cadastrar(Livro(a.codigo, a.titulo, a.total)); print('Livro cadastrado com sucesso.')
        elif a.acao == 'emprestar':
            print(f'Empréstimo registrado: {b.emprestar(Emprestimo(a.livro, a.leitor))}')
        elif a.acao == 'devolver':
            b.devolver(a.id); print('Devolução registrada com sucesso.')
        else:
            dados = b.listar_livros() if a.acao == 'livros' else b.listar_emprestimos()
            for registro in dados:
                print(' | '.join(f'{k}: {v}' for k, v in registro.items()))
            if not dados:
                print('Nenhum registro.')
    except ValueError as exc:
        p.exit(1, f'Erro: {exc}\n')


if __name__ == '__main__':
    main()
