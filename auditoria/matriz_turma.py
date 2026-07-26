"""
Matriz de horários utilizada pelas auditorias inteligentes.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class CelulaHorario:
    """
    Representa uma posição da grade da turma.
    """

    dia: str
    aula: int
    livre: bool = True
    motivo: str | None = None
    professor: str | None = None


class MatrizTurma:
    """
    Mantém a matriz de horários de uma turma.
    """

    def __init__(self, contexto, turma):

        self.contexto = contexto
        self.turma = turma

        self._matriz = {
            (dia, aula): CelulaHorario(
                dia=dia,
                aula=aula,
            )
            for dia in contexto.dias
            for aula in contexto.aulas
        }

    def bloquear(
        self,
        dia,
        aula,
        motivo,
        professor=None,
    ):

        celula = self._matriz[(dia, aula)]

        celula.livre = False
        celula.motivo = motivo
        celula.professor = professor

    def liberar(
        self,
        dia,
        aula,
    ):

        celula = self._matriz[(dia, aula)]

        celula.livre = True
        celula.motivo = None
        celula.professor = None

    def esta_livre(
        self,
        dia,
        aula,
    ) -> bool:

        return self._matriz[(dia, aula)].livre

    def celula(
        self,
        dia,
        aula,
    ) -> CelulaHorario:

        return self._matriz[(dia, aula)]

    def livres(self):

        return [c for c in self._matriz.values() if c.livre]

    def bloqueadas(self):

        return [c for c in self._matriz.values() if not c.livre]

    def total_livres(self):

        return len(self.livres())

    def total_bloqueadas(self):

        return len(self.bloqueadas())

    def imprimir(self):

        print()
        print(f"Turma {self.turma}")

        for dia in self.contexto.dias:

            linha = f"{dia:>3} "

            for aula in self.contexto.aulas:

                celula = self.celula(
                    dia,
                    aula,
                )

                linha += " . " if celula.livre else " X "

            print(linha)
