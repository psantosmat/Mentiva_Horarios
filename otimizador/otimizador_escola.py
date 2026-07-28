"""
Otimizador global dos horários da escola.
"""

from copy import deepcopy

from otimizador.busca_local import BuscaLocal
from solver.avaliador import AvaliadorEscola
from solver.escola import GeradorEscola


class OtimizadorEscola:
    """
    Responsável por executar ciclos de otimização
    sobre o horário completo da escola.
    """

    def __init__(
        self,
        lotacoes: dict[str, dict[str, int]],
    ) -> None:

        self.lotacoes = deepcopy(lotacoes)

        self.melhor_grade = None
        self.melhor_pontuacao = None
        self.solucoes_encontradas = []

    def gerar_solucao(
        self,
        solucoes_proibidas: (
            list[
                dict[
                    str,
                    dict[
                        str,
                        dict[int, str],
                    ],
                ]
            ]
            | None
        ) = None,
    ):
        """
        Gera uma solução completa para a escola,
        podendo impedir soluções já encontradas.
        """

        gerador = GeradorEscola(
            lotacoes=self.lotacoes,
        )

        return gerador.resolver(
            solucoes_proibidas=solucoes_proibidas,
        )

    def avaliar(self, grades):
        """
        Calcula a pontuação da solução.
        """

        avaliador = AvaliadorEscola(
            grades=grades,
            lotacoes=self.lotacoes,
        )

        return avaliador.pontuacao_total()

    def executar_busca_local_iterativa(
        self,
        grades,
        limite_iteracoes: int = 50,
    ):
        """
        Executa a busca local repetidamente até que
        nenhuma nova melhoria seja encontrada.

        O limite de iterações evita ciclos ou uma
        execução indefinida por erro de implementação.
        """

        grade_atual = deepcopy(grades)
        pontuacao_atual = self.avaliar(grade_atual)

        print()
        print("=" * 60)
        print("BUSCA LOCAL ITERATIVA")
        print("=" * 60)
        print(f"Pontuação inicial: " f"{pontuacao_atual}")
        print(f"Limite de iterações: " f"{limite_iteracoes}")
        print("=" * 60)

        for numero_iteracao in range(
            1,
            limite_iteracoes + 1,
        ):

            print()
            print("=" * 60)
            print(f"ITERAÇÃO DA BUSCA LOCAL " f"{numero_iteracao}")
            print("=" * 60)
            print(f"Pontuação atual: " f"{pontuacao_atual}")

            gerador_busca_local = GeradorEscola(
                lotacoes=self.lotacoes,
            )

            avaliador_busca_local = AvaliadorEscola(
                grades=grade_atual,
                lotacoes=self.lotacoes,
            )

            busca_local = BuscaLocal(
                gerador=gerador_busca_local,
                grades=grade_atual,
                avaliador=avaliador_busca_local,
            )

            nova_grade = busca_local.executar()

            nova_pontuacao = self.avaliar(nova_grade)

            print()
            print(f"Pontuação após a iteração: " f"{nova_pontuacao}")

            if nova_pontuacao >= pontuacao_atual:

                print("Nenhuma nova melhoria encontrada.")

                print("Busca local iterativa encerrada.")

                break

            melhoria = pontuacao_atual - nova_pontuacao

            grade_atual = deepcopy(nova_grade)

            pontuacao_atual = nova_pontuacao

            print(f">>> Melhoria aplicada: " f"-{melhoria} ponto(s)")

        else:

            print()
            print("Limite máximo de iterações " "atingido.")

        print()
        print("=" * 60)
        print("RESULTADO DA BUSCA LOCAL ITERATIVA")
        print("=" * 60)
        print(f"Pontuação final: " f"{pontuacao_atual}")
        print("=" * 60)

        return grade_atual

    def otimizar(
        self,
        tentativas: int = 10,
    ):
        """
        Gera várias soluções diferentes, mantém
        aquela que obtiver a menor pontuação e
        executa a busca local iterativa sobre ela.
        """

        self.melhor_grade = None
        self.melhor_pontuacao = None
        self.solucoes_encontradas = []

        for tentativa in range(
            1,
            tentativas + 1,
        ):

            print(f"Tentativa " f"{tentativa}/{tentativas}")

            grades = self.gerar_solucao(
                solucoes_proibidas=(self.solucoes_encontradas),
            )

            self.solucoes_encontradas.append(deepcopy(grades))

            pontuacao = self.avaliar(grades)

            print(f"Pontuação: " f"{pontuacao}")

            if self.melhor_pontuacao is None or pontuacao < self.melhor_pontuacao:

                self.melhor_grade = deepcopy(grades)

                self.melhor_pontuacao = pontuacao

                print(">>> Nova melhor solução " "encontrada!")

        if self.melhor_grade is None:
            raise RuntimeError("Nenhuma solução foi encontrada.")

        self.melhor_grade = self.executar_busca_local_iterativa(
            grades=self.melhor_grade,
        )

        self.melhor_pontuacao = self.avaliar(self.melhor_grade)

        return self.melhor_grade
