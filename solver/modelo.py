"""
Modelo de otimização do gerador de horários.
"""

from ortools.sat.python import cp_model


class ModeloHorario:
    """
    Encapsula o modelo CP-SAT do OR-Tools.
    """

    def __init__(self) -> None:
        """
        Inicializa o modelo de otimização.
        """
        self._modelo = cp_model.CpModel()

    @property
    def modelo(self) -> cp_model.CpModel:
        """
        Retorna o modelo CP-SAT.
        """
        return self._modelo