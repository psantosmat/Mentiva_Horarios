"""
Modelo de uma aula da grade horária.
"""


class Aula:

    def __init__(
        self,
        turma: str,
        dia: str,
        horario: int,
        componente: str,
        professor: str,
    ) -> None:

        self.turma = turma
        self.dia = dia
        self.horario = horario
        self.componente = componente
        self.professor = professor

    def to_dict(self):

        return {
            "turma": self.turma,
            "dia": self.dia,
            "horario": self.horario,
            "componente": self.componente,
            "professor": self.professor,
        }

    @classmethod
    def from_dict(cls, dados):

        return cls(
            turma=dados["turma"],
            dia=dados["dia"],
            horario=dados["horario"],
            componente=dados["componente"],
            professor=dados["professor"],
        )

    def __repr__(self):

        return (
            "Aula("
            f"turma='{self.turma}', "
            f"dia='{self.dia}', "
            f"horario={self.horario}, "
            f"componente='{self.componente}', "
            f"professor='{self.professor}')"
        )

    def __str__(self):

        return (
            f"{self.turma} | "
            f"{self.dia} {self.horario}ª | "
            f"{self.componente} | "
            f"{self.professor}"
        )