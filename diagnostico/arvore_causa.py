"""
Modelos e estrutura da árvore de causa
do diagnóstico de inviabilidade.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from diagnostico.evidencia import Evidencia

@dataclass(slots=True)
class NoCausa:
    """
    Representa um nó da árvore de causa.
    """

    titulo: str
    descricao: str
    categoria: str
    criticidade: int
    filhos: list["NoCausa"] = field(
        default_factory=list,
    )

    def __post_init__(
        self,
    ) -> None:
        """
        Normaliza e valida os dados do nó.
        """

        self.titulo = self.titulo.strip()
        self.descricao = self.descricao.strip()
        self.categoria = self.categoria.strip()

        if not self.titulo:
            raise ValueError("O título do nó não pode ficar vazio.")

        if not self.descricao:
            raise ValueError("A descrição do nó não pode ficar vazia.")

        if not self.categoria:
            raise ValueError("A categoria do nó não pode ficar vazia.")

        if not 0 <= self.criticidade <= 100:
            raise ValueError("A criticidade deve estar entre 0 e 100.")

    def adicionar_filho(
        self,
        filho: "NoCausa",
    ) -> None:
        """
        Adiciona um nó filho.
        """

        self.filhos.append(
            filho,
        )

    @property
    def possui_filhos(
        self,
    ) -> bool:
        """
        Indica se o nó possui causas relacionadas.
        """

        return bool(
            self.filhos,
        )


@dataclass(slots=True)
class ArvoreCausa:
    """
    Representa a árvore consolidada
    de causas da inviabilidade.
    """

    raizes: list[NoCausa] = field(
        default_factory=list,
    )

    def adicionar_raiz(
        self,
        raiz: NoCausa,
    ) -> None:
        """
        Adiciona uma causa principal.
        """

        self.raizes.append(
            raiz,
        )

    def ordenar(
        self,
    ) -> None:
        """
        Ordena as causas da mais crítica
        para a menos crítica.
        """

        self.raizes.sort(
            key=lambda no: (
                -no.criticidade,
                no.titulo.casefold(),
            ),
        )

        for raiz in self.raizes:
            self._ordenar_filhos(
                raiz,
            )

    @classmethod
    def _ordenar_filhos(
        cls,
        no: NoCausa,
    ) -> None:
        """
        Ordena recursivamente os filhos
        de um nó.
        """

        no.filhos.sort(
            key=lambda filho: (
                -filho.criticidade,
                filho.titulo.casefold(),
            ),
        )

        for filho in no.filhos:
            cls._ordenar_filhos(
                filho,
            )

    @property
    def possui_causas(
        self,
    ) -> bool:
        """
        Indica se existem causas registradas.
        """

        return bool(
            self.raizes,
        )

    @property
    def quantidade_raizes(
        self,
    ) -> int:
        """
        Retorna a quantidade de causas principais.
        """

        return len(
            self.raizes,
        )


class ConstrutorArvoreCausa:
    """
    Constrói uma árvore inicial a partir
    dos itens do diagnóstico.
    """

    @classmethod
    def construir(
        cls,
        evidencias: list[Evidencia],
    ) -> ArvoreCausa:
        """
        Converte os itens do diagnóstico
        em causas principais organizadas.
        """

        arvore = ArvoreCausa()

        for evidencia in evidencias:
            raiz = NoCausa(
                titulo=evidencia.entidade,
                descricao=evidencia.descricao,
                categoria=evidencia.categoria,
                criticidade=evidencia.criticidade,
            )

            cls._adicionar_sugestoes(
                raiz=raiz,
                evidencia=evidencia,
            )

            arvore.adicionar_raiz(
                raiz,
            )

        arvore.ordenar()

        return arvore

    @staticmethod
    def _adicionar_sugestoes(
        raiz: NoCausa,
        evidencia: Evidencia,
    ) -> None:
        """
        Adiciona as sugestões como nós filhos.
        """

        for sugestao in evidencia.sugestoes:
            raiz.adicionar_filho(
                NoCausa(
                    titulo="Possível correção",
                    descricao=sugestao,
                    categoria="Sugestão",
                    criticidade=max(
                        0,
                        evidencia.criticidade - 10,
                    ),
                )
            )
