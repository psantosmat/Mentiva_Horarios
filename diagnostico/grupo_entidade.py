"""
Modelo que representa um agrupamento de
evidências pertencentes à mesma entidade.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from diagnostico.evidencia import Evidencia


@dataclass(slots=True)
class GrupoEntidade:
    """
    Agrupa todas as evidências referentes
    a uma mesma entidade do modelo.
    """

    entidade: str

    evidencias: list[Evidencia] = field(
        default_factory=list,
    )

    relacionamentos: set[str] = field(
        default_factory=set,
    )

    dependencias: set[str] = field(
        default_factory=set,
    )

    def __post_init__(
        self,
    ) -> None:
        """
        Normaliza os dados.
        """

        self.entidade = self.entidade.strip()

        if not self.entidade:
            raise ValueError("A entidade não pode ficar vazia.")

    def adicionar(
        self,
        evidencia: Evidencia,
    ) -> None:
        """
        Adiciona uma evidência ao grupo.
        """

        self.evidencias.append(
            evidencia,
        )

    def adicionar_relacionamento(
        self,
        entidade: str,
    ) -> None:
        """
        Adiciona um relacionamento com outra
        entidade.
        """

        entidade = entidade.strip()

        if entidade:
            self.relacionamentos.add(
                entidade,
            )

    def adicionar_dependencia(
        self,
        dependencia: str,
    ) -> None:
        """
        Adiciona uma dependência lógica.
        """

        dependencia = dependencia.strip()

        if dependencia:
            self.dependencias.add(
                dependencia,
            )

    @property
    def quantidade(
        self,
    ) -> int:
        """
        Quantidade de evidências.
        """

        return len(
            self.evidencias,
        )

    @property
    def criticidade_maxima(
        self,
    ) -> int:
        """
        Maior criticidade encontrada.
        """

        if not self.evidencias:
            return 0

        return max(evidencia.criticidade for evidencia in self.evidencias)

    @property
    def criticidade_media(
        self,
    ) -> float:
        """
        Criticidade média das evidências.
        """

        if not self.evidencias:
            return 0.0

        return (
            sum(evidencia.criticidade for evidencia in self.evidencias)
            / self.quantidade
        )

    @property
    def categorias(
        self,
    ) -> set[str]:
        """
        Categorias presentes no grupo.
        """

        return {evidencia.categoria for evidencia in self.evidencias}

    @property
    def tipos(
        self,
    ) -> set[str]:
        """
        Tipos de evidências presentes.
        """

        return {evidencia.tipo for evidencia in self.evidencias}

    @property
    def possui_evidencias(
        self,
    ) -> bool:
        """
        Indica se o grupo possui evidências.
        """

        return bool(
            self.evidencias,
        )

    @property
    def quantidade_relacionamentos(
        self,
    ) -> int:
        """
        Quantidade de relacionamentos.
        """

        return len(
            self.relacionamentos,
        )

    @property
    def quantidade_dependencias(
        self,
    ) -> int:
        """
        Quantidade de dependências.
        """

        return len(
            self.dependencias,
        )
