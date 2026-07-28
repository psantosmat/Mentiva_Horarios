"""
Busca Local Inteligente.
"""

from copy import deepcopy

from otimizador.auditoria.auditor_pre_validacao import (
    AuditorPreValidacao,
)
from otimizador.movimentos.compactacao_blocos import (
    MovimentoCompactacaoBlocos,
)
from otimizador.movimentos.troca_dentro_turma import (
    MovimentoTrocaDentroTurma,
)
from solver.validador_escola import ValidadorEscola


class BuscaLocal:
    """
    Executa melhorias sobre uma grade.
    """

    def __init__(
        self,
        gerador,
        grades,
        avaliador,
    ) -> None:

        self.gerador = gerador
        self.grades = deepcopy(grades)
        self.avaliador = avaliador

    def executar(self):
        """
        Executa todos os operadores de busca local
        e retorna a melhor solução encontrada.

        Cada movimento é aplicado sobre a melhor
        grade encontrada até aquele momento.
        """

        AuditorPreValidacao.limpar()

        movimentos = [
            MovimentoTrocaDentroTurma(),
            MovimentoCompactacaoBlocos(),
        ]

        melhor_grade = deepcopy(self.grades)

        melhor_pontuacao = self.avaliador.__class__(
            grades=melhor_grade,
            lotacoes=self.gerador.lotacoes,
        ).pontuacao_total()

        print()
        print("=" * 60)
        print("BUSCA LOCAL")
        print("=" * 60)
        print(
            "Pontuação inicial:",
            melhor_pontuacao,
        )
        print(
            "Movimentos:",
            len(movimentos),
        )
        print("=" * 60)

        for movimento in movimentos:

            nome_movimento = movimento.__class__.__name__

            print()
            print(
                "Executando:",
                nome_movimento,
            )

            grade_base = deepcopy(melhor_grade)

            nova_grade = movimento.aplicar(
                grades=grade_base,
                lotacoes=self.gerador.lotacoes,
            )

            if nova_grade is None:
                print("O movimento não retornou " "uma grade.")
                continue

            grade_candidata = deepcopy(nova_grade)

            validador = ValidadorEscola(
                grades=grade_candidata,
                lotacoes=self.gerador.lotacoes,
            )

            grade_valida = validador.executar()

            if not grade_valida:
                print("Movimento candidato rejeitado.")

                print("A grade produzida violou " "uma ou mais regras.")

                continue

            pontuacao = self.avaliador.__class__(
                grades=grade_candidata,
                lotacoes=(self.gerador.lotacoes),
            ).pontuacao_total()

            print(
                "Pontuação obtida:",
                pontuacao,
            )

            if pontuacao < melhor_pontuacao:

                melhoria = melhor_pontuacao - pontuacao

                melhor_grade = deepcopy(grade_candidata)

                melhor_pontuacao = pontuacao

                print(">>> Nova melhor solução.")

                print(
                    "Melhoria:",
                    melhoria,
                    "ponto(s)",
                )

            else:
                print("Movimento descartado: " "não houve melhoria.")

        print()
        print("=" * 60)
        print("FIM DA BUSCA LOCAL")
        print("=" * 60)
        print(
            "Melhor pontuação:",
            melhor_pontuacao,
        )
        print("=" * 60)

        AuditorPreValidacao.imprimir()

        return deepcopy(melhor_grade)
