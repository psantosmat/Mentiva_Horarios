"""
Serviço de geração de horários.
"""

from auditoria import (
    AuditorViabilidade,
    ContextoAuditoria,
)
from auditoria.formatador import FormatadorDiagnostico
from services.auditoria_service import AuditoriaService
from services.lotacao_service import LotacaoService
from solver.auditor import AuditorHorario
from solver.escola import GeradorEscola
from solver.gerador import GeradorHorario
from solver.validador_escola import ValidadorEscola
from diagnostico import MotorDiagnostico
from diagnostico.formatador import FormatadorDiagnostico

class HorarioService:
    """
    Coordena a geração e a auditoria dos horários.
    """

    @staticmethod
    def gerar_turma(
        codigo_turma: str,
    ):
        """
        Gera e audita o horário de uma turma.
        """

        lotacao_service = LotacaoService()

        lotacoes = lotacao_service.obter_lotacoes_para_geracao()

        if codigo_turma not in lotacoes:
            raise ValueError(
                f"A turma {codigo_turma} " "não possui lotação cadastrada."
            )

        lotacao = lotacoes[codigo_turma]

        gerador = GeradorHorario(
            lotacao,
        )

        grade = gerador.resolver()

        AuditorHorario.validar_grade(
            grade=grade,
            lotacao=lotacao,
        )

        return grade

    @staticmethod
    def gerar_escola():
        """
        Gera e audita os horários
        de toda a escola.
        """

        print(">>> HORÁRIO SERVICE EXECUTADO <<<")

        lotacao_service = LotacaoService()

        lotacoes = lotacao_service.obter_lotacoes_para_geracao()

        HorarioService._executar_auditoria_viabilidade(
            lotacoes,
        )

        HorarioService._imprimir_cargas_professores(
            lotacoes,
        )

        HorarioService._diagnosticar_turmas(
            lotacoes,
        )

        GeradorEscola.diagnosticar_restricoes(
            lotacoes,
        )

        gerador = GeradorEscola(
            lotacoes,
        )

        try:
            grades = gerador.resolver()

        except ValueError as erro:
            mensagem = str(erro)

            if "INVIÁVEL" not in mensagem.upper():
                raise

            contexto = ContextoAuditoria.criar(
                lotacoes=lotacoes,
            )

            motor_diagnostico = MotorDiagnostico(
                contexto,
            )

            relatorio_diagnostico = (
                motor_diagnostico.executar()
            )

            texto_diagnostico = (
                FormatadorDiagnostico.formatar(
                    relatorio_diagnostico,
                )
            )

            raise ValueError(
                (
                    "O solver não encontrou uma "
                    "solução viável.\n\n"
                    f"{texto_diagnostico}"
                )
            ) from erro

        validador_inicial = ValidadorEscola(
            grades=grades,
            lotacoes=lotacoes,
        )

        resultado_inicial = validador_inicial.executar()

        print()
        print("=" * 70)
        print("AUDITORIA IMEDIATAMENTE " "APÓS O SOLVER")
        print("=" * 70)
        print(f"Resultado: {resultado_inicial}")

        if validador_inicial.erros:
            for erro in validador_inicial.erros:
                print(
                    erro,
                )
        else:
            print("Grade válida antes " "da otimização.")

        print("=" * 70)

        resultado = AuditoriaService.auditar(
            grades,
            lotacoes,
        )

        print(">>> AUDITORIA DA GRADE " "EXECUTADA <<<")

        print(resultado.gerar_relatorio())

        if not resultado.sucesso:
            raise ValueError("A grade foi reprovada " "na auditoria.")

        return grades

    @staticmethod
    def _executar_auditoria_viabilidade(
        lotacoes: dict,
    ) -> None:
        """
        Executa a auditoria preventiva
        antes do solver.
        """

        contexto = ContextoAuditoria.criar(
            lotacoes=lotacoes,
        )

        auditor = AuditorViabilidade(
            contexto,
        )

        resultados = auditor.auditar()

        print("\n=== AUDITORIA DE VIABILIDADE ===")

        for resultado in resultados.values():
            status = "OK" if resultado.ok else "ERRO"

            print(f"{resultado.nome:20} " f"{status}")

            for informacao in resultado.informacoes:
                print(f"  {informacao}")

            for aviso in resultado.avisos:
                print(f"  AVISO — " f"{aviso.titulo}: " f"{aviso.descricao}")

            for erro in resultado.erros:
                print(f"  ERRO — " f"{erro.titulo}: " f"{erro.descricao}")

        print("=== FIM DA AUDITORIA " "DE VIABILIDADE ===\n")

        if not auditor.modelo_viavel(
            resultados,
        ):
            relatorio = FormatadorDiagnostico.formatar(
                resultados,
            )

            raise ValueError(
                relatorio,
            )

    @staticmethod
    def _imprimir_cargas_professores(
        lotacoes: dict,
    ) -> None:
        """
        Exibe a carga total
        de cada professor.
        """

        totais = {}

        for lotacao in lotacoes.values():
            for professor, carga in lotacao.items():
                totais[professor] = (
                    totais.get(
                        professor,
                        0,
                    )
                    + carga
                )

        print("\n=== CARGA TOTAL " "DOS PROFESSORES ===")

        for professor in sorted(totais):
            print(f"{professor:15} " f"{totais[professor]:2}")

    @staticmethod
    def _diagnosticar_turmas(
        lotacoes: dict,
    ) -> None:
        """
        Verifica individualmente
        a viabilidade das turmas.
        """

        print("\n=== DIAGNÓSTICO POR TURMA ===")

        for (
            codigo_turma,
            lotacao,
        ) in lotacoes.items():

            try:
                gerador_turma = GeradorEscola(
                    {
                        codigo_turma: lotacao,
                    }
                )

                gerador_turma.resolver()

                print(f"✓ Turma {codigo_turma}: " "VIÁVEL")

            except ValueError as erro:
                print(f"✗ Turma {codigo_turma}: " f"INVIÁVEL — {erro}")

        print("=== FIM DO DIAGNÓSTICO ===\n")
