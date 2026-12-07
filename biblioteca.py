"""API pública legada da Biblioteca Local.

Os imports são mantidos neste módulo para preservar compatibilidade com os
testes e exemplos existentes. A implementação está separada por camada.
"""

from domain import Emprestimo, Livro, verificar_disponibilidade
from repository import RepositorioSQLite
from service import Biblioteca

__all__ = [
    "Biblioteca",
    "Emprestimo",
    "Livro",
    "RepositorioSQLite",
    "verificar_disponibilidade",
]
