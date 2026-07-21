"""
Modelo de Lotação.
"""


class Lotacao:
    """
    Representa a lotação de um professor em uma turma.
    """

    def __init__(
        self,
        turma: str,
        professor: str,
        quantidade: int,
    ) -> None:
        self.turma = turma
        self.professor = professor
        self.quantidade = quantidade

    def to_dict(self) -> dict:
        """
        Converte a lotação para dicionário.
        """
        return {
            "turma": self.turma,
            "professor": self.professor,
            "quantidade": self.quantidade,
        }

    @classmethod
    def from_dict(
        cls,
        dados: dict,
    ) -> "Lotacao":
        """
        Cria uma lotação a partir de um dicionário.
        """
        return cls(
            turma=dados["turma"],
            professor=dados["professor"],
            quantidade=dados["quantidade"],
        )

    def __repr__(self) -> str:
        """
        Representação técnica do objeto.
        """
        return (
            "Lotacao("
            f"turma='{self.turma}', "
            f"professor='{self.professor}', "
            f"quantidade={self.quantidade}"
            ")"
        )

    def __str__(self) -> str:
        """
        Representação amigável.
        """
        return (
            f"{self.professor} - "
            f"{self.quantidade} aulas"
        )