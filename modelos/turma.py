"""
Modelo de Turma.
"""


class Turma:

    def __init__(
        self,
        codigo: str,
        nome: str,
        professor_base: str,
    ) -> None:

        self.codigo = codigo
        self.nome = nome
        self.professor_base = professor_base

    def __str__(self) -> str:
        return self.nome