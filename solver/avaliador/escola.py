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
