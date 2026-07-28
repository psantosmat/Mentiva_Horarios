"""
Avaliação dos movimentos do otimizador.
"""

from solver.avaliador.escola import AvaliadorEscola


class AvaliadorMovimentos:
    """
    Compara a qualidade de dois conjuntos de horários
    e informa se o movimento candidato trouxe melhoria.
    """

    @staticmethod
    def calcular_pontuacao(
        horarios: dict,
    ) -> int:
        """
        Calcula a pontuação global dos horários.
        """

        avaliador = AvaliadorEscola(horarios)

        return avaliador.pontuacao_total()

    @classmethod
    def melhorou(
        cls,
        horarios_atuais: dict,
        horarios_candidatos: dict,
    ) -> bool:
        """
        Retorna True quando os horários candidatos
        possuem pontuação menor que os horários atuais.
        """

        pontuacao_atual = cls.calcular_pontuacao(horarios_atuais)

        pontuacao_candidata = cls.calcular_pontuacao(horarios_candidatos)

        return pontuacao_candidata < pontuacao_atual
