from ortools.sat.python import cp_model

print("1")

modelo = cp_model.CpModel()

print("2")

x = modelo.NewBoolVar("x")

print("3")

modelo.Add(x == 1)

print("4")

solver = cp_model.CpSolver()

print("5")

status = solver.Solve(modelo)

print("6")

print(status)
print(solver.Value(x))
