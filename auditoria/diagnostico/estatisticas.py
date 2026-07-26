"""
Estatísticas consolidadas do diagnóstico.
"""

from __future__ import annotations

from auditoria.conflitos.modelos import (
    DiagnosticoConflito,
    MotivoBloqueio,
)


class EstatisticasDiagnostico:
    """
    Calcula indicadores derivados de um
    DiagnosticoConflito.
    """

    def __init__(
        self,
        diagnostico: DiagnosticoConflito,
    ) -> None:

        self.diagnostico = diagnostico

    @property
    def total_livres(self) -> int:
        return self.diagnostico.posicoes_utilizaveis

    @property
    def total_bloqueadas(self) -> int:
        return self.diagnostico.posicoes_bloqueadas

    @property
    def total_posicoes(self) -> int:
        return self.total_livres + self.total_bloqueadas

    @property
    def percentual_livre(self) -> float:

        if self.total_posicoes == 0:
            return 0.0

        return (self.total_livres / self.total_posicoes) * 100

    @property
    def percentual_bloqueado(self) -> float:

        if self.total_posicoes == 0:
            return 0.0

        return (self.total_bloqueadas / self.total_posicoes) * 100

    @property
    def percentual_carga_alocada(self) -> float:

        if self.diagnostico.carga_necessaria == 0:
            return 0.0

        return (
            self.diagnostico.carga_alocada / self.diagnostico.carga_necessaria
        ) * 100

    @property
    def percentual_carga_restante(self) -> float:

        if self.diagnostico.carga_necessaria == 0:
            return 0.0

        return (
            self.diagnostico.carga_restante / self.diagnostico.carga_necessaria
        ) * 100

    @property
    def viabilidade(self) -> bool:
        return self.diagnostico.viavel

    def bloqueios_ordenados(
        self,
    ) -> list[tuple[MotivoBloqueio, int]]:
        """
        Retorna os motivos de bloqueio
        ordenados por frequência.
        """

        return sorted(
            self.diagnostico.bloqueios.items(),
            key=lambda item: (
                item[1],
                item[0].value,
            ),
            reverse=True,
        )

    def percentual_bloqueio(
        self,
        motivo: MotivoBloqueio,
    ) -> float:
        """
        Percentual de um motivo específico.
        """

        total = self.total_bloqueadas

        if total == 0:
            return 0.0

        quantidade = self.diagnostico.bloqueios.get(
            motivo,
            0,
        )

        return quantidade / total * 100

    @property
    def indice_viabilidade(self) -> float:
        """
        Calcula o índice de viabilidade da lotação.
        """

        restante = self.diagnostico.carga_restante

        if restante == 0:
            return 100.0

        return (self.total_livres / restante) * 100

    @property
    def classificacao_viabilidade(
        self,
    ) -> str:

        indice = self.indice_viabilidade

        if indice >= 120:
            return "Excelente"

        if indice >= 100:
            return "Boa"

        if indice >= 80:
            return "Atenção"

        return "Crítica"

    @property
    def possui_viabilidade(
        self,
    ) -> bool:

        return self.indice_viabilidade >= 100

    @property
    def deficit(
        self,
    ) -> int:

        return max(
            self.diagnostico.carga_restante - self.total_livres,
            0,
        )

    @property
    def sobra(
        self,
    ) -> int:

        return max(
            self.total_livres - self.diagnostico.carga_restante,
            0,
        )
