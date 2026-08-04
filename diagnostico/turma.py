"""
Diagnóstico de gargalos relacionados
às turmas.
"""

from __future__ import annotations

from dataclasses import dataclass

from auditoria.contexto import ContextoAuditoria
from diagnostico.analisador import AnalisadorDiagnostico
from diagnostico.criticidade import CalculadoraCriticidade
from diagnostico.evidencia import Evidencia
from diagnostico.modelos import (
    DiagnosticoItem,
    RelatorioDiagnostico,
)


@dataclass(slots=True)
class _AnaliseTurma:
    """
    Dados internos produzidos durante
    a análise de uma turma.
    """

    turma: str
    carga_total: int
    carga_esperada: int
    diferenca: int
    quantidade_professores: int
    professores: list[str]
    criticidade: int
    impacto: str
    descricao: str
    sugestoes: list[str]


class DiagnosticoTurma(
    AnalisadorDiagnostico,
):
    """
    Identifica turmas com carga semanal
    diferente da carga esperada.
    """

    @classmethod
    def _analisar(
        cls,
        contexto: ContextoAuditoria,
    ) -> list[_AnaliseTurma]:
        """
        Produz os dados estruturados
        das turmas com carga incorreta.
        """

        carga_esperada = cls._obter_carga_esperada(
            contexto,
        )

        analises: list[_AnaliseTurma] = []

        for turma in sorted(
            contexto.lotacoes,
        ):
            lotacao = contexto.lotacoes[turma]

            carga_total = sum(int(carga) for carga in lotacao.values())

            diferenca = carga_total - carga_esperada

            if diferenca == 0:
                continue

            professores = sorted(
                professor for professor, carga in lotacao.items() if int(carga) > 0
            )

            criticidade = cls._calcular_criticidade(
                carga_total=carga_total,
                carga_esperada=carga_esperada,
            )

            impacto = CalculadoraCriticidade.definir_impacto(
                criticidade,
            )

            descricao = cls._montar_descricao(
                carga_total=carga_total,
                carga_esperada=carga_esperada,
                diferenca=diferenca,
                quantidade_professores=len(
                    professores,
                ),
            )

            sugestoes = cls._montar_sugestoes(
                diferenca=diferenca,
            )

            analises.append(
                _AnaliseTurma(
                    turma=turma,
                    carga_total=carga_total,
                    carga_esperada=carga_esperada,
                    diferenca=diferenca,
                    quantidade_professores=len(
                        professores,
                    ),
                    professores=professores,
                    criticidade=criticidade,
                    impacto=impacto,
                    descricao=descricao,
                    sugestoes=sugestoes,
                )
            )

        return analises

    @staticmethod
    def _criar_item(
        analise: _AnaliseTurma,
    ) -> DiagnosticoItem:
        """
        Cria o item textual utilizado
        no relatório atual.
        """

        return DiagnosticoItem(
            categoria="Turma",
            titulo=analise.turma,
            descricao=analise.descricao,
            criticidade=analise.criticidade,
            impacto=analise.impacto,
            sugestoes=list(
                analise.sugestoes,
            ),
        )

    @staticmethod
    def _criar_evidencia(
        analise: _AnaliseTurma,
    ) -> Evidencia:
        """
        Cria a evidência estruturada utilizada
        pelo motor de explicação.
        """

        if analise.diferenca < 0:
            tipo = "Déficit de carga"
            deficit = abs(
                analise.diferenca,
            )
            excesso = 0

        else:
            tipo = "Excesso de carga"
            deficit = 0
            excesso = analise.diferenca

        return Evidencia(
            categoria="Turma",
            entidade=analise.turma,
            tipo=tipo,
            descricao=analise.descricao,
            criticidade=analise.criticidade,
            sugestoes=list(
                analise.sugestoes,
            ),
            metadados={
                "carga_total": analise.carga_total,
                "carga_esperada": (analise.carga_esperada),
                "diferenca": analise.diferenca,
                "deficit": deficit,
                "excesso": excesso,
                "quantidade_professores": (analise.quantidade_professores),
                "professores": list(
                    analise.professores,
                ),
                "impacto": analise.impacto,
            },
        )

    @classmethod
    def _adicionar_informacoes(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto: ContextoAuditoria,
    ) -> None:
        """
        Adiciona informações gerais
        ao relatório das turmas.
        """

        carga_esperada = cls._obter_carga_esperada(
            contexto,
        )

        relatorio.adicionar_informacao(
            ("Turmas analisadas: " f"{len(contexto.lotacoes)}.")
        )

        relatorio.adicionar_informacao(
            ("Carga semanal esperada por turma: " f"{carga_esperada} aula(s).")
        )

    @staticmethod
    def _obter_carga_esperada(
        contexto: ContextoAuditoria,
    ) -> int:
        """
        Retorna a carga semanal esperada
        para cada turma.
        """

        carga_esperada = contexto.parametros.get(
            "aulas_por_turma",
            35,
        )

        if not isinstance(
            carga_esperada,
            int,
        ):
            return 35

        if carga_esperada <= 0:
            return 35

        return carga_esperada

    @staticmethod
    def _calcular_criticidade(
        carga_total: int,
        carga_esperada: int,
    ) -> int:
        """
        Calcula a criticidade da diferença
        entre a carga atual e a esperada.
        """

        diferenca = abs(carga_total - carga_esperada)

        if diferenca == 0:
            return 0

        if diferenca == 1:
            return 80

        if diferenca == 2:
            return 90

        return 100

    @staticmethod
    def _montar_descricao(
        carga_total: int,
        carga_esperada: int,
        diferenca: int,
        quantidade_professores: int,
    ) -> str:
        """
        Monta a descrição detalhada
        da situação da turma.
        """

        linhas = [
            ("Carga semanal cadastrada: " f"{carga_total} aula(s)."),
            ("Carga semanal esperada: " f"{carga_esperada} aula(s)."),
            ("Professores lotados: " f"{quantidade_professores}."),
        ]

        if diferenca < 0:
            linhas.append(("Déficit: " f"{abs(diferenca)} aula(s)."))

        else:
            linhas.append(("Excesso: " f"{diferenca} aula(s)."))

        return "\n".join(
            linhas,
        )

    @staticmethod
    def _montar_sugestoes(
        diferenca: int,
    ) -> list[str]:
        """
        Monta sugestões de correção
        para a turma analisada.
        """

        if diferenca < 0:
            return [
                ("Acrescentar as aulas que faltam " "na lotação da turma."),
                ("Conferir os componentes curriculares " "previstos para a turma."),
                ("Verificar se algum professor deixou " "de ser incluído na lotação."),
            ]

        return [
            ("Reduzir a carga excedente " "na lotação da turma."),
            ("Conferir se algum componente " "foi cadastrado em duplicidade."),
            ("Revisar a quantidade de aulas " "atribuída aos professores."),
        ]
