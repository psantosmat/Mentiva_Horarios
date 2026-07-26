"""
Regra de máximo diário de aulas.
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


class RegraMaximoDiario(RegraConflito):
    """
    Bloqueia posições que ultrapassariam o limite
    diário de aulas do professor.
    """

    nome = "Máximo diário"
    prioridade = 40

    def avaliar(
        self,
        professor: str,
        resultado: ResultadoPosicao,
    ) -> ResultadoRegra:

        turma = resultado.turma
        dia = resultado.dia
        aula = resultado.aula

        limite = self.contexto.maximo_aulas_dia(professor)

        total_no_dia = self.contexto.grade_atual.aulas_do_professor_no_dia(
            professor=professor,
            dia=dia,
        )

        professor_atual = self.contexto.grade_atual.professor_na_posicao(
            turma=turma,
            dia=dia,
            aula=aula,
        )

        # Ao analisar uma aula que já pertence ao professor,
        # ela não deve ser contada duas vezes.
        if professor_atual == professor:
            total_no_dia -= 1

        if total_no_dia < limite:
            return ResultadoRegra(
                bloqueado=False,
            )

        return ResultadoRegra(
            bloqueado=True,
            motivo=MotivoBloqueio.MAXIMO_DIARIO,
            descricao=(
                f"{professor} já possui "
                f"{total_no_dia} aulas em {dia}. "
                f"O limite diário é {limite}."
            ),
            prioridade=self.prioridade,
        )
