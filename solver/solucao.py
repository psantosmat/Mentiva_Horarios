"""
Representa uma solução encontrada pelo solver.
"""


class Solucao:

    def __init__(self, grades):
        self.grades = grades

    def turma(self, nome):
        return self.grades[nome]

    def professores(self):
        """
        Retorna a grade individual dos professores.
        """

        resultado = {}

        for turma, grade in self.grades.items():

            for dia, aulas in grade.items():

                for aula, professor in aulas.items():

                    resultado.setdefault(professor, {})
                    resultado[professor].setdefault(dia, {})

                    resultado[professor][dia][aula] = turma

        return resultado