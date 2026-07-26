"""
Regra de ocupação pelo professor-base.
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


class RegraProfessorBase(RegraConflito):
    """
    Bloqueia uma posição já ocupada pelo professor-base
    da turma.
    """

    nome = "Professor-base"
    prioridade = 20

    def avaliar(
        self,
        professor: str,
        resultado: ResultadoPosicao,
    ) -> ResultadoRegra:

        turma = resultado.turma
        dia = resultado.dia
        aula = resultado.aula

        professor_base = self.contexto.professor_base(
            turma=turma,
            dia=dia,
            aula=aula,
        )

        if professor_base is None or professor_base == professor:
            return ResultadoRegra(
                bloqueado=False,
            )

        return ResultadoRegra(
            bloqueado=True,
            motivo=MotivoBloqueio.PROFESSOR_BASE,
            descricao=(
                f"A posição de {turma}, {dia}, "
                f"{aula}ª aula, está ocupada pelo "
                f"professor-base {professor_base}."
            ),
            prioridade=self.prioridade,
        )
