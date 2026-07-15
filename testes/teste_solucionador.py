"""
Teste do solucionador de horários.
"""

from ortools.sat.python import cp_model

from solver.modelo import ModeloHorario
from solver.solucionador import SolucionadorHorario


def executar() -> None:
    print("Iniciando teste...")

    modelo_horario = ModeloHorario()

    variavel = modelo_horario.modelo.NewBoolVar("teste")
    modelo_horario.modelo.Add(variavel == 1)

    solucionador = SolucionadorHorario()

    print("Modelo e solucionador criados.")

    status = solucionador.resolver(modelo_horario)

    print("Status:", solucionador.solver.StatusName(status))
    print("Valor:", solucionador.solver.Value(variavel))
    print("Solução ótima:", status == cp_model.OPTIMAL)


if __name__ == "__main__":
    executar()