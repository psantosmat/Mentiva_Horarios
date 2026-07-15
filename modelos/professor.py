"""
Modelo de Professor.
"""


class Professor:

    def __init__(
        self,
        nome: str,
        tipo: str,
    ) -> None:

        self.nome = nome
        self.tipo = tipo

    @property
    def base(self) -> bool:
        return self.tipo == "base"

    @property
    def especialista(self) -> bool:
        return self.tipo == "especialista"

    def __str__(self) -> str:
        return self.nome