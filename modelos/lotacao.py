"""
Modelo de Lotação.
"""


class Lotacao:

    def __init__(
        self,
        turma: str,
        professor: str,
        quantidade: int,
    ) -> None:

        self.turma = turma
        self.professor = professor
        self.quantidade = quantidade

    def __str__(self) -> str:
        return (
            f"{self.professor} - "
            f"{self.quantidade} aulas"
        )