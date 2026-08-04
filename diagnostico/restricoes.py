"""
Diagnóstico das restrições cadastradas
para os professores.
"""

from __future__ import annotations

from auditoria.consulta_restricoes import ConsultaRestricoes
from auditoria.contexto import ContextoAuditoria
from diagnostico.modelos import RelatorioDiagnostico
from diagnostico.util import DiagnosticoUtil


class DiagnosticoRestricoes:
    """
    Identifica restrições que reduzem
    significativamente a capacidade de alocação
    dos professores.
    """

    LIMITE_MARGEM_ALERTA = 5

    @classmethod
    def executar(
        cls,
        contexto: ContextoAuditoria,
    ) -> RelatorioDiagnostico:
        """
        Executa o diagnóstico das restrições
        de todos os professores do contexto.
        """

        relatorio = RelatorioDiagnostico()
        consulta = ConsultaRestricoes()

        total_horarios = len(contexto.horarios_semanais())

        professores_com_restricoes = 0

        for professor in sorted(
            contexto.professores,
        ):
            if not consulta.possui_restricao(
                professor,
            ):
                continue

            professores_com_restricoes += 1

            cls._diagnosticar_disponibilidade(
                relatorio=relatorio,
                contexto=contexto,
                consulta=consulta,
                professor=professor,
                total_horarios=total_horarios,
            )

            cls._diagnosticar_pp(
                relatorio=relatorio,
                contexto=contexto,
                consulta=consulta,
                professor=professor,
            )

            cls._diagnosticar_maximo_diario(
                relatorio=relatorio,
                contexto=contexto,
                consulta=consulta,
                professor=professor,
            )

        relatorio.ordenar()

        relatorio.adicionar_informacao(
            (
                "Professores com restrições "
                f"cadastradas: {professores_com_restricoes}."
            )
        )

        relatorio.adicionar_informacao(
            (
                "O diagnóstico das restrições aponta "
                "gargalos potenciais e não determina, "
                "isoladamente, a causa exata da "
                "inviabilidade do solver."
            )
        )

        return relatorio

    @classmethod
    def _diagnosticar_disponibilidade(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto: ContextoAuditoria,
        consulta: ConsultaRestricoes,
        professor: str,
        total_horarios: int,
    ) -> None:
        """
        Analisa a restrição de disponibilidade
        semanal do professor.
        """

        if not consulta.possui_disponibilidade(
            professor,
        ):
            return

        carga = contexto.carga_professor(
            professor,
        )

        horarios_disponiveis = len(
            consulta.horarios(
                professor,
            )
        )

        horarios_bloqueados = max(
            0,
            total_horarios - horarios_disponiveis,
        )

        margem = horarios_disponiveis - carga

        if margem > cls.LIMITE_MARGEM_ALERTA and horarios_disponiveis > 0:
            return

        criticidade = cls._criticidade_disponibilidade(
            carga=carga,
            disponibilidade=horarios_disponiveis,
            margem=margem,
        )

        descricao = cls._descricao_disponibilidade(
            carga=carga,
            total_horarios=total_horarios,
            horarios_disponiveis=(horarios_disponiveis),
            horarios_bloqueados=(horarios_bloqueados),
            margem=margem,
        )

        sugestoes = cls._sugestoes_disponibilidade(
            margem=margem,
            disponibilidade=horarios_disponiveis,
        )

        relatorio.adicionar(
            DiagnosticoUtil.criar_item(
                categoria="Restrição",
                titulo=(f"{professor} — " "disponibilidade"),
                descricao=descricao,
                criticidade=criticidade,
                sugestoes=sugestoes,
            )
        )

    @staticmethod
    def _criticidade_disponibilidade(
        carga: int,
        disponibilidade: int,
        margem: int,
    ) -> int:
        """
        Calcula a criticidade da restrição
        de disponibilidade.
        """

        if carga > 0 and disponibilidade == 0:
            return 100

        if margem < 0:
            return 100

        if margem == 0:
            return 90

        if margem == 1:
            return 85

        if margem <= 3:
            return 75

        return 55

    @staticmethod
    def _descricao_disponibilidade(
        carga: int,
        total_horarios: int,
        horarios_disponiveis: int,
        horarios_bloqueados: int,
        margem: int,
    ) -> str:
        """
        Monta a descrição da restrição
        de disponibilidade.
        """

        linhas = [
            "Tipo de restrição: disponibilidade.",
            ("Carga semanal do professor: " f"{carga} aula(s)."),
            ("Posições semanais da escola: " f"{total_horarios}."),
            ("Horários permitidos: " f"{horarios_disponiveis}."),
            ("Horários bloqueados: " f"{horarios_bloqueados}."),
        ]

        if margem < 0:
            linhas.append(("Déficit de disponibilidade: " f"{abs(margem)} horário(s)."))
        elif margem == 0:
            linhas.append(
                (
                    "A disponibilidade é exatamente "
                    "igual à carga, sem margem para "
                    "combinações alternativas."
                )
            )
        else:
            linhas.append(("Margem após atender a carga: " f"{margem} horário(s)."))

        return "\n".join(
            linhas,
        )

    @staticmethod
    def _sugestoes_disponibilidade(
        margem: int,
        disponibilidade: int,
    ) -> list[str]:
        """
        Gera sugestões para a restrição
        de disponibilidade.
        """

        if disponibilidade == 0:
            return [
                ("Cadastrar pelo menos um horário " "disponível para o professor."),
                ("Revisar se a grade de " "disponibilidade foi salva " "corretamente."),
            ]

        if margem < 0:
            return [
                ("Liberar mais horários na grade " "de disponibilidade."),
                ("Reduzir ou redistribuir parte " "da carga semanal."),
                ("Revisar os bloqueios por dia " "e período."),
            ]

        return [
            ("Liberar horários adicionais para " "aumentar as alternativas do solver."),
            ("Revisar os dias ou períodos com " "maior concentração de bloqueios."),
        ]

    @classmethod
    def _diagnosticar_pp(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto: ContextoAuditoria,
        consulta: ConsultaRestricoes,
        professor: str,
    ) -> None:
        """
        Analisa as restrições de quantidade
        de aulas no primeiro período.
        """

        if not consulta.possui_limite_pp(
            professor,
        ):
            return

        minimo = consulta.pp_minimo(
            professor,
        )

        maximo = consulta.pp_maximo(
            professor,
        )

        carga = contexto.carga_professor(
            professor,
        )

        erros: list[str] = []

        if minimo is not None and minimo < 0:
            erros.append("O mínimo de PP é negativo.")

        if maximo is not None and maximo < 0:
            erros.append("O máximo de PP é negativo.")

        if minimo is not None and maximo is not None and minimo > maximo:
            erros.append(("O mínimo de PP é maior " "que o máximo permitido."))

        if minimo is not None and minimo > carga:
            erros.append(("O mínimo de PP é maior " "que a carga semanal."))

        if not erros:
            return

        descricao = "\n".join(
            [
                "Tipo de restrição: PP.",
                f"Carga semanal: {carga} aula(s).",
                f"Mínimo de PP: {minimo}.",
                f"Máximo de PP: {maximo}.",
                "",
                *erros,
            ]
        )

        relatorio.adicionar(
            DiagnosticoUtil.criar_item(
                categoria="Restrição",
                titulo=(f"{professor} — " "limite de PP"),
                descricao=descricao,
                criticidade=100,
                sugestoes=[
                    ("Corrigir os limites mínimo " "e máximo de PP."),
                    (
                        "Conferir se o limite de PP "
                        "é compatível com a carga "
                        "semanal do professor."
                    ),
                ],
            )
        )

    @classmethod
    def _diagnosticar_maximo_diario(
        cls,
        relatorio: RelatorioDiagnostico,
        contexto: ContextoAuditoria,
        consulta: ConsultaRestricoes,
        professor: str,
    ) -> None:
        """
        Analisa a capacidade semanal resultante
        do limite máximo diário.
        """

        if not consulta.possui_maximo_diario(
            professor,
        ):
            return

        maximo_diario = consulta.maximo_diario(
            professor,
        )

        if not isinstance(
            maximo_diario,
            int,
        ):
            return

        carga = contexto.carga_professor(
            professor,
        )

        quantidade_dias = len(
            contexto.dias,
        )

        capacidade_semanal = maximo_diario * quantidade_dias

        margem = capacidade_semanal - carga

        if margem > cls.LIMITE_MARGEM_ALERTA:
            return

        if margem < 0:
            criticidade = 100
        elif margem == 0:
            criticidade = 90
        elif margem <= 2:
            criticidade = 80
        else:
            criticidade = 60

        descricao = "\n".join(
            [
                ("Tipo de restrição: " "máximo diário."),
                ("Carga semanal do professor: " f"{carga} aula(s)."),
                ("Máximo permitido por dia: " f"{maximo_diario} aula(s)."),
                ("Capacidade semanal teórica: " f"{capacidade_semanal} aula(s)."),
                ("Margem semanal teórica: " f"{margem} aula(s)."),
            ]
        )

        relatorio.adicionar(
            DiagnosticoUtil.criar_item(
                categoria="Restrição",
                titulo=(f"{professor} — " "máximo diário"),
                descricao=descricao,
                criticidade=criticidade,
                sugestoes=[
                    ("Revisar o limite máximo " "diário do professor."),
                    ("Distribuir a carga em mais " "dias da semana."),
                    (
                        "Redistribuir parte da carga "
                        "quando o limite não puder "
                        "ser flexibilizado."
                    ),
                ],
            )
        )
