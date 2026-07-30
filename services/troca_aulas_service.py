"""
Serviço responsável pela troca de aulas.
"""

from copy import deepcopy

from modelos import AulaSelecionada
from services.validador_grade import ValidadorGrade


class TrocaAulasService:
    """
    Executa a troca entre duas posições
    da grade de horários.
    """

    def trocar(
        self,
        grades,
        aula_origem,
        aula_destino,
    ) -> list[str]:
        """
        Realiza a troca entre duas aulas, validando
        a grade antes de aplicar a alteração.
        """

        nova_grade = deepcopy(grades)

        professor_origem = nova_grade[
            aula_origem.turma
        ][
            aula_origem.dia
        ][
            aula_origem.aula
        ]

        professor_destino = nova_grade[
            aula_destino.turma
        ][
            aula_destino.dia
        ][
            aula_destino.aula
        ]

        nova_grade[
            aula_origem.turma
        ][
            aula_origem.dia
        ][
            aula_origem.aula
        ] = professor_destino

        nova_grade[
            aula_destino.turma
        ][
            aula_destino.dia
        ][
            aula_destino.aula
        ] = professor_origem

        erros = ValidadorGrade().validar(
            nova_grade,
        )

        if erros:
            return erros

        grades.clear()
        grades.update(nova_grade)

        return []
