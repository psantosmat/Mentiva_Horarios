"""
Classificador dos candidatos da Busca Local.
"""

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class CandidatoPontuado:
    """
    Representa um candidato com sua pontuação.
    """

    pontuacao: int
    candidato: Any


class ClassificadorCandidatos:
    """
    Responsável por pontuar e ordenar candidatos
    da Busca Local.
    """

    @staticmethod
    def pontuar(
        candidato: Any,
        movimento: Any = None,
        grades: Any = None,
        turma: str | None = None,
    ) -> int:
        """
        Calcula a pontuação heurística do candidato.

        Considera:
        - proximidade da posição de origem;
        - tendência de formação de blocos.
        """

        if candidato is None:
            return 0

        if movimento is None:
            return 0

        if grades is None:
            return 0

        if turma is None:
            return 0

        try:
            (
                _turma_movimento,
                dia_origem,
                _aula_anterior,
                aula_origem,
                _aula_posterior,
            ) = movimento

            (
                dia_destino,
                aula_destino,
                professor_destino,
            ) = candidato

        except (TypeError, ValueError):
            return 0

        pontos = 0

        if dia_destino != dia_origem:
            pontos += 10

        else:
            distancia = abs(
                aula_destino - aula_origem
            )

            if distancia == 1:
                pontos += 100

            elif distancia == 2:
                pontos += 80

            elif distancia == 3:
                pontos += 60

            else:
                pontos += 30

        pontos += (
            ClassificadorCandidatos
            ._pontuar_formacao_blocos(
                grades=grades,
                turma=turma,
                dia=dia_origem,
                aula=aula_origem,
                professor=professor_destino,
            )
        )

        return pontos

    @staticmethod
    def _obter_vizinhos(
        grades,
        turma: str,
        dia: str,
        aula: int,
    ) -> tuple[str | None, str | None, str | None]:
        """
        Retorna os professores imediatamente
        anterior, atual e posterior da posição
        informada.

        Retorno:
            (
                professor_anterior,
                professor_atual,
                professor_posterior,
            )
        """

        grade_turma = grades[turma][dia]

        professor_anterior = (
            grade_turma.get(aula - 1)
            if aula > 1
            else None
        )

        professor_atual = grade_turma.get(aula)

        professor_posterior = (
            grade_turma.get(aula + 1)
            if aula < 7
            else None
        )

        return (
            professor_anterior,
            professor_atual,
            professor_posterior,
        )

    @staticmethod
    def _pontuar_formacao_blocos(
        grades,
        turma: str,
        dia: str,
        aula: int,
        professor: str,
    ) -> int:
        """
        Pontua a tendência de formação de blocos.

        Quanto mais aulas adjacentes do mesmo
        professor existirem, maior a pontuação.
        """

        anterior, _, posterior = (
            ClassificadorCandidatos._obter_vizinhos(
                grades,
                turma,
                dia,
                aula,
            )
        )

        pontos = 0

        if anterior == professor:
            pontos += 100

        if posterior == professor:
            pontos += 100

        if (
            anterior == professor
            and posterior == professor
        ):
            pontos += 200

        return pontos

    @classmethod
    def ordenar(
        cls,
        candidatos: list[Any],
        movimento: Any = None,
        grades: Any = None,
        turma: str | None = None,
    ) -> list[Any]:
        """
        Ordena os candidatos da maior para
        a menor pontuação.
        """

        classificados: list[CandidatoPontuado] = []

        for candidato in candidatos:
            pontuacao = cls.pontuar(
                candidato=candidato,
                movimento=movimento,
                grades=grades,
                turma=turma,
            )

            classificados.append(
                CandidatoPontuado(
                    pontuacao=pontuacao,
                    candidato=candidato,
                )
            )

        classificados.sort(
            key=lambda item: item.pontuacao,
            reverse=True,
        )

        return [item.candidato for item in classificados]
