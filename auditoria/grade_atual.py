"""
Representação consultável da grade atual.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


class GradeAtual:
    """
    Fornece consultas sobre uma grade já montada.

    Estrutura esperada:

        grades[turma][dia][aula] = professor
    """

    def __init__(
        self,
        grades: (
            Mapping[
                str,
                Mapping[
                    str,
                    Mapping[int, str],
                ],
            ]
            | None
        ) = None,
    ) -> None:
        self._grades = grades or {}

    @classmethod
    def de_solucao(
        cls,
        solucao: Any,
    ) -> "GradeAtual":
        """
        Cria a grade atual a partir de uma Solucao.
        """
        return cls(solucao.grades)

    @property
    def grades(self):
        """
        Retorna a estrutura original da grade.
        """
        return self._grades

    def professor_na_posicao(
        self,
        turma: str,
        dia: str,
        aula: int,
    ) -> str | None:
        """
        Retorna o professor alocado em uma posição da turma.
        """
        return self._grades.get(turma, {}).get(dia, {}).get(aula)

    def turma_ocupada(
        self,
        turma: str,
        dia: str,
        aula: int,
    ) -> bool:
        """
        Informa se a turma já possui professor na posição.
        """
        return (
            self.professor_na_posicao(
                turma=turma,
                dia=dia,
                aula=aula,
            )
            is not None
        )

    def professor_ocupado(
        self,
        professor: str,
        dia: str,
        aula: int,
        ignorar_turma: str | None = None,
    ) -> bool:
        """
        Informa se o professor já está alocado no horário.

        ignorar_turma pode ser usado ao analisar uma posição
        que já pertence à própria turma.
        """
        return (
            self.turma_do_professor(
                professor=professor,
                dia=dia,
                aula=aula,
                ignorar_turma=ignorar_turma,
            )
            is not None
        )

    def turma_do_professor(
        self,
        professor: str,
        dia: str,
        aula: int,
        ignorar_turma: str | None = None,
    ) -> str | None:
        """
        Retorna a turma em que o professor está alocado
        naquele horário.
        """
        for turma, grade_turma in self._grades.items():

            if turma == ignorar_turma:
                continue

            professor_alocado = grade_turma.get(dia, {}).get(aula)

            if professor_alocado == professor:
                return turma

        return None

    def aulas_do_professor_no_dia(
        self,
        professor: str,
        dia: str,
        ignorar_turma: str | None = None,
    ) -> int:
        """
        Conta quantas aulas o professor possui em um dia.
        """
        total = 0

        for turma, grade_turma in self._grades.items():

            if turma == ignorar_turma:
                continue

            aulas = grade_turma.get(dia, {})

            total += sum(
                1
                for professor_alocado in aulas.values()
                if professor_alocado == professor
            )

        return total

    def aulas_do_professor(
        self,
        professor: str,
    ) -> int:
        """
        Conta todas as aulas semanais do professor.
        """
        total = 0

        for grade_turma in self._grades.values():

            for aulas in grade_turma.values():

                total += sum(
                    1
                    for professor_alocado in aulas.values()
                    if professor_alocado == professor
                )

        return total
