"""
Formatação textual do diagnóstico inteligente.
"""

from __future__ import annotations

from collections import defaultdict

from diagnostico.modelos import (
    DiagnosticoItem,
    RelatorioDiagnostico,
)


class FormatadorDiagnostico:
    """
    Converte um RelatorioDiagnostico em texto
    organizado para exibição na interface.
    """

    SEPARADOR = "═" * 62
    SUBSEPARADOR = "─" * 62

    @classmethod
    def formatar(
        cls,
        relatorio: RelatorioDiagnostico,
    ) -> str:
        """
        Formata o relatório completo.
        """

        if not isinstance(
            relatorio,
            RelatorioDiagnostico,
        ):
            raise TypeError("O formatador esperava um " "RelatorioDiagnostico.")

        linhas: list[str] = []

        cls._adicionar_resumo(
            linhas=linhas,
            relatorio=relatorio,
        )

        if not relatorio.possui_problemas:
            cls._adicionar_modelo_sem_gargalos(
                linhas,
            )

            cls._adicionar_informacoes(
                linhas=linhas,
                informacoes=relatorio.informacoes,
            )

            return "\n".join(linhas)

        itens_por_categoria = cls._agrupar_por_categoria(
            relatorio.itens,
        )

        for categoria, itens in itens_por_categoria.items():
            cls._adicionar_categoria(
                linhas=linhas,
                categoria=categoria,
                itens=itens,
            )

        cls._adicionar_informacoes(
            linhas=linhas,
            informacoes=relatorio.informacoes,
        )

        return "\n".join(linhas)

    @classmethod
    def _adicionar_resumo(
        cls,
        linhas: list[str],
        relatorio: RelatorioDiagnostico,
    ) -> None:
        """
        Adiciona o resumo geral do diagnóstico.
        """

        linhas.extend(
            [
                "RESUMO DO DIAGNÓSTICO",
                cls.SEPARADOR,
                "",
                ("Itens encontrados" f" ............ {relatorio.quantidade}"),
                ("Itens críticos" f" ............... {relatorio.quantidade_criticos}"),
                ("Criticidade máxima" f" .......... {relatorio.criticidade_maxima}%"),
            ]
        )

    @classmethod
    def _adicionar_modelo_sem_gargalos(
        cls,
        linhas: list[str],
    ) -> None:
        """
        Adiciona a mensagem de modelo sem
        gargalos identificados.
        """

        linhas.extend(
            [
                "",
                cls.SEPARADOR,
                "DIAGNÓSTICO SEM GARGALOS",
                cls.SEPARADOR,
                "",
                (
                    "Nenhum gargalo potencial foi "
                    "identificado pelos diagnósticos "
                    "executados."
                ),
            ]
        )

    @staticmethod
    def _agrupar_por_categoria(
        itens: list[DiagnosticoItem],
    ) -> dict[str, list[DiagnosticoItem]]:
        """
        Agrupa os itens por categoria, mantendo
        a ordem de criticidade do relatório.
        """

        grupos: dict[
            str,
            list[DiagnosticoItem],
        ] = defaultdict(list)

        for item in itens:
            grupos[item.categoria].append(
                item,
            )

        return dict(grupos)

    @classmethod
    def _adicionar_categoria(
        cls,
        linhas: list[str],
        categoria: str,
        itens: list[DiagnosticoItem],
    ) -> None:
        """
        Adiciona os itens de uma categoria.
        """

        linhas.extend(
            [
                "",
                cls.SEPARADOR,
                cls._titulo_categoria(
                    categoria,
                ),
                cls.SEPARADOR,
            ]
        )

        for indice, item in enumerate(
            itens,
            start=1,
        ):
            cls._adicionar_item(
                linhas=linhas,
                indice=indice,
                item=item,
            )

    @staticmethod
    def _titulo_categoria(
        categoria: str,
    ) -> str:
        """
        Retorna o título da categoria.
        """

        categoria_normalizada = categoria.strip().upper()

        if categoria_normalizada == "PROFESSOR":
            return "DIAGNÓSTICO DOS PROFESSORES"

        if categoria_normalizada == "TURMA":
            return "DIAGNÓSTICO DAS TURMAS"

        if categoria_normalizada == "RESTRIÇÃO":
            return "DIAGNÓSTICO DAS RESTRIÇÕES"

        if categoria_normalizada == "DISPONIBILIDADE":
            return "DIAGNÓSTICO DE DISPONIBILIDADE"

        if categoria_normalizada == "PP/SP":
            return "DIAGNÓSTICO DE PP/SP"

        return f"DIAGNÓSTICO — {categoria_normalizada}"

    @classmethod
    def _adicionar_item(
        cls,
        linhas: list[str],
        indice: int,
        item: DiagnosticoItem,
    ) -> None:
        """
        Adiciona um item detalhado ao relatório.
        """

        linhas.extend(
            [
                "",
                f"{indice}º — {item.titulo}",
                cls.SUBSEPARADOR,
                "",
                f"Impacto: {item.impacto}",
                ("Criticidade: " f"{item.criticidade}%"),
                "",
                item.descricao,
            ]
        )

        if item.possui_sugestoes:
            linhas.extend(
                [
                    "",
                    "Sugestões",
                ]
            )

            for sugestao in item.sugestoes:
                linhas.append(f"• {sugestao}")

    @classmethod
    def _adicionar_informacoes(
        cls,
        linhas: list[str],
        informacoes: list[str],
    ) -> None:
        """
        Adiciona as informações gerais.
        """

        if not informacoes:
            return

        linhas.extend(
            [
                "",
                cls.SEPARADOR,
                "INFORMAÇÕES DO DIAGNÓSTICO",
                cls.SEPARADOR,
                "",
            ]
        )

        for informacao in informacoes:
            linhas.append(f"• {informacao}")
