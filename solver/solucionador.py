"""
Solucionador do modelo de horários.
"""

from ortools.sat.python import cp_model

from solver.modelo import ModeloHorario


class SolucionadorHorario:
    """
    Executa a resolução do modelo CP-SAT.
    """

    def __init__(self) -> None:
        self._solver = cp_model.CpSolver()
        self._solver.parameters.max_time_in_seconds = 5.0
        self._solver.parameters.num_search_workers = 1

    def resolver(self, modelo_horario: ModeloHorario):
        """
        Resolve o modelo e retorna o status.
        """
        return self._solver.Solve(modelo_horario.modelo)

    @property
    def solver(self) -> cp_model.CpSolver:
        """
        Retorna o solucionador CP-SAT.
        """
        return self._solver