# Biblioteca Local

Projeto acadêmico de testes de software. Aplicação de terminal em Python e SQLite.

## Executar

Requer Python 3.10 ou superior. Os comandos abaixo usam `python3`; em ambientes que disponibilizam o alias `python`, ele pode ser substituído.

Execute os comandos a partir desta pasta:

```bash
python3 app.py --help
python3 app.py --db biblioteca.db cadastrar L1 "Algoritmos" 1
python3 app.py --db biblioteca.db emprestar L1 FICT-01
python3 app.py --db biblioteca.db emprestar L1 FICT-02  # deve falhar
python3 app.py --db biblioteca.db devolver 1
python3 app.py --db biblioteca.db livros
python3 app.py --db biblioteca.db emprestimos
```

O banco `biblioteca.db` é criado automaticamente. Use `--db outro.db` antes do subcomando para escolher outro arquivo. Os exemplos assumem um banco novo; em um banco existente use o ID retornado pelo empréstimo. Os identificadores FICT são fictícios.

## Testes

```bash
python3 -m unittest discover -s tests -v
```

A suíte cobre regras unitárias, persistência e integração com a CLI. Os testes de integração usam bancos temporários isolados.

Para verificar estilo e lint, instale as ferramentas de desenvolvimento e execute:

```bash
python3 -m pip install -r requirements-dev.txt
ruff check .
```

## Estrutura

- `domain.py`: entidades e regras de domínio.
- `repository.py`: persistência SQLite.
- `service.py`: regras de negócio e coordenação das operações.
- `biblioteca.py`: fachada de compatibilidade para imports antigos.
- `app.py`: interface de linha de comando.
- `tests/`: suíte automatizada.
- `diagrama.dot` e `diagrama.png`: modelagem UML.
- `evidencias/`: registros e imagens de execução.

O workflow em `.github/workflows/ci.yml` executa lint e testes automaticamente no GitHub Actions.
