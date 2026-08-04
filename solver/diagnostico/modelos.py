"""
Modelos utilizados pelo diagnóstico
de inviabilidade do solver.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Gargalo:
    """
    Representa um problema encontrado
    durante a análise de inviabilidade.
    """

    tipo: str
    titulo: str
    descricao: str

    criticidade: int = 0

    sugestoes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class DiagnosticoSolver:
    """
    Resultado completo da análise
    de inviabilidade.
    """

    gargalos: list[Gargalo] = field(default_factory=list)

    def adicionar(
        self,
        gargalo: Gargalo,
    ) -> None:

        self.gargalos.append(gargalo)

    @property
    def possui_gargalos(
        self,
    ) -> bool:

        return bool(self.gargalos)

    @property
    def quantidade(
        self,
    ) -> int:

        return len(self.gargalos)

    def ordenar(
        self,
    ) -> None:
        """
        Ordena do mais crítico
        para o menos crítico.
        """

        self.gargalos.sort(
            key=lambda g: g.criticidade,
            reverse=True,
        )
