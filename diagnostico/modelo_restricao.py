"""
Modelo interno utilizado pelos
analisadores de restrições.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class AnaliseRestricao:
    """
    Representa uma análise estruturada
    de uma restrição do modelo.
    """

    professor: str

    tipo: str

    criticidade: int

    impacto: str

    descricao: str

    sugestoes: list[str] = field(
        default_factory=list,
    )

    metadados: dict[str, object] = field(
        default_factory=dict,
    )

    @property
    def titulo(
        self,
    ) -> str:
        """
        Título utilizado no relatório.
        """

        return f"{self.professor} — {self.tipo}"
