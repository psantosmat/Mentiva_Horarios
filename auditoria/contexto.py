"""
Contexto compartilhado entre os auditores.

Centraliza os dados necessários para a auditoria
de viabilidade do horário escolar.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from auditoria.grade_atual import GradeAtual


@dataclass(slots=True)
class ContextoAuditoria:
    """
    Dados compartilhados entre os auditores.
    """

    professores: dict[str, Any] = field(default_factory=dict)

    turmas: dict[str, Any] = field(default_factory=dict)

    lotacoes: dict[str, dict[str, int]] = field(default_factory=dict)

    restricoes: dict[str, Any] = field(default_factory=dict)

    parametros: dict[str, Any] = field(default_factory=dict)

    professores_base: dict[str, str] = field(default_factory=dict)

    grade_atual: GradeAtual = field(default_factory=GradeAtual)

    limites_diarios: dict[str, int] = field(default_factory=dict)

    dias: tuple[str, ...] = (
        "SEG",
        "TER",
        "QUA",
        "QUI",
        "SEX",
    )

    aulas: tuple[int, ...] = (
        1,
        2,
        3,
        4,
        5,
        6,
        7,
    )

    @classmethod
    def criar(
        cls,
        lotacoes: dict[str, dict[str, int]],
        restricoes: dict[str, Any] | None = None,
        parametros: dict[str, Any] | None = None,
        professores_base: dict[str, str] | None = None,
        grade_atual: GradeAtual | None = None,
        limites_diarios: dict[str, int] | None = None,
    ) -> "ContextoAuditoria":
        """
        Cria o contexto a partir das lotações oficiais.
        """
        professores: dict[str, int] = {}

        for lotacao in lotacoes.values():
            for professor, carga in lotacao.items():
                professores[professor] = professores.get(professor, 0) + carga

        turmas = {
            turma: {
                "carga_total": sum(lotacao.values()),
                "professores": tuple(lotacao.keys()),
            }
            for turma, lotacao in lotacoes.items()
        }

        parametros_contexto: dict[str, Any] = {
            "aulas_por_dia": 7,
            "dias_letivos": 5,
            "aulas_por_turma": 35,
            "aulas_pp": (1, 2, 3, 4),
            "aulas_sp": (5, 6, 7),
            "max_aulas_dia_padrao": 6,
        }

        if parametros:
            parametros_contexto.update(parametros)

        return cls(
            professores=professores,
            turmas=turmas,
            lotacoes=lotacoes,
            restricoes=restricoes or {},
            parametros=parametros_contexto,
            professores_base=professores_base or {},
            grade_atual=grade_atual or GradeAtual(),
            limites_diarios=limites_diarios or {},
        )

    def carga_professor(
        self,
        professor: str,
    ) -> int:
        """
        Retorna a carga semanal total do professor.
        """
        carga = self.professores.get(professor, 0)

        if isinstance(carga, int):
            return carga

        return 0

    def carga_professor_turma(
        self,
        professor: str,
        turma: str,
    ) -> int:
        """
        Retorna a carga do professor em uma turma.
        """
        return self.lotacoes.get(
            turma,
            {},
        ).get(
            professor,
            0,
        )

    def professores_da_turma(
        self,
        turma: str,
    ) -> tuple[str, ...]:
        """
        Retorna os professores lotados na turma.
        """
        return tuple(
            self.lotacoes.get(
                turma,
                {},
            ).keys()
        )

    def professor_base_da_turma(
        self,
        turma: str,
    ) -> str | None:
        """
        Retorna o professor-base cadastrado para a turma.
        """
        return self.professores_base.get(turma)

    def professor_base(
        self,
        turma: str,
        dia: str,
        aula: int,
    ) -> str | None:
        """
        Retorna o professor-base quando ele já ocupa
        a posição informada na grade atual.
        """
        professor_base = self.professor_base_da_turma(turma)

        if professor_base is None:
            return None

        professor_alocado = self.grade_atual.professor_na_posicao(
            turma=turma,
            dia=dia,
            aula=aula,
        )

        if professor_alocado == professor_base:
            return professor_base

        return None

    def maximo_aulas_dia(
        self,
        professor: str,
    ) -> int:
        """
        Retorna o limite máximo diário do professor.

        Quando não houver limite individual cadastrado,
        utiliza o padrão definido nos parâmetros.
        """
        limite_padrao = self.parametros.get(
            "max_aulas_dia_padrao",
            6,
        )

        limite = self.limites_diarios.get(
            professor,
            limite_padrao,
        )

        if not isinstance(limite, int) or limite <= 0:
            return 6

        return limite

    def horarios_semanais(
        self,
    ) -> tuple[tuple[str, int], ...]:
        """
        Retorna todas as posições da semana.
        """
        return tuple((dia, aula) for dia in self.dias for aula in self.aulas)
