"""
Diagnóstico de conflitos de um professor.
"""

from __future__ import annotations

from collections import Counter

from auditoria.conflitos.analisador import (
    AnalisadorConflitos,
)
from auditoria.conflitos.modelos import (
    DiagnosticoConflito,
    MotivoBloqueio,
)
from auditoria.contexto import ContextoAuditoria


class DiagnosticoProfessor:
    """
    Consolida os resultados do Analisador de
    Conflitos para um professor em uma turma.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
        analisador: AnalisadorConflitos | None = None,
    ) -> None:
        self.contexto = contexto

        self.analisador = (
            analisador if analisador is not None else AnalisadorConflitos(contexto)
        )

    def gerar(
        self,
        professor: str,
        turma: str,
    ) -> DiagnosticoConflito:
        """
        Gera o diagnóstico do professor na turma.
        """
        matriz = self.analisador.analisar(
            professor=professor,
            turma=turma,
        )

        carga_necessaria = self._carga_necessaria(
            professor,
            turma,
        )

        carga_alocada = self._carga_alocada_na_turma(
            professor,
            turma,
            matriz,
        )

        posicoes_utilizaveis = sum(
            1 for resultado in matriz.posicoes if resultado.utilizavel
        )

        bloqueios = self._contabilizar_bloqueios(matriz.posicoes)

        observacoes = self._gerar_observacoes(
            professor=professor,
            turma=turma,
            carga_necessaria=carga_necessaria,
            carga_alocada=carga_alocada,
            posicoes_utilizaveis=(posicoes_utilizaveis),
        )

        return DiagnosticoConflito(
            professor=professor,
            turma=turma,
            carga_necessaria=carga_necessaria,
            carga_alocada=carga_alocada,
            posicoes_utilizaveis=(posicoes_utilizaveis),
            matriz=matriz,
            bloqueios=bloqueios,
            observacoes=observacoes,
        )

    def _carga_necessaria(
        self,
        professor: str,
        turma: str,
    ) -> int:
        """
        Retorna a carga prevista na lotação.
        """
        lotacao_turma = self.contexto.lotacoes.get(
            turma,
            {},
        )

        carga = lotacao_turma.get(
            professor,
            0,
        )

        if not isinstance(carga, int):
            return 0

        return max(carga, 0)

    def _carga_alocada_na_turma(
        self,
        professor: str,
        turma: str,
        matriz,
    ) -> int:
        """
        Conta as aulas do professor já inseridas
        na turma analisada.
        """
        grade_atual = self.contexto.grade_atual

        if grade_atual is None:
            return 0

        return sum(
            1
            for resultado in matriz.posicoes
            if (
                grade_atual.professor_na_posicao(
                    turma=turma,
                    dia=resultado.dia,
                    aula=resultado.aula,
                )
                == professor
            )
        )

    @staticmethod
    def _contabilizar_bloqueios(
        posicoes,
    ) -> dict[MotivoBloqueio, int]:
        """
        Agrupa os bloqueios encontrados por motivo.
        """
        contador: Counter[MotivoBloqueio] = Counter()

        for resultado in posicoes:
            if resultado.utilizavel:
                continue

            for motivo in resultado.motivos:
                if motivo == MotivoBloqueio.LIVRE:
                    continue

                contador[motivo] += 1

        return dict(contador)

    @staticmethod
    def _gerar_observacoes(
        professor: str,
        turma: str,
        carga_necessaria: int,
        carga_alocada: int,
        posicoes_utilizaveis: int,
    ) -> list[str]:
        """
        Gera observações objetivas sobre a
        viabilidade da lotação.
        """
        observacoes: list[str] = []

        carga_restante = max(
            carga_necessaria - carga_alocada,
            0,
        )

        if carga_necessaria == 0:
            observacoes.append(
                f"{professor} não possui carga " f"cadastrada na turma {turma}."
            )

            return observacoes

        if carga_restante == 0:
            observacoes.append(
                f"A carga de {professor} na turma "
                f"{turma} já está completamente "
                "alocada."
            )

            return observacoes

        if posicoes_utilizaveis < carga_restante:
            deficit = carga_restante - posicoes_utilizaveis

            observacoes.append(
                f"Faltam {deficit} posições "
                "utilizáveis para completar a "
                "carga necessária."
            )
        else:
            sobra = posicoes_utilizaveis - carga_restante

            observacoes.append("A lotação é viável com as " "restrições atuais.")

            observacoes.append(
                f"Existem {sobra} posições " "utilizáveis além da carga " "restante."
            )

        return observacoes
