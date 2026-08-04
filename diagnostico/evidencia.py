"""
Modelo de evidência utilizado pela inteligência
explicativa do Mentiva.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Evidencia:
    """
    Representa um fato identificado durante
    a análise do modelo de horários.
    """

    categoria: str
    entidade: str
    tipo: str
    descricao: str
    criticidade: int
    sugestoes: list[str] = field(
        default_factory=list,
    )
    metadados: dict[str, object] = field(
        default_factory=dict,
    )

    def __post_init__(
        self,
    ) -> None:
        """
        Normaliza e valida os dados da evidência.
        """

        self.categoria = self.categoria.strip()
        self.entidade = self.entidade.strip()
        self.tipo = self.tipo.strip()
        self.descricao = self.descricao.strip()

        self.sugestoes = [
            sugestao.strip() for sugestao in self.sugestoes if sugestao.strip()
        ]

        if not self.categoria:
            raise ValueError("A categoria da evidência " "não pode ficar vazia.")

        if not self.entidade:
            raise ValueError("A entidade da evidência " "não pode ficar vazia.")

        if not self.tipo:
            raise ValueError("O tipo da evidência " "não pode ficar vazio.")

        if not self.descricao:
            raise ValueError("A descrição da evidência " "não pode ficar vazia.")

        if not 0 <= self.criticidade <= 100:
            raise ValueError("A criticidade deve estar " "entre 0 e 100.")

    @property
    def critica(
        self,
    ) -> bool:
        """
        Indica se a evidência possui
        criticidade elevada.
        """

        return self.criticidade >= 80

    @property
    def possui_sugestoes(
        self,
    ) -> bool:
        """
        Indica se existem sugestões associadas.
        """

        return bool(
            self.sugestoes,
        )

    def obter_metadado(
        self,
        chave: str,
        padrao: object | None = None,
    ) -> object | None:
        """
        Retorna um metadado associado à evidência.
        """

        return self.metadados.get(
            chave,
            padrao,
        )

