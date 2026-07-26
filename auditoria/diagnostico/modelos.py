"""
Modelos do módulo de diagnóstico.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ItemRankingProfessor:
    """
    Item do ranking de viabilidade dos professores.
    """

    professor: str
    turma: str

    indice_viabilidade: float
    classificacao: str

    carga_necessaria: int
    carga_alocada: int
    carga_restante: int

    posicoes_livres: int
    posicoes_bloqueadas: int
