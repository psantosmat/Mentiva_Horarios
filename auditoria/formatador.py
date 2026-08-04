"""
Formatação do diagnóstico de viabilidade.
"""

from __future__ import annotations

from auditoria.modelos import AuditoriaResultado


class FormatadorDiagnostico:
    """
    Transforma os resultados da auditoria
    em um relatório textual organizado.
    """

    SEPARADOR = "═" * 62
    SUBSEPARADOR = "─" * 62

    @classmethod
    def formatar(
        cls,
        resultados: dict[
            str,
            AuditoriaResultado,
        ],
    ) -> str:
        """
        Formata todos os resultados da auditoria.
        """

        if not resultados:
            return "Nenhum resultado de auditoria " "foi informado."

        total_auditorias = len(resultados)

        aprovadas = sum(1 for resultado in resultados.values() if resultado.ok)

        total_erros = sum(len(resultado.erros) for resultado in resultados.values())

        total_avisos = sum(len(resultado.avisos) for resultado in resultados.values())

        linhas: list[str] = []

        cls._adicionar_resumo(
            linhas=linhas,
            total_auditorias=total_auditorias,
            aprovadas=aprovadas,
            total_erros=total_erros,
            total_avisos=total_avisos,
        )

        resultados_com_problemas = [
            resultado
            for resultado in resultados.values()
            if (resultado.erros or resultado.avisos)
        ]

        if not resultados_com_problemas:
            linhas.extend(
                [
                    "",
                    cls.SEPARADOR,
                    "AUDITORIA APROVADA",
                    cls.SEPARADOR,
                    "",
                    (
                        "Nenhum problema foi encontrado. "
                        "Os dados estão aptos para a geração "
                        "do horário."
                    ),
                ]
            )

            return "\n".join(linhas)

        for resultado in resultados_com_problemas:
            cls._adicionar_resultado(
                linhas,
                resultado,
            )

        return "\n".join(linhas)

    @classmethod
    def _adicionar_resumo(
        cls,
        linhas: list[str],
        total_auditorias: int,
        aprovadas: int,
        total_erros: int,
        total_avisos: int,
    ) -> None:
        """
        Adiciona o resumo geral do diagnóstico.
        """

        linhas.extend(
            [
                "RESUMO DA AUDITORIA",
                cls.SEPARADOR,
                "",
                ("Auditorias executadas" f" ........ {total_auditorias}"),
                ("Auditorias aprovadas" f" ........ {aprovadas}"),
                ("Problemas encontrados" f" ...... {total_erros}"),
                ("Avisos encontrados" f" ......... {total_avisos}"),
            ]
        )

    @classmethod
    def _adicionar_resultado(
        cls,
        linhas: list[str],
        resultado: AuditoriaResultado,
    ) -> None:
        """
        Adiciona os erros e avisos
        de um auditor.
        """

        linhas.extend(
            [
                "",
                cls.SEPARADOR,
                resultado.nome.upper(),
                cls.SEPARADOR,
            ]
        )

        for indice, erro in enumerate(
            resultado.erros,
            start=1,
        ):
            linhas.extend(
                [
                    "",
                    f"ERRO {indice}",
                    cls.SUBSEPARADOR,
                    "",
                    f"Título: {erro.titulo}",
                    "",
                    erro.descricao,
                ]
            )

        for indice, aviso in enumerate(
            resultado.avisos,
            start=1,
        ):
            linhas.extend(
                [
                    "",
                    f"AVISO {indice}",
                    cls.SUBSEPARADOR,
                    "",
                    f"Título: {aviso.titulo}",
                    "",
                    aviso.descricao,
                ]
            )

        if resultado.informacoes:
            linhas.extend(
                [
                    "",
                    "INFORMAÇÕES",
                    cls.SUBSEPARADOR,
                ]
            )

            for informacao in resultado.informacoes:
                linhas.append(f"• {informacao}")

if __name__ == "__main__":

    from auditoria.modelos import (
        AuditoriaResultado,
    )

    resultado_capacidade = AuditoriaResultado(
        nome="Capacidade professor",
    )

    resultado_capacidade.adicionar_erro(
        "Capacidade insuficiente — Wagner",
        (
            "O professor possui carga semanal "
            "de 30 aulas, mas somente 27 horários "
            "disponíveis. Déficit de 3 horários."
        ),
    )

    resultado_lotacoes = AuditoriaResultado(
        nome="Lotações",
    )

    resultado_lotacoes.adicionar_erro(
        "Carga da turma 5B",
        ("A turma possui 34 aulas cadastradas. " "O esperado é 35 aulas."),
    )

    resultados_teste = {
        "capacidade": resultado_capacidade,
        "lotacoes": resultado_lotacoes,
    }

    print(
        FormatadorDiagnostico.formatar(
            resultados_teste,
        )
    )
