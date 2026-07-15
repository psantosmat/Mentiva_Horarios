"""
Modelo de Restrição.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Restricao:
    """
    Representa uma restrição de disponibilidade de um professor.
    """

    id: int
    professor_id: int
    dia_semana: str
    aula_inicial: int
    aula_final: int
    disponivel: bool = True

    def __str__(self) -> str:
        return (
            f"{self.dia_semana} "
            f"{self.aula_inicial}ª-{self.aula_final}ª "
            f"{'Disponível' if self.disponivel else 'Indisponível'}"
        )