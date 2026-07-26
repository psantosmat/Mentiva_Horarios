"""
Heurísticas do Motor de Sugestões.
"""

from auditoria.conflitos.modelos import MotivoBloqueio

from .modelos import (
    CategoriaSugestao,
    Sugestao,
)


class HeuristicasSugestoes:
    """
    Converte um motivo de bloqueio
    em sugestões.
    """

    @staticmethod
    def gerar(
        motivo: MotivoBloqueio,
    ) -> list[Sugestao]:
        """
        Gera sugestões conforme o motivo
        de bloqueio informado.
        """

        if motivo == MotivoBloqueio.PROFESSOR_BASE:
            return [
                Sugestao(
                    descricao=("Avaliar a liberação de uma aula " "do professor-base."),
                    categoria=(CategoriaSugestao.PROFESSOR_BASE),
                    prioridade=1,
                    impacto=5.0,
                )
            ]

        if motivo == MotivoBloqueio.CHOQUE_DE_TURMAS:
            return [
                Sugestao(
                    descricao=(
                        "Procurar troca de horário entre " "as turmas envolvidas."
                    ),
                    categoria=CategoriaSugestao.CHOQUE,
                    prioridade=2,
                    impacto=4.5,
                )
            ]

        if motivo == MotivoBloqueio.PROFESSOR_OCUPADO:
            return [
                Sugestao(
                    descricao=(
                        "Mover uma das aulas do professor "
                        "para outra posição disponível."
                    ),
                    categoria=CategoriaSugestao.CHOQUE,
                    prioridade=2,
                    impacto=4.5,
                )
            ]

        if motivo == MotivoBloqueio.MAXIMO_DIARIO:
            return [
                Sugestao(
                    descricao=("Redistribuir aulas deste professor " "para outro dia."),
                    categoria=(CategoriaSugestao.MAXIMO_DIARIO),
                    prioridade=2,
                    impacto=4.0,
                )
            ]

        if motivo == MotivoBloqueio.FORA_DA_DISPONIBILIDADE:
            return [
                Sugestao(
                    descricao=(
                        "Procurar uma posição compatível "
                        "com a disponibilidade cadastrada."
                    ),
                    categoria=(CategoriaSugestao.DISPONIBILIDADE),
                    prioridade=3,
                    impacto=3.5,
                )
            ]

        if motivo == MotivoBloqueio.FORA_DO_PERIODO:
            return [
                Sugestao(
                    descricao=(
                        "Verificar o período permitido para "
                        "este professor ou componente."
                    ),
                    categoria=(CategoriaSugestao.DISPONIBILIDADE),
                    prioridade=3,
                    impacto=3.0,
                )
            ]

        if motivo == MotivoBloqueio.LIVRE:
            return []

        return [
            Sugestao(
                descricao=("Analisar manualmente esta restrição."),
                categoria=CategoriaSugestao.GERAL,
                prioridade=99,
                impacto=1.0,
            )
        ]
