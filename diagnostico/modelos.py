"""
Modelos utilizados pelo módulo de diagnóstico.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class DiagnosticoItem:
    """
    Representa um item encontrado durante
    o diagnóstico do modelo.
    """

    categoria: str
    titulo: str
    descricao: str
    criticidade: int
    impacto: str
    sugestoes: list[str] = field(
        default_factory=list,
    )

    def __post_init__(
        self,
    ) -> None:
        """
        Normaliza e valida os dados do item.
        """

        self.categoria = self.categoria.strip()
        self.titulo = self.titulo.strip()
        self.descricao = self.descricao.strip()
        self.impacto = self.impacto.strip().upper()

        self.sugestoes = [
            sugestao.strip() for sugestao in self.sugestoes if sugestao.strip()
        ]

        if not self.categoria:
            raise ValueError("A categoria do diagnóstico " "não pode ficar vazia.")

        if not self.titulo:
            raise ValueError("O título do diagnóstico " "não pode ficar vazio.")

        if not self.descricao:
            raise ValueError("A descrição do diagnóstico " "não pode ficar vazia.")

        if not 0 <= self.criticidade <= 100:
            raise ValueError("A criticidade deve estar " "entre 0 e 100.")

        impactos_validos = {
            "BAIXO",
            "MÉDIO",
            "ALTO",
            "CRÍTICO",
        }

        if self.impacto not in impactos_validos:
            raise ValueError("O impacto deve ser BAIXO, " "MÉDIO, ALTO ou CRÍTICO.")

    @property
    def critico(
        self,
    ) -> bool:
        """
        Indica se o item possui criticidade alta.
        """

        return self.criticidade >= 80

    @property
    def possui_sugestoes(
        self,
    ) -> bool:
        """
        Indica se o item possui sugestões.
        """

        return bool(self.sugestoes)


@dataclass(slots=True)
class RelatorioDiagnostico:
    """
    Representa o resultado completo do
    diagnóstico do modelo.
    """

    itens: list[DiagnosticoItem] = field(
        default_factory=list,
    )

    informacoes: list[str] = field(
        default_factory=list,
    )

    def adicionar(
        self,
        item: DiagnosticoItem,
    ) -> None:
        """
        Adiciona um item ao relatório.
        """

        self.itens.append(item)

    def adicionar_informacao(
        self,
        mensagem: str,
    ) -> None:
        """
        Adiciona uma informação geral
        ao relatório.
        """

        mensagem = mensagem.strip()

        if mensagem:
            self.informacoes.append(
                mensagem,
            )

    def estender(
        self,
        itens: list[DiagnosticoItem],
    ) -> None:
        """
        Adiciona vários itens ao relatório.
        """

        self.itens.extend(
            itens,
        )

    def ordenar(
        self,
    ) -> None:
        """
        Ordena os itens por criticidade
        e, em caso de empate, pelo título.
        """

        self.itens.sort(
            key=lambda item: (
                -item.criticidade,
                item.titulo.casefold(),
            ),
        )

    @property
    def possui_problemas(
        self,
    ) -> bool:
        """
        Indica se existem problemas.
        """

        return bool(self.itens)

    @property
    def quantidade(
        self,
    ) -> int:
        """
        Retorna a quantidade de itens.
        """

        return len(self.itens)

    @property
    def quantidade_criticos(
        self,
    ) -> int:
        """
        Retorna a quantidade de itens críticos.
        """

        return sum(1 for item in self.itens if item.critico)

    @property
    def criticidade_maxima(
        self,
    ) -> int:
        """
        Retorna a maior criticidade registrada.
        """

        if not self.itens:
            return 0

        return max(item.criticidade for item in self.itens)
