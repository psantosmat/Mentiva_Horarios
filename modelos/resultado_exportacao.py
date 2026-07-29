"""
Modelo de retorno das exportações.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ResultadoExportacao:
    """
    Representa o resultado de uma exportação.
    """

    sucesso: bool
    mensagem: str
    arquivos_gerados: int
    destino: str
    tempo_execucao: float
