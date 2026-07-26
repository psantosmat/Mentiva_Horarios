"""
Regra de choque de horários.
"""

from __future__ import annotations

from ..modelos import (
    MotivoBloqueio,
    ResultadoPosicao,
)
from .base import (
    RegraConflito,
    ResultadoRegra,
)


class RegraChoque(RegraConflito):
    """
    Bloqueia posições onde o professor já está
    ministrando aula em outra turma.
    """

    nome = "Choque de Turmas"
    prioridade = 30

    def avaliar(
        self,
        professor: str,
        resultado: ResultadoPosicao,
    ) -> ResultadoRegra:

        turma = resultado.turma
        dia = resultado.dia
        aula = resultado.aula

        turma_choque = self.contexto.grade_atual.turma_do_professor(
            professor=professor,
            dia=dia,
            aula=aula,
            ignorar_turma=turma,
        )

        if turma_choque is None:
            return ResultadoRegra(
                bloqueado=False,
            )

        return ResultadoRegra(
            bloqueado=True,
            motivo=MotivoBloqueio.CHOQUE_DE_TURMAS,
            descricao=(f"{professor} já possui aula na turma " f"{turma_choque}."),
            prioridade=self.prioridade,
        )
