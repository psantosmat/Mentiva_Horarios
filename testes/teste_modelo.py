"""
Teste do modelo de otimização.
"""

from ortools.sat.python import cp_model

from solver.modelo import ModeloHorario


def executar() -> None:
    modelo_horario = ModeloHorario()

    print(isinstance(modelo_horario.modelo, cp_model.CpModel))


if __name__ == "__main__":
    executar()