"""
Motor responsável pela geração da
explicação inteligente do modelo.
"""

from __future__ import annotations

from diagnostico.agrupador_entidades import (
    AgrupadorEntidades,
)
from diagnostico.arvore_causa import (
    ConstrutorArvoreCausa,
)
from diagnostico.causa_raiz import (
    IdentificadorCausaRaiz,
)
from diagnostico.evidencia import Evidencia
from diagnostico.relacionador_evidencias import (
    RelacionadorEvidencias,
)
from diagnostico.resultado_explicacao import (
    ResultadoExplicacao,
)


class MotorExplicacao:
    """
    Coordena todas as etapas da explicação
    inteligente do Mentiva.
    """

    @classmethod
    def executar(
        cls,
        evidencias: list[Evidencia],
    ) -> ResultadoExplicacao:
        """
        Executa todo o pipeline da explicação.
        """

        grupos = AgrupadorEntidades.agrupar(
            evidencias,
        )

        RelacionadorEvidencias.executar(
            grupos,
        )

        causa_raiz = IdentificadorCausaRaiz.identificar(
            grupos,
        )

        arvore = ConstrutorArvoreCausa.construir(
            evidencias,
        )

        return ResultadoExplicacao(
            evidencias=evidencias,
            grupos=grupos,
            causa_raiz=causa_raiz,
            arvore=arvore,
        )
