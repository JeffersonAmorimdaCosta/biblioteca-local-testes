"""Entidades e regras de domínio da Biblioteca Local."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Livro:
    """Livro do catálogo e quantidade total de exemplares."""

    codigo: str
    titulo: str
    total: int

    def validar(self) -> None:
        """Valida os dados mínimos necessários para cadastrar um livro."""
        if not isinstance(self.codigo, str) or not self.codigo.strip():
            raise ValueError("Código e título são obrigatórios.")
        if not isinstance(self.titulo, str) or not self.titulo.strip():
            raise ValueError("Código e título são obrigatórios.")
        if type(self.total) is not int or self.total <= 0:
            raise ValueError("Quantidade deve ser um inteiro positivo.")


@dataclass(frozen=True)
class Emprestimo:
    """Solicitação de empréstimo de um livro para um leitor."""

    livro: str
    leitor: str

    def validar(self) -> None:
        """Valida os identificadores usados no empréstimo."""
        if not isinstance(self.livro, str) or not self.livro.strip():
            raise ValueError("Livro e identificador do leitor são obrigatórios.")
        if not isinstance(self.leitor, str) or not self.leitor.strip():
            raise ValueError("Livro e identificador do leitor são obrigatórios.")


def verificar_disponibilidade(disponiveis: int) -> None:
    """Impede um empréstimo quando não há exemplar disponível."""
    if type(disponiveis) is not int:
        raise ValueError("Disponibilidade deve ser um inteiro.")
    if disponiveis <= 0:
        raise ValueError("Não há exemplares disponíveis.")
