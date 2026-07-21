"""
Auditoria de qualidade da grade gerada.
"""


class AuditorQualidade:
    """
    Analisa a qualidade pedagógica da solução.
    """

    DIAS = ("SEG", "TER", "QUA", "QUI", "SEX")
    AULAS = range(1, 8)

    def __init__(self, grades):
        self.grades = grades

    def aulas_por_professor(self):
        """
        Retorna a distribuição semanal de cada professor.
        """
        distribuicao = {}

        for turma, grade in self.grades.items():
            for dia, aulas in grade.items():
                for _, professor in aulas.items():

                    if professor not in distribuicao:
                        distribuicao[professor] = {
                            d: 0 for d in self.DIAS
                        }

                    distribuicao[professor][dia] += 1

        return distribuicao

    def professores_com_aula_isolada(self):
        """
        Detecta professores que trabalham apenas uma aula em um dia.
        """
        resultado = []

        distribuicao = self.aulas_por_professor()

        for professor, dias in distribuicao.items():
            for dia, quantidade in dias.items():
                if quantidade == 1:
                    resultado.append((professor, dia))

        return resultado

    def professores_acima_limite(
        self,
        limite=6,
    ):
        """
        Detecta excesso de aulas por dia.
        """
        resultado = []

        distribuicao = self.aulas_por_professor()

        for professor, dias in distribuicao.items():
            for dia, quantidade in dias.items():
                if quantidade > limite:
                    resultado.append(
                        (
                            professor,
                            dia,
                            quantidade,
                        )
                    )

        return resultado

    def resumo(self):
        """
        Exibe um resumo da qualidade da solução.
        """
        distribuicao = self.aulas_por_professor()

        print("\n===== AUDITORIA DE QUALIDADE =====\n")

        for professor in sorted(distribuicao):
            texto = " | ".join(
                f"{dia}:{distribuicao[professor][dia]}"
                for dia in self.DIAS
            )
            print(f"{professor:20} {texto}")

        print("\nAulas isoladas:")

        for professor, dia in self.professores_com_aula_isolada():
            print(f" - {professor} ({dia})")

        excesso = self.professores_acima_limite()

        if excesso:
            print("\nExcesso diário:")
            for professor, dia, qtd in excesso:
                print(
                    f" - {professor}: {dia} ({qtd})"
                )
        else:
            print("\nNenhum excesso diário encontrado.")