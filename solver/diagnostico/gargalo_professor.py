"""
Analisa gargalos relacionados aos professores.
"""

from __future__ import annotations

from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.contexto import ContextoAuditoria
from solver.diagnostico.modelos import (
    DiagnosticoSolver,
    Gargalo,
)


class AnalisadorGargaloProfessor:
    """
    Analisa professores com pouca margem
    de disponibilidade em relação à carga semanal.
    """

    LIMITE_FOLGA_CRITICA = 5

    @classmethod
    def analisar(
        cls,
        contexto: ContextoAuditoria,
    ) -> DiagnosticoSolver:
        """
        Analisa a capacidade semanal dos professores.
        """

        diagnostico = DiagnosticoSolver()

        consulta = ConsultaRestricoes()

        total_horarios_semanais = len(contexto.horarios_semanais())

        for professor in sorted(contexto.professores):
            carga = contexto.carga_professor(
                professor,
            )

            possui_disponibilidade = any(
                restricao["tipo"] == "disponibilidade"
                for restricao in consulta.restricoes(
                    professor,
                )
            )

            if possui_disponibilidade:
                disponibilidade = len(
                    consulta.horarios(
                        professor,
                    )
                )
            else:
                disponibilidade = total_horarios_semanais

            folga = disponibilidade - carga

            if folga > cls.LIMITE_FOLGA_CRITICA:
                continue

            criticidade = cls._calcular_criticidade(
                carga=carga,
                disponibilidade=disponibilidade,
                folga=folga,
            )

            descricao = cls._montar_descricao(
                carga=carga,
                disponibilidade=disponibilidade,
                folga=folga,
            )

            sugestoes = cls._montar_sugestoes(
                folga=folga,
            )

            diagnostico.adicionar(
                Gargalo(
                    tipo="Professor",
                    titulo=professor,
                    descricao=descricao,
                    criticidade=criticidade,
                    sugestoes=sugestoes,
                )
            )

        diagnostico.ordenar()

        return diagnostico

    @staticmethod
    def _calcular_criticidade(
        carga: int,
        disponibilidade: int,
        folga: int,
    ) -> int:
        """
        Calcula a criticidade entre 0 e 100.
        """

        if disponibilidade <= 0:
            return 100

        if folga < 0:
            return 100

        percentual_ocupacao = (carga / disponibilidade) * 100

        criticidade = int(round(percentual_ocupacao))

        return max(
            0,
            min(
                criticidade,
                100,
            ),
        )

    @staticmethod
    def _montar_descricao(
        carga: int,
        disponibilidade: int,
        folga: int,
    ) -> str:
        """
        Monta a descrição do gargalo.
        """

        if folga < 0:
            deficit = abs(folga)

            return (
                f"Carga semanal: {carga} aula(s).\n"
                f"Horários disponíveis: {disponibilidade}.\n"
                f"Déficit: {deficit} horário(s)."
            )

        return (
            f"Carga semanal: {carga} aula(s).\n"
            f"Horários disponíveis: {disponibilidade}.\n"
            f"Margem restante: {folga} horário(s)."
        )

    @staticmethod
    def _montar_sugestoes(
        folga: int,
    ) -> list[str]:
        """
        Monta sugestões de correção.
        """

        if folga < 0:
            return [
                "Aumentar a disponibilidade do professor.",
                "Reduzir a carga semanal do professor.",
                ("Transferir parte da carga para " "outro professor compatível."),
            ]

        return [
            (
                "Revisar as restrições do professor, "
                "pois sua margem semanal é pequena."
            ),
            ("Evitar adicionar novas aulas à carga " "desse professor."),
        ]
