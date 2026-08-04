"""
Diagnóstico de gargalos relacionados
aos professores.
"""

from __future__ import annotations

from dataclasses import dataclass

from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.contexto import ContextoAuditoria
from diagnostico.analisador import AnalisadorDiagnostico
from diagnostico.criticidade import CalculadoraCriticidade
from diagnostico.evidencia import Evidencia
from diagnostico.modelos import (
    DiagnosticoItem,
    RelatorioDiagnostico,
)


@dataclass(slots=True)
class _AnaliseProfessor:
    """
    Dados internos produzidos durante
    a análise de um professor.
    """

    professor: str
    carga: int
    disponibilidade: int
    margem: int
    utilizacao: float
    criticidade: int
    impacto: str
    descricao: str
    sugestoes: list[str]
    turmas: list[str]


class DiagnosticoProfessor(
    AnalisadorDiagnostico,
):
    """
    Identifica professores com pouca margem
    de disponibilidade ou déficit de horários.
    """

    LIMITE_MARGEM_ALERTA = 5

    @classmethod
    def _analisar(
        cls,
        contexto: ContextoAuditoria,
    ) -> list[_AnaliseProfessor]:
        """
        Produz os dados estruturados da análise
        de todos os professores críticos.
        """

        consulta = ConsultaRestricoes()

        total_horarios_semanais = len(contexto.horarios_semanais())

        analises: list[_AnaliseProfessor] = []

        for professor in sorted(
            contexto.professores,
        ):
            carga = contexto.carga_professor(
                professor,
            )

            disponibilidade = cls._calcular_disponibilidade(
                professor=professor,
                consulta=consulta,
                total_horarios_semanais=(total_horarios_semanais),
            )

            margem = disponibilidade - carga

            if margem > cls.LIMITE_MARGEM_ALERTA:
                continue

            utilizacao = cls._calcular_utilizacao(
                carga=carga,
                disponibilidade=disponibilidade,
            )

            criticidade = CalculadoraCriticidade.calcular_professor(
                carga=carga,
                disponibilidade=disponibilidade,
            )

            impacto = CalculadoraCriticidade.definir_impacto(
                criticidade,
            )

            descricao = cls._montar_descricao(
                carga=carga,
                disponibilidade=disponibilidade,
                margem=margem,
                utilizacao=utilizacao,
            )

            sugestoes = cls._montar_sugestoes(
                margem=margem,
                carga=carga,
            )

            turmas = cls._obter_turmas(
                contexto=contexto,
                professor=professor,
            )

            analises.append(
                _AnaliseProfessor(
                    professor=professor,
                    carga=carga,
                    disponibilidade=disponibilidade,
                    margem=margem,
                    utilizacao=utilizacao,
                    criticidade=criticidade,
                    impacto=impacto,
                    descricao=descricao,
                    sugestoes=sugestoes,
                    turmas=turmas,
                )
            )

        return analises

    @staticmethod
    def _criar_item(
        analise: _AnaliseProfessor,
    ) -> DiagnosticoItem:
        """
        Cria o item textual utilizado
        pelo relatório atual.
        """

        return DiagnosticoItem(
            categoria="Professor",
            titulo=analise.professor,
            descricao=analise.descricao,
            criticidade=analise.criticidade,
            impacto=analise.impacto,
            sugestoes=list(
                analise.sugestoes,
            ),
        )

    @staticmethod
    def _criar_evidencia(
        analise: _AnaliseProfessor,
    ) -> Evidencia:
        """
        Cria a evidência estruturada utilizada
        pelo motor de explicação.
        """

        deficit = max(
            0,
            -analise.margem,
        )

        return Evidencia(
            categoria="Professor",
            entidade=analise.professor,
            tipo="Disponibilidade semanal",
            descricao=analise.descricao,
            criticidade=analise.criticidade,
            sugestoes=list(
                analise.sugestoes,
            ),
            metadados={
                "carga": analise.carga,
                "disponibilidade": analise.disponibilidade,
                "margem": analise.margem,
                "deficit": deficit,
                "utilizacao": analise.utilizacao,
                "impacto": analise.impacto,
                "turmas": list(
                    analise.turmas,
                ),
            },
        )

    @classmethod
    def _adicionar_informacoes(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto: ContextoAuditoria,
    ) -> None:
        """
        Adiciona informações gerais ao relatório.
        """

        relatorio.adicionar_informacao(
            ("Professores analisados: " f"{len(contexto.professores)}.")
        )

        relatorio.adicionar_informacao(
            (
                "Professores com margem de até "
                f"{cls.LIMITE_MARGEM_ALERTA} "
                "horários foram classificados "
                "como gargalos potenciais."
            )
        )

    @staticmethod
    def _calcular_disponibilidade(
        professor: str,
        consulta: ConsultaRestricoes,
        total_horarios_semanais: int,
    ) -> int:
        """
        Calcula a quantidade de horários
        disponíveis do professor.
        """

        if not consulta.possui_disponibilidade(
            professor,
        ):
            return total_horarios_semanais

        return len(
            consulta.horarios(
                professor,
            )
        )

    @staticmethod
    def _calcular_utilizacao(
        carga: int,
        disponibilidade: int,
    ) -> float:
        """
        Calcula o percentual de utilização
        da disponibilidade do professor.
        """

        if disponibilidade <= 0:
            return 0.0

        return (carga / disponibilidade) * 100

    @staticmethod
    def _obter_turmas(
        contexto: ContextoAuditoria,
        professor: str,
    ) -> list[str]:
        """
        Retorna as turmas atendidas
        pelo professor.
        """

        return [
            turma
            for turma in sorted(
                contexto.lotacoes,
            )
            if contexto.carga_professor_turma(
                professor,
                turma,
            )
            > 0
        ]

    @staticmethod
    def _montar_descricao(
        carga: int,
        disponibilidade: int,
        margem: int,
        utilizacao: float,
    ) -> str:
        """
        Monta a descrição detalhada
        da situação do professor.
        """

        linhas = [
            f"Carga semanal: {carga} aula(s).",
            ("Horários disponíveis: " f"{disponibilidade}."),
            ("Utilização da disponibilidade: " f"{utilizacao:.1f}%."),
        ]

        if margem < 0:
            linhas.append(("Déficit: " f"{abs(margem)} horário(s)."))

        elif margem == 0:
            linhas.append("O professor não possui margem semanal.")

        else:
            linhas.append(("Margem restante: " f"{margem} horário(s)."))

        return "\n".join(
            linhas,
        )

    @staticmethod
    def _montar_sugestoes(
        margem: int,
        carga: int,
    ) -> list[str]:
        """
        Monta sugestões de correção
        para o professor analisado.
        """

        if margem < 0:
            return [
                ("Aumentar a disponibilidade " "semanal do professor."),
                ("Reduzir a carga semanal " "atribuída ao professor."),
                ("Redistribuir parte das aulas " "para outro professor compatível."),
            ]

        sugestoes = [
            "Revisar as restrições cadastradas, " "pois a margem semanal é pequena."
        ]

        if carga >= 25:
            sugestoes.append(
                ("Evitar acrescentar novas aulas " "à carga deste professor.")
            )

        sugestoes.append(
            (
                "Verificar se a distribuição das aulas "
                "entre as turmas pode ser flexibilizada."
            )
        )

        return sugestoes
