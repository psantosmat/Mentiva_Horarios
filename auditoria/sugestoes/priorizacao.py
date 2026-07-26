"""
Priorização das sugestões.
"""

from .modelos import Sugestao


class PriorizadorSugestoes:
    """
    Ordena sugestões por prioridade
    e impacto.
    """

    @staticmethod
    def ordenar(
        sugestoes: list[Sugestao],
    ) -> list[Sugestao]:

        return sorted(
            sugestoes,
            key=lambda sugestao: (
                sugestao.prioridade,
                -sugestao.impacto,
                sugestao.descricao,
            ),
        )
