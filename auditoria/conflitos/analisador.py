"""
Analisador do motor de conflitos.
"""

from __future__ import annotations

from .matriz_professor import MatrizProfessorBuilder
from .regras import RegraDisponibilidade


class AnalisadorConflitos:
    """
    Aplica as regras do motor de conflitos sobre
    todas as posições da matriz do professor.
    """

    def __init__(self, contexto):

        self.contexto = contexto

        self.regras = (RegraDisponibilidade(contexto),)

    def analisar(
        self,
        professor: str,
        turma: str,
    ):

        matriz = MatrizProfessorBuilder(self.contexto).construir(
            professor,
            turma,
        )

        for posicao in matriz.posicoes:

            posicao.utilizavel = True
            posicao.motivos.clear()

            for regra in self.regras:

                resultado = regra.avaliar(
                    professor,
                    posicao,
                )

                if not resultado.bloqueado:
                    continue

                posicao.utilizavel = False

                if resultado.motivo and resultado.motivo not in posicao.motivos:
                    posicao.motivos.append(resultado.motivo)

        return matriz
