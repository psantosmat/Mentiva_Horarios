"""
Responsável por exibir os resultados da auditoria de viabilidade.
"""


class RelatorioViabilidade:
    """
    Formata e imprime os resultados das auditorias.
    """

    @staticmethod
    def imprimir(resultados: dict) -> None:

        RelatorioViabilidade._capacidade_professores(resultados["capacidade_professor"])

        RelatorioViabilidade._capacidade_turmas(resultados["capacidade_turma"])

    @staticmethod
    def _capacidade_professores(resultado):

        print()
        print("=" * 60)
        print("CAPACIDADE DOS PROFESSORES")
        print("=" * 60)

        for item in resultado["detalhes"]:

            situacao = "OK"

            if not item["capacidade_suficiente"]:
                situacao = "INSUFICIENTE"

            print(
                f'{item["professor"]:15}'
                f'Carga={item["carga_total"]:2}   '
                f'Horários={item["horarios_disponiveis"]:2}   '
                f"{situacao}"
            )

    @staticmethod
    def _capacidade_turmas(resultado):

        print()
        print("=" * 60)
        print("CAPACIDADE POR TURMA")
        print("=" * 60)

        for turma in resultado["detalhes"]:

            print()
            print(f'Turma {turma["turma"]}')

            for professor in turma["professores"]:

                situacao = "OK"

                if not professor["suficiente"]:
                    situacao = "INSUFICIENTE"

                print(
                    f'   {professor["professor"]:15}'
                    f'Carga={professor["carga"]:2}   '
                    f'Horários={professor["horarios_disponiveis"]:2}   '
                    f"{situacao}"
                )
