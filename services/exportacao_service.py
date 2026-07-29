"""
Service responsável pela centralização das exportações.
"""

import re
import unicodedata
from pathlib import Path
from time import perf_counter

from exportacao.exportador_excel import ExportadorExcel
from exportacao.exportador_geral import ExportadorHorarioGeral
from exportacao.exportador_professor import (
    ExportadorHorarioProfessor,
)
from exportacao.exportador_turma import ExportadorHorarioTurma
from modelos.resultado_exportacao import ResultadoExportacao


class ExportacaoService:
    """
    Centraliza todas as exportações do sistema.
    """

    def __init__(
        self,
        grades,
        destino: str = "saida/excel",
    ) -> None:
        """
        Inicializa o serviço de exportação.

        Estrutura esperada:

        grades[turma][dia][aula] = professor
        """

        if not isinstance(grades, dict):
            raise TypeError("As grades devem ser informadas em um dicionário.")

        self._grades = grades
        self._destino = Path(destino)

    def exportar_geral(self) -> ResultadoExportacao:
        """
        Exporta o horário geral da escola.
        """

        caminho = self._destino / "horario_geral.xlsx"

        exportador = ExportadorHorarioGeral(
            self._grades,
        )

        return exportador.exportar(
            str(caminho),
        )

    def exportar_professor(
        self,
        professor: str,
    ) -> ResultadoExportacao:
        """
        Exporta o horário de um professor.
        """

        professor = str(professor).strip()

        if not professor:
            return ResultadoExportacao(
                sucesso=False,
                mensagem="Informe o nome do professor.",
                arquivos_gerados=0,
                destino=str(self._destino),
                tempo_execucao=0.0,
            )

        nome_arquivo = self._criar_nome_arquivo(
            prefixo="horario",
            nome=professor,
        )

        caminho = self._destino / nome_arquivo

        exportador = ExportadorHorarioProfessor(
            grades=self._grades,
            professor=professor,
        )

        return exportador.exportar(
            str(caminho),
        )

    def exportar_professores(self) -> ResultadoExportacao:
        """
        Exporta o horário de todos os professores.
        """

        inicio = perf_counter()

        professores = self._listar_professores()

        if not professores:
            return ResultadoExportacao(
                sucesso=False,
                mensagem=("Nenhum professor foi encontrado nas grades."),
                arquivos_gerados=0,
                destino=str(self._destino),
                tempo_execucao=perf_counter() - inicio,
            )

        arquivos_gerados = 0
        erros: list[str] = []

        for professor in professores:
            resultado = self.exportar_professor(
                professor,
            )

            if resultado.sucesso:
                arquivos_gerados += resultado.arquivos_gerados
            else:
                erros.append(f"{professor}: {resultado.mensagem}")

        tempo_execucao = perf_counter() - inicio

        if erros:
            mensagem_erros = "; ".join(erros)

            return ResultadoExportacao(
                sucesso=False,
                mensagem=(
                    f"Foram gerados {arquivos_gerados} arquivo(s), "
                    f"mas ocorreram erros: {mensagem_erros}"
                ),
                arquivos_gerados=arquivos_gerados,
                destino=str(self._destino),
                tempo_execucao=tempo_execucao,
            )

        return ResultadoExportacao(
            sucesso=True,
            mensagem=("Horários de todos os professores " "exportados com sucesso."),
            arquivos_gerados=arquivos_gerados,
            destino=str(self._destino),
            tempo_execucao=tempo_execucao,
        )

    def exportar_turma(
        self,
        turma: str,
    ) -> ResultadoExportacao:
        """
        Exporta o horário de uma turma.
        """

        inicio = perf_counter()

        turma = str(turma).strip()

        if not turma:
            return ResultadoExportacao(
                sucesso=False,
                mensagem="Informe a turma.",
                arquivos_gerados=0,
                destino=str(self._destino),
                tempo_execucao=perf_counter() - inicio,
            )

        turma_encontrada = self._localizar_turma(
            turma,
        )

        if turma_encontrada is None:
            return ResultadoExportacao(
                sucesso=False,
                mensagem=(f"A turma {turma} não foi encontrada nas grades."),
                arquivos_gerados=0,
                destino=str(self._destino),
                tempo_execucao=perf_counter() - inicio,
            )

        nome_arquivo = self._criar_nome_arquivo(
            prefixo="horario_turma",
            nome=turma_encontrada,
        )

        caminho = self._destino / nome_arquivo

        grades_filtradas = {
            turma_encontrada: self._grades[turma_encontrada],
        }

        try:
            exportador_excel = ExportadorExcel()

            exportador_turma = ExportadorHorarioTurma(
                workbook=exportador_excel.workbook,
                grades=grades_filtradas,
            )

            exportador_turma.criar_planilhas()

            self._remover_planilha_padrao(
                exportador_excel,
            )

            exportador_excel.salvar(
                str(caminho),
            )

            return ResultadoExportacao(
                sucesso=True,
                mensagem=(
                    f"Horário da turma {turma_encontrada} " "exportado com sucesso."
                ),
                arquivos_gerados=1,
                destino=str(caminho),
                tempo_execucao=perf_counter() - inicio,
            )

        except Exception as erro:
            return ResultadoExportacao(
                sucesso=False,
                mensagem=str(erro),
                arquivos_gerados=0,
                destino=str(caminho),
                tempo_execucao=perf_counter() - inicio,
            )

    def exportar_turmas(self) -> ResultadoExportacao:
        """
        Exporta os horários de todas as turmas
        em um único arquivo Excel.
        """

        inicio = perf_counter()

        if not self._grades:
            return ResultadoExportacao(
                sucesso=False,
                mensagem="Nenhuma turma foi encontrada nas grades.",
                arquivos_gerados=0,
                destino=str(self._destino),
                tempo_execucao=perf_counter() - inicio,
            )

        caminho = self._destino / "horarios_por_turma.xlsx"

        try:
            exportador_excel = ExportadorExcel()

            exportador_turma = ExportadorHorarioTurma(
                workbook=exportador_excel.workbook,
                grades=self._grades,
            )

            exportador_turma.criar_planilhas()

            self._remover_planilha_padrao(
                exportador_excel,
            )

            exportador_excel.salvar(
                str(caminho),
            )

            return ResultadoExportacao(
                sucesso=True,
                mensagem=("Horários de todas as turmas " "exportados com sucesso."),
                arquivos_gerados=1,
                destino=str(caminho),
                tempo_execucao=perf_counter() - inicio,
            )

        except Exception as erro:
            return ResultadoExportacao(
                sucesso=False,
                mensagem=str(erro),
                arquivos_gerados=0,
                destino=str(caminho),
                tempo_execucao=perf_counter() - inicio,
            )

    def exportar_tudo(self) -> ResultadoExportacao:
        """
        Exporta todos os relatórios do sistema.
        """

        inicio = perf_counter()

        resultados = [
            self.exportar_geral(),
            self.exportar_professores(),
            self.exportar_turmas(),
        ]

        arquivos_gerados = sum(resultado.arquivos_gerados for resultado in resultados)

        erros = [
            resultado.mensagem for resultado in resultados if not resultado.sucesso
        ]

        tempo_execucao = perf_counter() - inicio

        if erros:
            return ResultadoExportacao(
                sucesso=False,
                mensagem=(
                    "A exportação foi concluída parcialmente. " + " | ".join(erros)
                ),
                arquivos_gerados=arquivos_gerados,
                destino=str(self._destino),
                tempo_execucao=tempo_execucao,
            )

        return ResultadoExportacao(
            sucesso=True,
            mensagem=("Todos os relatórios foram exportados " "com sucesso."),
            arquivos_gerados=arquivos_gerados,
            destino=str(self._destino),
            tempo_execucao=tempo_execucao,
        )

    def _listar_professores(
        self,
    ) -> list[str]:
        """
        Retorna os professores encontrados nas grades,
        sem duplicidades e em ordem alfabética.
        """

        professores: set[str] = set()

        for grade_turma in self._grades.values():
            for grade_dia in grade_turma.values():
                for professor in grade_dia.values():
                    if professor is None:
                        continue

                    nome = str(professor).strip()

                    if nome:
                        professores.add(nome)

        return sorted(
            professores,
            key=str.casefold,
        )

    def _localizar_turma(
        self,
        turma: str,
    ) -> str | None:
        """
        Localiza uma turma ignorando diferenças
        entre letras maiúsculas e minúsculas.
        """

        turma_normalizada = turma.casefold()

        for turma_cadastrada in self._grades:
            if str(turma_cadastrada).casefold() == turma_normalizada:
                return turma_cadastrada

        return None

    @staticmethod
    def _criar_nome_arquivo(
        prefixo: str,
        nome: str,
    ) -> str:
        """
        Cria um nome seguro para o arquivo Excel.
        """

        nome_normalizado = unicodedata.normalize(
            "NFKD",
            str(nome),
        )

        nome_sem_acentos = "".join(
            caractere
            for caractere in nome_normalizado
            if not unicodedata.combining(caractere)
        )

        nome_seguro = re.sub(
            r"[^a-zA-Z0-9]+",
            "_",
            nome_sem_acentos,
        )

        nome_seguro = nome_seguro.strip("_").lower()

        return f"{prefixo}_{nome_seguro}.xlsx"

    @staticmethod
    def _remover_planilha_padrao(
        exportador_excel: ExportadorExcel,
    ) -> None:
        """
        Remove a planilha vazia criada automaticamente
        pelo openpyxl.
        """

        workbook = exportador_excel.workbook

        if "Sheet" not in workbook.sheetnames:
            return

        if len(workbook.sheetnames) <= 1:
            return

        planilha_padrao = workbook["Sheet"]

        workbook.remove(
            planilha_padrao,
        )
