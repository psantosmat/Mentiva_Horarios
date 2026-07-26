"""
Pesos utilizados pela função objetivo.

Todos os pesos da otimização devem ser
definidos neste arquivo.
"""


class Pesos:
    """
    Pesos da função objetivo.
    """

    # Muito importantes

    PP_BASE = 1000

    # Importantes

    AULA_ISOLADA = 500
    JANELA = 300
    TROCA_PROFESSOR = 200

    # Médias

    DISTRIBUICAO = 100
    CONSECUTIVAS = 50

    # Baixas

    PREFERENCIA = 10
