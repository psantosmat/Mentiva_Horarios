"""
Regra de disponibilidade do professor.
"""

from __future__ import annotations

from auditoria.consulta_restricoes import ConsultaRestricoes

from ..modelos import (
    MotivoBloqueio,
    ResultadoPosicao,
)
from .base import (
    RegraConflito,
    ResultadoRegra,
)


class RegraDisponibilidade(RegraConflito):
    """
    Bloqueia posições que não pertencem à disponibilidade
    cadastrada do professor.
    """

    nome = "Disponibilidade"
    prioridade = 10

    def __init__(
        self,
        contexto,
        consulta_restricoes: ConsultaRestricoes | None = None,
    ) -> None:
        super().__init__(contexto)

        self.consulta_restricoes = consulta_restricoes or ConsultaRestricoes()

    def avaliar(
        self,
        professor: str,
        resultado: ResultadoPosicao,
    ) -> ResultadoRegra:
        """
        Avalia a disponibilidade do professor na posição.
        """

        dia = resultado.posicao.dia
        aula = resultado.posicao.aula

        disponivel = self.consulta_restricoes.esta_disponivel(
            professor=professor,
            dia=dia,
            aula=aula,
        )

        if disponivel:
            return ResultadoRegra(
                bloqueado=False,
            )

        return ResultadoRegra(
            bloqueado=True,
            motivo=(MotivoBloqueio.FORA_DA_DISPONIBILIDADE),
            descricao=(
                f"{professor} não está disponível em " f"{dia}, na {aula}ª aula."
            ),
            prioridade=self.prioridade,
        )
