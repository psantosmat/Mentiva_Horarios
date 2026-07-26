"""
Constrói a matriz semanal de um professor em uma turma.
"""

from auditoria.contexto import ContextoAuditoria

from .modelos import (
    MatrizProfessorTurma,
    PosicaoHorario,
    ResultadoPosicao,
)


class MatrizProfessorBuilder:
    """
    Constrói a matriz semanal de um professor
    para uma turma específica.
    """

    def __init__(
        self,
        contexto: ContextoAuditoria,
    ) -> None:
        self.contexto = contexto

    def construir(
        self,
        professor: str,
        turma: str,
    ) -> MatrizProfessorTurma:

        matriz = MatrizProfessorTurma(
            professor=professor,
            turma=turma,
        )

        for dia, aula in self.contexto.horarios_semanais():

            matriz.posicoes.append(
                ResultadoPosicao(
                    posicao=PosicaoHorario(
                        turma=turma,
                        dia=dia,
                        aula=aula,
                    )
                )
            )

        return matriz
