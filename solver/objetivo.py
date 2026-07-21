"""
Função objetivo do solver.

Centraliza todas as penalizações (soft constraints),
permitindo que o CP-SAT escolha a melhor grade possível.
"""

from ortools.sat.python import cp_model


class FuncaoObjetivo:
    """
    Registra e aplica as penalizações do modelo.
    """

    def __init__(self, gerador) -> None:
        self.gerador = gerador
        self.modelo: cp_model.CpModel = gerador.modelo

        self.penalidades: list[
            tuple[cp_model.LinearExpr, int]
        ] = []

    def adicionar(
        self,
        variavel: cp_model.LinearExpr,
        peso: int = 1,
    ) -> None:
        """
        Registra uma variável ou expressão de penalização.
        """
        if peso <= 0:
            raise ValueError(
                "O peso da penalização deve ser maior que zero."
            )

        self.penalidades.append(
            (variavel, peso)
        )

    def aplicar(self) -> None:
        """
        Monta e aplica a função objetivo do modelo.
        """
        if not self.penalidades:
            return

        expressao_objetivo = sum(
            variavel * peso
            for variavel, peso in self.penalidades
        )

        self.modelo.minimize(
            expressao_objetivo
        )