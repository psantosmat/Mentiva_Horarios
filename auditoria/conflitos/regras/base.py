"""
Infraestrutura base para as regras do motor de conflitos.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from auditoria.contexto import ContextoAuditoria

from ..modelos import (
    MotivoBloqueio,
    ResultadoPosicao,
)


@dataclass(slots=True)
class ResultadoRegra:
    """
    Resultado produzido por uma regra de conflito.
    """

    bloqueado: bool

    motivo: MotivoBloqueio | None = None

    descricao: str | None = None

    prioridade: int = 0


class RegraConflito(ABC):
    """
    Classe base de todas as regras do motor de conflitos.
    """

    nome: str = ""

    prioridade: int = 0

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:

        self.contexto = contexto

    @abstractmethod
    def avaliar(
        self,
        professor: str,
        resultado: ResultadoPosicao,
    ) -> ResultadoRegra:
        """
        Avalia uma posição da matriz.

        Retorna um ResultadoRegra indicando se a posição
        deve ser bloqueada e qual o motivo.
        """
        raise NotImplementedError
