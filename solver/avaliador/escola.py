"""
Avaliador global da escola.
"""


class AvaliadorEscola:
    """
    Avalia indicadores considerando todas as
    turmas da escola simultaneamente.
    """

    def __init__(
        self,
        grades: dict,
        lotacoes: dict | None = None,
    ) -> None:

        self.grades = grades
        self.lotacoes = lotacoes or {}

    @property
    def turmas(self) -> list[str]:
        """
        Retorna as turmas ordenadas.
        """

        return sorted(self.grades.keys())

    def quantidade_turmas(self) -> int:
        """
        Retorna o número de turmas avaliadas.
        """

        return len(self.grades)

    def quantidade_aulas(self) -> int:
        """
        Retorna o total de aulas existentes
        em todas as turmas.
        """

        total = 0

        for grade in self.grades.values():
            for aulas_dia in grade.values():
                total += len(aulas_dia)

        return total

    def media_aulas_por_turma(self) -> float:
        """
        Retorna a média de aulas por turma.
        """

        if not self.grades:
            return 0.0

        return self.quantidade_aulas() / self.quantidade_turmas()
