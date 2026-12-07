# Biblioteca Local
Projeto acadêmico de análise de requisitos e testes de software. Aplicação de terminal em Python e SQLite.

## Executar
Requer Python 3.10 ou superior (validado em Python 3.13.5). Em um terminal na pasta do projeto:

```bash
python app.py --help
python app.py cadastrar L1 "Algoritmos" 1
python app.py emprestar L1 FICT-01
python app.py emprestar L1 FICT-02  # deve falhar: não há exemplares
python app.py devolver 1
python app.py livros
python app.py emprestimos
```
O banco `biblioteca.db` é criado automaticamente. Use `--db outro.db` antes do subcomando para escolher outro arquivo. Os exemplos assumem um banco novo; em um banco existente use o ID retornado pelo empréstimo. Os identificadores FICT são fictícios.

## Testes
```bash
python -m unittest discover -s tests -v
```
São 6 testes unitários e 5 de integração, estes com bancos temporários isolados.

## Estrutura
- `biblioteca.py`: domínio, persistência e regras de negócio.
- `app.py`: interface de linha de comando.
- `tests/`: suíte automatizada.
- `diagrama.dot` e `diagrama.png`: modelagem UML.
- `evidencias/`: registros e imagens de execução.
